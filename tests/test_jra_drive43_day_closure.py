"""DRIVE43 gate-day closure, malformed files and DRIVE41/42 number spelling (Drive 精読 2026-12-22, n443/n444).

Source: Astra HQ3_JRA_CP028 J28_CLOSED.json / HOLD.patch / SPELL.patch / J28_DUAL.md (synthetic cases on public
main f620d271): on an unfinished gate day 3,240 races gave SUPPORTED and one more race of the same day gave
NO_DIFFERENCE; a list-shaped static_prediction / attestation / official_result raised AttributeError for the whole
roster; '02' vs '2' changed which DRIVE42 tickets were removed. NON-PRODUCTION, record only."""
import json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

RANK = [str(i) for i in range(1, 10)]


def _rows(days, per_day, diff, start=0):
    import datetime as dt
    base = dt.date(2027, 1, 1)
    out = []
    for d in range(start, start + days):
        ds = (base + dt.timedelta(days=d)).strftime("%Y%m%d")
        out += [{"race_id": f"KM-JRA-NAK-{ds}-R{i + 1:02d}", "date": ds, "diff": diff(d, i)} for i in range(per_day)]
    return out


def test_open_gate_day_holds_closed_gate_day_decides():
    rows = _rows(90, 36, lambda d, i: 1 if (i == 0 and d < 6) else 0)
    gd = rows[-1]["date"]
    open_ = rc.drive43_gate_report(rows, [], n_boot=50, closed_through=rows[-37]["date"])["summary"]
    assert open_["gate_date"] == gd and open_["gate_day_closed"] is False and open_["verdict"] == "HOLD"
    shut = rc.drive43_gate_report(rows, [], n_boot=50, closed_through=gd)["summary"]
    assert shut["gate_day_closed"] is True and shut["verdict"] != "HOLD"
    legacy = rc.drive43_gate_report(rows, [], n_boot=50)["summary"]  # direct call: not checked
    assert legacy["gate_day_closed"] is None and legacy["verdict"] == shut["verdict"]


def test_no_gate_date_is_unaffected():
    rows = _rows(3, 36, lambda d, i: 0)
    r = rc.drive43_gate_report(rows, [], n_boot=20, closed_through="20200101")["summary"]
    assert r["gate_date"] is None and r["gate_day_closed"] is None and r["verdict"] == "HOLD"


def _final(rid="KM-JRA-HSN-20261226-R01"):
    return {"race_id": rid, "sha256": "x", "scheduled_post_at": "2026-12-26T10:05:00+09:00",
            "static_prediction": {"ranking": RANK},
            "evidence_feature_compiler_attestation": {"runners": {r: {} for r in RANK}}}


def test_list_shaped_containers_are_unresolved_not_crashes():
    f = _final()
    assert rc.drive43_forward_exclusion({**f, "static_prediction": [RANK]}, None, None) == "RANKING_INVALID"
    assert rc.drive43_forward_exclusion({**f, "evidence_feature_compiler_attestation": [RANK]}, None, None) \
        == "RANKING_ROSTER_UNKNOWN"


def test_forward_run_keeps_bad_files_on_the_roster(tmp_path):
    fa, rs = tmp_path / "runtime/final_artifacts", tmp_path / "runtime/results"
    fa.mkdir(parents=True), rs.mkdir(parents=True)
    ids = [f"KM-JRA-HSN-20261226-R{i:02d}" for i in range(1, 6)]
    (fa / f"{ids[0]}.json").write_bytes(b"\xff\xfe{")
    (fa / f"{ids[1]}.json").write_text(json.dumps([1, 2]))
    (fa / f"{ids[2]}.json").write_text(json.dumps(_final(ids[2])))
    (rs / f"{ids[2]}.json").write_text("{not json")
    (fa / f"{ids[3]}.json").write_text(json.dumps(_final(ids[3])))
    (rs / f"{ids[3]}.json").write_text(json.dumps({"official_result": [1, 2, 3]}))
    (fa / f"{ids[4]}.json").write_text(json.dumps({**_final(ids[4]), "static_prediction": ["1"]}))
    rep = rc.evaluate_drive43_forward(root=tmp_path, saved_at=lambda p: None, n_boot=10, today="20261227")
    why = {x["race_id"]: x["reason"] for x in rep["excluded"]}
    assert why == {ids[0]: "FINAL_PARSE_INVALID", ids[1]: "FILE_ID_MISMATCH", ids[2]: "RESULT_PARSE_INVALID",
                   ids[3]: "RESULT_STRUCTURE_INVALID", ids[4]: "RANKING_INVALID"}
    assert rep["summary"]["verdict"] == "HOLD" and rep["rows"] == []


def test_spelling_does_not_change_heads_or_trios():
    assert rc._d41_key("02") == rc._d41_key(2) == "2"
    assert rc._d41_key("X") == "X"  # non-numbers keep the old string comparison
    t = {"bet_type": "EXACTA", "selection": ["02", "5"]}
    assert rc._d41_is_head(t, "2") and rc._d41_is_head(t, 2) and not rc._d41_is_head(t, "20")
    assert rc._d42_trio({"bet_type": "TRIO", "selection": ["01", "2", "03"]}) == \
        rc._d42_trio({"bet_type": "TRIO", "selection": [1, "02", "3"]})


def test_drive42_plan_same_under_respelling():
    rank = [str(i) for i in range(1, 9)]
    tk = [{"bet_type": "EXACTA", "selection": ["1", "2"], "mec_tier": "CORE"},
          {"bet_type": "EXACTA", "selection": ["2", "1"], "mec_tier": "MEC"},
          {"bet_type": "TRIFECTA", "selection": ["3", "1", "2"], "mec_tier": "MEC"},
          {"bet_type": "EXACTA", "selection": ["4", "1"], "mec_tier": "MEC"}]
    old = [{"bet_type": "TRIO", "selection": ["1", "2", "3"], "mec_tier": "CORE"}]
    f = {"static_prediction": {"ranking": rank}, "final_ticket": {"tickets": tk},
         "w_width_adoption": {"status": "APPLIED", "added_head": "4", "baseline_tickets": old}}
    a = rc.drive42_plan(f)
    g = json.loads(json.dumps(f))
    # the added head stays '4' while the tickets say '04' (mixed spelling, CP028 J28_DUAL)
    for t in g["final_ticket"]["tickets"]:
        t["selection"] = ["0" + s for s in t["selection"]]
    assert a is not None and rc.drive42_plan(g)["remove"] == a["remove"]
