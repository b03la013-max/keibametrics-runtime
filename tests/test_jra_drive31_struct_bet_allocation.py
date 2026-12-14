"""DRIVE31 recorded challenger (Drive 精読 J1 2026-12-14, n171). NON-PRODUCTION shadow candidate only."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc
from test_jra_drive27_role_formation import _with_tickets

ARMS = ["STRUCT_BET_ALLOCATION", "STRUCT_PROD_SAME_COUNT_CONTROL"]


def _race(rule, solo=False):
    g = _with_tickets()                              # W {1,3}, P2 {2,3,4,5}, P3 {4,5,6,7,8}, 30 production tickets
    g["static_prediction"]["aki_jra_v21"] = {"axis_candidate_rule": rule}
    if solo:
        for x in g["role_registry"]:
            if (x["column"], x["runner_id"]) == ("W", 3):
                x["status"] = "EXCLUDED"
    return g


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE31.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-19"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert "n171" in p["adaptation"]


def test_single_axis_exacta_and_trifecta():
    g = _race("SINGLE_AXIS_CANDIDATE", solo=True)
    assert rc.drive31_structure(g) == "SINGLE"
    tk = rc.drive31_tickets(g)
    ex = [tuple(t["selection"]) for t in tk if t["bet_type"] == "EXACTA"]
    tf = [tuple(t["selection"]) for t in tk if t["bet_type"] == "TRIFECTA"]
    assert ex == [(1, 2), (1, 3), (1, 4)]
    assert tf == [(1, 2, 4), (1, 2, 5), (1, 2, 6), (1, 3, 4), (1, 3, 5), (1, 3, 6)]
    assert all(t["stake"] == 100 for t in tk)


def test_single_axis_needs_one_w():
    g = _race("SINGLE_AXIS_WITH_FAILURE_REVIEW")       # two live W -> not single axis
    assert rc.drive31_structure(g) is None and rc.drive31_tickets(g) is None


def test_two_pillars_trio():
    g = _race("TWO_PILLARS_OR_ROLE_DIVERSITY")
    assert rc.drive31_structure(g) == "TWO"
    tk = rc.drive31_tickets(g)
    assert [t["bet_type"] for t in tk] == ["TRIO"] * 4
    assert [tuple(t["selection"]) for t in tk] == [(1, 2, 4), (1, 2, 5), (1, 2, 6), (1, 2, 7)]


def test_forbidden_or_missing_rule_does_not_fire():
    for rule in ("SINGLE_AXIS_FORBIDDEN", None):
        g = _race(rule, solo=True)
        assert not rc.CANDIDATES[ARMS[0]](copy.deepcopy(g))
        assert not rc.CANDIDATES[ARMS[1]](copy.deepcopy(g))


def test_arms_fire_on_same_races_with_same_count():
    for g in (_race("SINGLE_AXIS_CANDIDATE", solo=True), _race("TWO_PILLARS_OR_ROLE_DIVERSITY")):
        a, b = copy.deepcopy(g), copy.deepcopy(g)
        assert rc.CANDIDATES[ARMS[0]](a) and rc.CANDIDATES[ARMS[1]](b)
        assert len(a["_replace_tickets"]) == len(b["_replace_tickets"])
    small = _race("TWO_PILLARS_OR_ROLE_DIVERSITY")
    small["final_ticket"]["tickets"] = small["final_ticket"]["tickets"][:2]
    assert not rc.CANDIDATES[ARMS[0]](copy.deepcopy(small))
    assert not rc.CANDIDATES[ARMS[1]](copy.deepcopy(small))


def test_production_final_untouched():
    g = _race("TWO_PILLARS_OR_ROLE_DIVERSITY")
    before = copy.deepcopy(g)
    rc.CANDIDATES[ARMS[0]](copy.deepcopy(g))
    rc.CANDIDATES[ARMS[1]](copy.deepcopy(g))
    assert g == before
