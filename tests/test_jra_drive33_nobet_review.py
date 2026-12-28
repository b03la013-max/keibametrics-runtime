"""DRIVE33 review (Drive 精読 J1 2026-12-15, n178/n184): no-bet FINALs get a virtual MEC settlement and a §30 class."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

INFO = "KM-JRA-HSN-20261205-R05"      # PAPER (information gate), virtual tickets hit
CAP = "KM-JRA-KYO-20261129-R12"       # MEC minimum capital exceeds the race budget


def _load(rid):
    final = json.loads(Path(f"runtime/final_artifacts/{rid}.json").read_text())
    official = json.loads(Path(f"runtime/results/{rid}.json").read_text())["official_result"]
    return final, official


def test_prereg_is_record_only_review_with_same_count_control():
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE33.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == {"NOBET_COUNTERFACTUAL_REVIEW", "NOBET_PURCHASED_SAME_COUNT_CONTROL"}
    assert p["first_eligible_card"] == "2026-12-19" and {"n178", "n184"} <= set(p["sources"])


def test_gate_reading():
    assert rc.nobet_gate(_load(INFO)[0]) == "INFORMATION"
    assert rc.nobet_gate(_load(CAP)[0]) == "CAPITAL"


def test_virtual_does_not_touch_final_and_classifies():
    final, official = _load(INFO)
    before = copy.deepcopy(final)
    r = rc.classify_nobet(final, official)
    assert final == before and not (final.get("final_ticket") or {}).get("tickets")
    assert r["class"] in rc.NOBET_CLASSES and r["investment"] > 0
    assert r["class"] == ("OPPORTUNITY_LOSS" if r["payout"] > r["investment"] else r["class"])


def test_capital_gate_class():
    final, official = _load(CAP)
    r = rc.classify_nobet(final, official)
    assert r["class"] in ("CAPITAL_ABSTENTION", "PREDICTION_CORRECT_BUDGET_INCOMPATIBLE")
    assert r["class"] == ("PREDICTION_CORRECT_BUDGET_INCOMPATIBLE" if r["roles_correct"] else "CAPITAL_ABSTENTION")


def test_execution_block_when_no_live_w():
    final, official = _load(INFO)
    g = copy.deepcopy(final)
    for x in g["role_registry"]:
        if x["column"] == "W":
            x["status"] = "EXCLUDED"
    r = rc.classify_nobet(g, official)
    assert r["class"] == "EXECUTION_BLOCK" and r["investment"] == 0


def test_review_pairs_same_count_control():
    rep = rc.nobet_review(["20261205"])
    n = rep["NOBET_COUNTERFACTUAL_REVIEW"]["races"]
    assert n == len(rep["rows"]) == rep["NOBET_PURCHASED_SAME_COUNT_CONTROL"]["races"] > 0
    assert rep["classification"].startswith("KNOWN_RESULT_REPLAY")
    paid = {r["race_id"] for r in rep["control_rows"]}
    assert not paid & {r["race_id"] for r in rep["rows"]}


def test_freeze_forward_stores_nobet_virtual_and_forward_eval(tmp_path):
    import datetime as dt, shutil
    rid = INFO
    (tmp_path / "runtime/final_artifacts").mkdir(parents=True)
    shutil.copy(f"runtime/final_artifacts/{rid}.json", tmp_path / f"runtime/final_artifacts/{rid}.json")
    src = (tmp_path / f"runtime/final_artifacts/{rid}.json").read_bytes()
    post = dt.datetime.fromisoformat(json.loads(src)["scheduled_post_at"])
    assert rc.freeze_forward("20261205", root=tmp_path, now=post - dt.timedelta(minutes=30)) == [rid]
    body = json.loads((tmp_path / rc.FWD / rid / "pre_result.json").read_text())
    nv = body["nobet_virtual"]
    assert nv["gate"] == "INFORMATION" and nv["tickets"] and nv["investment"] == 100 * len(nv["tickets"])
    assert (tmp_path / f"runtime/final_artifacts/{rid}.json").read_bytes() == src
    (tmp_path / "runtime/results").mkdir(parents=True)
    res = json.loads(Path(f"runtime/results/{rid}.json").read_text())
    res["official_result"]["captured_at"] = (post + dt.timedelta(hours=1)).isoformat()
    (tmp_path / f"runtime/results/{rid}.json").write_text(json.dumps(res))
    ev = rc.evaluate_nobet_forward(root=tmp_path)
    # HQ3 JRA CP061 (n508): a freeze that is not saved in git before the post, or a card before the
    # DRIVE33/35 registration (20261219), is held with a reason instead of being counted as Forward.
    assert ev["summary"]["races"] == 0 and ev["rows"] == []
    assert [e["race_id"] for e in ev["excluded"]] == [rid] and ev["excluded"][0]["reason"]
    assert ev["classification"] == "PRESTART_RESEARCH_REPLAY / NOT_CERTIFIED"
    assert ev["evidence"]["certified_forward"] == 0
