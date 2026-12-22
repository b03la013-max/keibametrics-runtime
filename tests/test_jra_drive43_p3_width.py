"""DRIVE43 recorded research path count (Drive 精読 2026-12-21, n425). NON-PRODUCTION, no stake."""
import datetime as dt, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

RANK = [str(i) for i in range(1, 11)]
JST = dt.timezone(dt.timedelta(hours=9))


def test_registered_with_control_and_no_production_effect():
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261226_DRIVE43.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True and p["first_eligible_card"] == "2026-12-26"
    assert [a["id"] for a in p["arms"]] == list(rc.DRIVE43_ARMS) and p["arms"][0]["rollback_if"]
    assert not any(a in rc.CANDIDATES for a in rc.DRIVE43_ARMS)  # never settled with money in the replay


def test_same_27_paths_same_pairs():
    a, c = rc.drive43_paths(RANK), rc.drive43_paths(RANK, rc.DRIVE43_CONTROL_WIDTHS)
    assert len(a) == len(c) == len(set(a)) == 27
    assert [p[:2] for p in a[:3]] == [("1", "2")] * 3
    assert {p[:2] for p in a} == {p[:2] for p in c}
    # pair 3 = (1, 4) keeps only two thirds; pair 4 = (2, 1) takes four
    assert [p for p in a if p[:2] == ("1", "4")] == [("1", "4", "2"), ("1", "4", "3")]
    assert [p[2] for p in a if p[:2] == ("2", "1")] == ["3", "4", "5", "6"]


def test_field_limits_and_capture():
    assert rc.drive43_paths(RANK[:5]) is None and rc.drive43_paths([str(i) for i in range(19)]) is None
    assert rc.drive43_paths(RANK[:6]) is not None
    a = rc.drive43_paths(RANK)
    assert rc.drive43_capture(a, [2, 1, 6]) == 1 and rc.drive43_capture(rc.drive43_paths(RANK, rc.DRIVE43_CONTROL_WIDTHS), [2, 1, 6]) == 0
    assert rc.drive43_capture(a, [1, 2]) is None


def test_interval_and_verdict():
    rows = [{"date": f"2026122{d}", "diff": x} for d in range(6) for x in (1, 0, 0)]
    s = rc.drive43_day_interval(rows, n_boot=500)
    assert s["races"] == 18 and abs(s["diff"] - 1 / 3) < 1e-9 and s["ci95"][0] > 0
    assert rc.drive43_verdict(s) == "HOLD"  # gate not reached
    assert rc.drive43_verdict({"races": 3240, "dates": 90, "ci95": [0.001, 0.02]}) == "SUPPORTED"
    assert rc.drive43_verdict({"races": 3240, "dates": 90, "ci95": [-0.02, -0.001]}) == "WORSE"
    assert rc.drive43_verdict({"races": 3240, "dates": 90, "ci95": [-0.01, 0.01]}) == "NO_DIFFERENCE"
    assert rc.drive43_day_interval(rows[:6], n_boot=10)["ci95"] is None  # fewer than 4 dates


def _final(date="20261226", post="2026-12-26T10:05:00+09:00"):
    return {"race_id": f"KM-JRA-NAK-{date}-R01", "sha256": "x", "scheduled_post_at": post,
            "static_prediction": {"ranking": RANK},
            "evidence_feature_compiler_attestation": {"runners": {r: {} for r in RANK}}}


def test_forward_exclusions():
    off = {"finish_order": [1, 2, 3], "captured_at": "2026-12-26T10:10:00+09:00"}
    ok = dt.datetime(2026, 12, 26, 10, 0, tzinfo=JST)
    assert rc.drive43_forward_exclusion(_final(), off, ok) is None
    assert rc.drive43_forward_exclusion(_final("20261220", "2026-12-20T10:05:00+09:00"), off, ok) == "OUTSIDE_PERIOD"
    assert rc.drive43_forward_exclusion(_final(), off, ok.replace(minute=4)) == "SAVED_WITHIN_120S_OF_POST"
    assert rc.drive43_forward_exclusion(_final(), off, None) == "SAVED_AT_UNKNOWN"
    assert rc.drive43_forward_exclusion(_final(), None, ok) == "RESULT_UNRESOLVED"
    assert rc.drive43_forward_exclusion(_final(post="2026-12-27T00:30:00+09:00"), off, ok) == "RACE_DATE_MISMATCH"
    assert rc.drive43_forward_exclusion(_final(), {**off, "captured_at": "2026-12-26T10:00:00+09:00"}, ok) == "RESULT_TIME_INVALID"


def test_forward_has_no_rows_before_first_card():
    rep = rc.evaluate_drive43_forward(n_boot=10)
    assert all(r["race_id"][-12:-4] >= "20261226" for r in rep["rows"])
    assert rep["summary"]["verdict"] in ("HOLD", "SUPPORTED", "WORSE", "NO_DIFFERENCE")


