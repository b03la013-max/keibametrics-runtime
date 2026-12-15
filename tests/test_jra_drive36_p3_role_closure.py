"""DRIVE36 recorded challenger (Drive 精読 J1 2026-12-15, n201 Role→Pair/Third 終端漏れ). NON-PRODUCTION shadow candidate only."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

ARMS = ["P3_ROLE_CLOSURE", "P3_CLOSURE_STATIC_SAME_COUNT_CONTROL"]


def _final(leak=True):
    reg = []
    live = {"W": {"1": "CORE"}, "P2": {"2": "CORE", "3": "PROTECTED"},
            "P3": {"1": "CORE", "2": "CORE", "3": "CORE", "4": "CORE", "5": "CONDITIONAL", "9": "PROTECTED"}}
    for col in ("W", "P2", "P3"):
        for r in range(1, 11):
            reg.append({"column": col, "runner_id": r, "status": live[col].get(str(r), "EXCLUDED")})
    pairs = [{"head": 1, "second": 2, "status": "PURCHASE"}, {"head": 1, "second": 3, "status": "PROTECT"},
             {"head": 1, "second": 6, "status": "EXCLUDE"}]
    thirds = []
    for h, s in ((1, 2), (1, 3)):
        for t in (2, 3, 4) + (() if leak else (5, 9)):
            if t not in (h, s):
                thirds.append({"head": h, "second": s, "third": t, "status": "PURCHASE"})
    thirds.append({"head": 1, "second": 2, "third": 9, "status": "EXCLUDE"})
    return {"race_id": "KM-JRA-TST-20261219-R01", "role_registry": reg, "pair_dispositions": pairs,
            "third_dispositions": thirds, "static_prediction": {"ranking": [1, 2, 3, 6, 9, 4, 7, 5, 8, 10]},
            "final_ticket": {"tickets": [{"bet_type": "EXACTA", "selection": [1, 2], "stake": 100}]}}


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE36.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-19"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert "n201" in p["adaptation"]


def test_termination_counts_open_and_not_applicable():
    pt = rc.p3_termination(_final())
    # P3 = 1,2,3,4,5,9 ; 1 is head of every live pair (N/A) ; 2,3 terminated under the other pair ; 4 terminated
    assert pt["expected"] == 6 and pt["terminated"] == 3 and pt["not_applicable"] == 1
    assert pt["open"] == ["9", "5"]                    # Static order; 9 has only an EXCLUDE third, 5 none
    assert rc.p3_termination(_final(leak=False))["open"] == []


def test_candidate_closes_open_p3_under_every_live_pair():
    g = _final()
    assert rc.CANDIDATES["P3_ROLE_CLOSURE"](g)
    th = {(x["head"] if isinstance(x["head"], str) else str(x["head"]), str(x["second"]), str(x["third"])): x["status"]
          for x in g["third_dispositions"]}
    for t in ("9", "5"):
        assert th[("1", "2", t)] == "PROTECT" and th[("1", "3", t)] == "PROTECT"
    assert ("1", "6", "9") not in th                   # excluded pair untouched
    st = {str(x["runner_id"]): x["status"] for x in g["role_registry"] if x["column"] == "P3"}
    assert st["5"] == "PROTECTED" and st["9"] == "PROTECTED"
    assert rc.p3_termination(g)["open"] == []


def test_control_same_count_by_static_outside_p3():
    a, b = _final(), _final()
    cand, ctl = rc.drive36_picks(a)
    assert len(cand) == len(ctl) == 2 and ctl == ["6", "7"]
    assert rc.CANDIDATES[ARMS[1]](b)
    st = {str(x["runner_id"]): x["status"] for x in b["role_registry"] if x["column"] == "P3"}
    assert st["6"] == "PROTECTED" and st["7"] == "PROTECTED" and st["5"] == "CONDITIONAL"


def test_no_fire_without_leak_or_production_tickets():
    assert not any(rc.CANDIDATES[a](_final(leak=False)) for a in ARMS)
    g = _final(); g["final_ticket"] = {"tickets": []}
    assert not any(rc.CANDIDATES[a](copy.deepcopy(g)) for a in ARMS)


def test_production_final_untouched():
    g = _final(); snap = copy.deepcopy(g)
    rc.p3_termination(g); rc.drive36_picks(g)
    for a in ARMS:
        rc.CANDIDATES[a](copy.deepcopy(g))
    assert g == snap
