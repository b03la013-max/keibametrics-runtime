"""DRIVE40 recorded challenger (Drive 精読 J1 2026-12-16, n223 Core W third-column coverage). NON-PRODUCTION only."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

ARMS = ["CORE_W_THIRD_COVERAGE", "STATIC_P3_THIRD_SAME_PAIR_CONTROL"]


def _final(tri=((1, 2, 3),), extra_p3=True):
    rows = [(1, "W", "CORE"), (9, "W", "CORE"), (1, "P2", "CORE"), (2, "P2", "CORE"), (4, "P2", "PROTECTED"),
            (5, "P2", "EXCLUDED"), (1, "P3", "CORE"), (2, "P3", "CORE"), (4, "P3", "CORE")]
    if extra_p3:
        rows += [(3, "P3", "CORE"), (6, "P3", "PROTECTED")]
    reg = [{"runner_id": str(r), "column": c, "status": st} for r, c, st in rows]
    tk = [{"bet_type": "TRIFECTA", "selection": list(t), "stake": 100} for t in tri]
    tk.append({"bet_type": "EXACTA", "selection": [1, 2], "stake": 100})
    return {"race_id": "KM-JRA-TST-20261219-R01", "role_registry": reg,
            "static_prediction": {"ranking": ["1", "4", "2", "6", "3", "9", "5"]}, "final_ticket": {"tickets": tk}}


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE40.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-19"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert "n223" in p["adaptation"]


def test_plan_uses_best_static_core_w_and_p2_p3():
    # W=1 (Static 1st over 9); P2 without W: 4,2 (Static order); P3 outside {1,4,2}: 6 before 3
    assert rc.drive40_plan(_final()) == ("1", "4", "2", "6")


def test_same_pair_same_count_only_third_differs():
    k, c = rc.drive40_tickets(_final()), rc.drive40_tickets(_final(), control=True)
    assert [t["selection"] for t in k] == [[4, 2, 1], [2, 4, 1]]
    assert [t["selection"] for t in c] == [[4, 2, 6], [2, 4, 6]]
    assert all(t["bet_type"] == "TRIFECTA" and t["stake"] == 100 for t in k + c)


def test_no_fire_when_w_already_third_or_no_trifecta_or_no_p3():
    assert rc.drive40_plan(_final(tri=((2, 4, 1),))) is None
    assert rc.drive40_plan(_final(tri=())) is None
    assert rc.drive40_plan(_final(extra_p3=False)) is None


def test_arms_fire_and_production_final_untouched():
    g = _final()
    before = copy.deepcopy(g)
    for arm in ARMS:
        f = copy.deepcopy(g)
        assert rc.CANDIDATES[arm](f)
        assert len(f["_replace_tickets"]) == 2
    assert g == before
