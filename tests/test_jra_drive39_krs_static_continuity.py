"""DRIVE39 recorded challenger (Drive 精読 J1 2026-12-15, n212 KRS vs Static same-count continuation). NON-PRODUCTION only."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

ARMS = ["KRS_TOP5_CONTINUITY", "STATIC_SAME_COUNT_CONTINUITY_CONTROL"]


def _final(occ=None, tickets=True):
    reg = [{"runner_id": r, "column": c, "status": st} for r, c, st in
           [(1, "W", "CORE"), (2, "P2", "CORE"), (3, "P3", "CORE"), (4, "P3", "PROTECTED"),
            (5, "P3", "CORE"), (6, "P3", "CORE"), (7, "P3", "EXCLUDED")]]
    pairs = [{"head": 1, "second": 2, "status": "PURCHASE"}, {"head": 2, "second": 1, "status": "EXCLUDE"}]
    thirds = [{"head": 1, "second": 2, "third": 6, "status": "EXCLUDE", "reason": "SCRATCH_STRUCTURAL"}]
    occ = occ if occ is not None else [{"W": 1, "P2": 2, "P3": 5}, {"W": 1, "P2": 2, "P3": 6},
                                       {"W": 1, "P2": 2, "P3": 7}, {"W": 9, "P2": 9, "P3": 9},
                                       {"W": 1, "P2": 2, "P3": 4}, {"W": 1, "P2": 2, "P3": 3}]
    tk = [{"bet_type": "TRIFECTA", "selection": [1, 2, 3], "stake": 300}] if tickets else []
    return {"race_id": "KM-JRA-TST-20261219-R01", "role_registry": reg, "pair_dispositions": pairs,
            "third_dispositions": thirds, "krs_prediction_utility": {"top_trifecta_occurrence": occ},
            "static_prediction": {"ranking": [1, 2, 3, 4, 6, 5, 7]}, "final_ticket": {"tickets": tk}}


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE39.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-19"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert "n212" in p["adaptation"]


def test_pool_matches_common_exact_rule():
    # production 1>2>3 removed, 1>2>6 hard-excluded, 7 not live P3, 2>1 pair excluded
    assert rc.drive39_pool(_final()) == [("1", "2", "4"), ("1", "2", "5")]


def test_same_count_krs_vs_static():
    f2 = _final(occ=[{"W": 1, "P2": 2, "P3": 6}, {"W": 1, "P2": 2, "P3": 5}])   # 6 is hard-excluded -> only 5 ranked
    k2, c2 = rc.drive39_tickets(f2), rc.drive39_tickets(f2, control=True)
    assert [t["selection"] for t in k2] == [[1, 2, 5]]
    assert [t["selection"] for t in c2] == [[1, 2, 4]]                # Static: 4 before 5
    assert all(t["bet_type"] == "TRIFECTA" and t["stake"] == 100 for t in k2 + c2)


def test_no_fire_when_equal_set_none_ranked_or_no_tickets():
    assert rc.drive39_selections(_final()) is None                     # KRS picks whole pool == Static same count
    assert rc.drive39_selections(_final(occ=[{"W": 9, "P2": 9, "P3": 9}])) is None
    assert rc.drive39_selections(_final(occ=[{"W": 1, "P2": 2, "P3": 5}], tickets=False)) is None


def test_arms_fire_and_production_final_untouched():
    g = _final(occ=[{"W": 1, "P2": 2, "P3": 5}])
    before = copy.deepcopy(g)
    for arm in ARMS:
        f = copy.deepcopy(g)
        assert rc.CANDIDATES[arm](f)
        assert len(f["_replace_tickets"]) == 1
    assert g == before
