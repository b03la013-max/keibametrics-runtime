"""DRIVE34 recorded challenger (Drive 精読 J1 2026-12-15, n176/n229). NON-PRODUCTION shadow candidate only."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc
from test_jra_drive27_role_formation import _with_tickets

ARMS = ["P3_HOLD_TRIFECTA", "STATIC_ORDER_TRIFECTA_SAME_COUNT_CONTROL"]


def _race():
    return _with_tickets()                             # W {1,3}, P2 {2,3,4,5}, P3 {4,5,6,7,8}, 30 production tickets


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE34.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-19"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert "n176" in p["adaptation"] and "n229" in p["adaptation"]


def test_p3_hold_shape_without_pair_local_exclusion():
    g = _race()
    g["third_dispositions"] = [{"head": "1", "second": "2", "third": "6", "status": "EXCLUDE"}]
    tk = rc.drive34_tickets(g)
    head = rc._static_sorted(g, rc._live(g, "W"))[0]
    assert all(t["bet_type"] == "TRIFECTA" and t["stake"] == 100 for t in tk)
    assert {t["selection"][0] for t in tk} == {int(head)}
    seconds = rc.drive34_head_local_p2(g, head)
    assert len(seconds) == 2 and head not in seconds
    for s2 in seconds:
        thirds = [t["selection"][2] for t in tk if t["selection"][1] == int(s2)]
        assert len(thirds) == 4 and int(head) not in thirds and int(s2) not in thirds
    assert len(tk) <= 8
    # pair-local EXCLUDE is not applied, and the audit lists candidate trifectas not purchased/protected by production
    assert len(rc.drive34_pair_local_drop(g)) == len(tk)


def test_head_local_p2_prefers_pair_dispositions():
    g = _race()
    head = rc._static_sorted(g, rc._live(g, "W"))[0]
    g["pair_dispositions"] = [{"head": head, "second": "5", "status": "PURCHASE"},
                              {"head": head, "second": "4", "status": "EXCLUDE"}]
    sec = rc.drive34_head_local_p2(g, head)
    assert sec[0] == "5" and "4" != sec[0]


def test_control_same_count_static_only():
    g = _race()
    a, b = copy.deepcopy(g), copy.deepcopy(g)
    assert rc.CANDIDATES[ARMS[0]](a) and rc.CANDIDATES[ARMS[1]](b)
    assert len(a["_replace_tickets"]) == len(b["_replace_tickets"])
    rank = [str(r) for r in g["static_prediction"]["ranking"]]
    assert all(t["selection"][0] == int(rank[0]) for t in b["_replace_tickets"])
    assert all(str(t["selection"][1]) in rank[1:3] and str(t["selection"][2]) in rank[1:6] for t in b["_replace_tickets"])


def test_no_fire_without_production_or_w():
    g = _race()
    g["final_ticket"]["tickets"] = []
    assert not rc.CANDIDATES[ARMS[0]](copy.deepcopy(g)) and not rc.CANDIDATES[ARMS[1]](copy.deepcopy(g))
    h = _race()
    for x in h["role_registry"]:
        if x["column"] == "W":
            x["status"] = "EXCLUDED"
    assert rc.drive34_tickets(h) is None
    assert not rc.CANDIDATES[ARMS[0]](copy.deepcopy(h)) and not rc.CANDIDATES[ARMS[1]](copy.deepcopy(h))


def test_production_final_untouched():
    g = _race()
    before = copy.deepcopy(g)
    rc.CANDIDATES[ARMS[0]](copy.deepcopy(g))
    rc.CANDIDATES[ARMS[1]](copy.deepcopy(g))
    rc.drive34_pair_local_drop(g)
    assert g == before
