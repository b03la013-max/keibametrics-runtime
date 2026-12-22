"""DRIVE43 forward judging: horse-number aliases and the frozen runner set (Drive 精読 2026-12-22, n439).

Source: Astra HQ3_JRA_CP027 J27_IDENT.json / jra27_ident.py (synthetic cases on public main 0d8f59fa):
after #839 the ranking ['1', '01', ...] passed as 9 distinct runners (13 of 27 paths repeated a horse), and a
blank / None / True / '19' / off-field runner / partial save passed with why=None. NON-PRODUCTION, record only."""
import datetime as dt, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

JST = dt.timezone(dt.timedelta(hours=9))
RANK = [str(i) for i in range(1, 10)]
OK = dt.datetime(2026, 12, 26, 10, 0, tzinfo=JST)
OFF = {"captured_at": "2026-12-26T10:10:00+09:00", "finish_order": [1, 2, 3]}


def _final(rank=RANK, roster=RANK):
    f = {"race_id": "KM-JRA-HSN-20261226-R01", "sha256": "x", "scheduled_post_at": "2026-12-26T10:05:00+09:00",
         "static_prediction": {"ranking": rank}}
    if roster is not None:
        f["evidence_feature_compiler_attestation"] = {"runners": {r: {} for r in roster}}
    return f


def _why(rank=RANK, roster=RANK, off=OFF):
    return rc.drive43_forward_exclusion(_final(rank, roster), off, OK)


def test_clean_and_int_rankings_still_count():
    assert _why() is None
    assert _why([int(x) for x in RANK]) is None
    row = rc._d43_row(_final([int(x) for x in RANK]), OFF)
    assert row is not None and row["diff"] in (-1, 0, 1)


def test_alias_duplicate_is_unresolved():
    alias = ["1", "01"] + RANK[1:-1]
    assert _why(alias) == "RANKING_INVALID"
    assert _why(["01"] + RANK[1:]) is None  # an alias alone is the same runner '1'
    assert rc._d43_ranking(_final(["01"] + RANK[1:])) == RANK


def test_non_numbers_are_unresolved_not_benign():
    for bad in ("", None, True, "19", "0", "１", "1a", 1.0):
        assert _why(RANK[:-1] + [bad]) == "RANKING_INVALID", bad
    assert "RANKING_INVALID" not in ("OUTSIDE_PERIOD", "FIELD_OUTSIDE_6_18")


def test_ranking_must_match_the_computed_runner_set():
    assert _why(RANK[:-1] + ["10"]) == "RANKING_ROSTER_MISMATCH"  # off-field runner
    assert _why(RANK[:-1]) == "RANKING_ROSTER_MISMATCH"  # partial save, 9 -> 8
    assert _why(roster=None) == "RANKING_ROSTER_UNKNOWN"
    assert _why(roster=["0" + r for r in RANK]) is None  # roster keys canonicalised too
    small = RANK[:5]
    assert _why(small, small) == "FIELD_OUTSIDE_6_18"  # a genuine small field stays a legitimate exclusion


def test_finish_order_aliases():
    assert _why(off={**OFF, "finish_order": ["01", "2", "3"]}) is None
    assert _why(off={**OFF, "finish_order": [1, "01", 3]}) == "FINISH_ORDER_INVALID"
    assert _why(off={**OFF, "finish_order": [True, 2, 3]}) == "FINISH_ORDER_INVALID"
    paths = rc.drive43_paths(RANK)
    assert rc.drive43_capture(paths, ["01", "02", "03"]) == rc.drive43_capture(paths, [1, 2, 3])


def test_new_reasons_hold_the_gate():
    rows = [{"race_id": f"KM-JRA-HSN-2027{m:02d}{d:02d}-R{i:02d}", "date": f"2027{m:02d}{d:02d}", "diff": 0}
            for m in (1, 2, 3) for d in range(1, 31) for i in range(1, 37)]
    early = [{"race_id": "KM-JRA-HSN-20270101-R99", "reason": "RANKING_ROSTER_MISMATCH"}]
    r = rc.drive43_gate_report(rows, early, n_boot=20)["summary"]
    assert r["verdict"] == "HOLD" and r["unresolved_on_roster"] == 1


def test_real_finals_all_pass_the_roster_check():
    # every stored JRA FINAL with an attested runner set has a ranking equal to it (472/472 at registration)
    n = 0
    for p in sorted(Path("runtime/final_artifacts").glob("KM-JRA-*-R*.json")):
        f = json.loads(p.read_text())
        if rc._d43_roster(f) is None:
            continue
        n += 1
        assert set(rc._d43_ranking(f) or []) == rc._d43_roster(f), p.name
    assert n > 0


def test_amendment_registered_before_first_card():
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261226_DRIVE43.json").read_text())
    a = [x for x in p["amendments"] if "n439" in x.get("change", "")]
    assert a and a[-1]["before_first_card"] is True and a[-1]["at"] < "2026-12-26"
    assert p["production_effect"] == "NONE" and p["record_only"] is True