def test_invalid_finish_order_and_ranking_stay_unresolved():
    # Astra HQ3_JRA_CP025 J25_829: [1,2,2] / [1,2,44] must not count as a double miss
    ok = dt.datetime(2026, 12, 26, 10, 0, tzinfo=JST)
    off = {"captured_at": "2026-12-26T10:10:00+09:00"}
    assert rc.drive43_forward_exclusion(_final(), {**off, "finish_order": [1, 2, 2]}, ok) == "FINISH_ORDER_INVALID"
    assert rc.drive43_forward_exclusion(_final(), {**off, "finish_order": [1, 2, 44]}, ok) == "FINISH_ORDER_INVALID"
    dup = {**_final(), "static_prediction": {"ranking": RANK[:8] + ["1"]}}
    assert rc.drive43_forward_exclusion(dup, {**off, "finish_order": [1, 2, 3]}, ok) == "RANKING_INVALID"
    small = {**_final(), "static_prediction": {"ranking": RANK[:5]},
             "evidence_feature_compiler_attestation": {"runners": {r: {} for r in RANK[:5]}}}
    assert rc.drive43_forward_exclusion(small, {**off, "finish_order": [1, 2, 3]}, ok) == "FIELD_OUTSIDE_6_18"


def _rows(days, per_day, diff, start=0):
    base = dt.date(2027, 1, 1)
    out = []
    for d in range(start, start + days):
        ds = (base + dt.timedelta(days=d)).strftime("%Y%m%d")
        out += [{"race_id": f"KM-JRA-NAK-{ds}-R{i + 1:02d}", "date": ds, "diff": diff(d, i)} for i in range(per_day)]
    return out


def test_gate_verdict_is_fixed_at_first_gate_date():
    first = _rows(90, 36, lambda d, i: 1 if (i == 0 and d < 6) else 0)
    rep = rc.drive43_gate_report(first, [], n_boot=200)
    assert rep["summary"]["gate_date"] == first[-1]["date"] and rep["after_gate"] is None
    v0 = rep["summary"]["verdict"]
    assert v0 in ("SUPPORTED", "NO_DIFFERENCE")
    later = _rows(1, 36, lambda d, i: -1, start=90)  # a 91st day cannot re-decide the gate
    rep2 = rc.drive43_gate_report(first + later, [], n_boot=200)
    assert rep2["summary"]["verdict"] == v0 and rep2["summary"]["races"] == 3240
    assert rep2["after_gate"]["races"] == 36 and rep2["after_gate"]["diff"] == -1.0


def test_unresolved_after_gate_does_not_hold_the_gate_but_before_does():
    first = _rows(90, 36, lambda d, i: 0)
    gd = first[-1]["date"]
    late = [{"race_id": "KM-JRA-NAK-20270402-R01", "reason": "FINISH_ORDER_INVALID"}]
    early = [{"race_id": f"KM-JRA-NAK-{first[0]['date']}-R99", "reason": "FILE_ID_MISMATCH"}]
    assert rc.drive43_gate_report(first, late, n_boot=50)["summary"]["verdict"] != "HOLD"
    assert gd < "20270402"
    r = rc.drive43_gate_report(first, early, n_boot=50)["summary"]
    assert r["verdict"] == "HOLD" and r["unresolved_on_roster"] == 1
    assert rc.drive43_gate_report(first[:100], [], n_boot=50)["summary"]["gate_date"] is None


def test_missing_or_string_ranking_and_finish_order_stay_unresolved():
    # Astra HQ3_JRA_CP026 (#833 re-acceptance): `or []` turned a missing ranking into FIELD_OUTSIDE_6_18 (benign)
    ok = dt.datetime(2026, 12, 26, 10, 0, tzinfo=JST)
    off = {"captured_at": "2026-12-26T10:10:00+09:00", "finish_order": [1, 2, 3]}
    no_rank = {k: v for k, v in _final().items() if k != "static_prediction"}
    assert rc.drive43_forward_exclusion(no_rank, off, ok) == "RANKING_INVALID"
    assert rc.drive43_forward_exclusion({**_final(), "static_prediction": {"ranking": []}}, off, ok) == "RANKING_INVALID"
    assert rc.drive43_forward_exclusion({**_final(), "static_prediction": {"ranking": "123456789"}}, off, ok) == "RANKING_INVALID"
    assert rc.drive43_forward_exclusion(_final(), {**off, "finish_order": "123"}, ok) == "FINISH_ORDER_INVALID"
    # a real small field is still a legitimate exclusion, and a normal race still counts
    small = {**_final(), "static_prediction": {"ranking": RANK[:5]},
             "evidence_feature_compiler_attestation": {"runners": {r: {} for r in RANK[:5]}}}
    assert rc.drive43_forward_exclusion(small, off, ok) == "FIELD_OUTSIDE_6_18"
    assert rc.drive43_forward_exclusion(_final(), off, ok) is None
    assert "RANKING_INVALID" not in ("OUTSIDE_PERIOD", "FIELD_OUTSIDE_6_18")
