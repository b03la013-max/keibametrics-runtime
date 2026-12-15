"""DRIVE38 recorded challenger (Drive 精読 J1 2026-12-15, n202 Head-local P2 re-rank vs Global copy). NON-PRODUCTION only."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

ARMS = ["HEAD_LOCAL_P2_RERANK", "GLOBAL_P2_COPY_SAME_COUNT_CONTROL"]


def _final(occ=None, tickets=True):
    reg = [{"runner_id": r, "column": c, "status": st} for r, c, st in
           [(1, "W", "CORE"), (2, "W", "PROTECTED"), (3, "W", "EXCLUDED"),
            (2, "P2", "CORE"), (3, "P2", "CORE"), (4, "P2", "PROTECTED"), (5, "P2", "CORE"), (6, "P2", "EXCLUDED")]]
    pairs = [{"head": 1, "second": s, "status": "PURCHASE"} for s in (2, 3, 4)] + \
            [{"head": 2, "second": 3, "status": "PROTECT"}, {"head": 2, "second": 5, "status": "EXCLUDE"}]
    occ = occ if occ is not None else [{"W": 1, "P2": 5, "count": 9}, {"W": 1, "P2": 6, "count": 8},
                                       {"W": 1, "P2": 4, "count": 7}, {"W": 2, "P2": 3, "count": 5}]
    return {"race_id": "KM-JRA-TST-20261219-R01", "role_registry": reg, "pair_dispositions": pairs,
            "krs_prediction_utility": {"top_exacta_occurrence": occ},
            "static_prediction": {"ranking": [1, 2, 3, 4, 5, 6]},
            "final_ticket": {"tickets": [{"bet_type": "EXACTA", "selection": [1, 2], "stake": 500}] if tickets else []}}


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE38.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-19"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert "n202" in p["adaptation"]


def test_same_heads_width_and_count():
    f = _final()
    assert rc.drive38_widths(f) == {"1": 2, "2": 1}
    cand = rc.drive38_tickets(f)
    ctl = rc.drive38_tickets(f, control=True)
    assert [t["selection"] for t in cand] == [[1, 5], [1, 4], [2, 3]]   # occurrence order; 6 is not live P2
    assert [t["selection"] for t in ctl] == [[1, 2], [1, 3], [2, 3]]    # Static global order
    assert len(cand) == len(ctl) and all(t["bet_type"] == "EXACTA" and t["stake"] == 100 for t in cand + ctl)


def test_no_fire_when_sets_equal_or_no_production_tickets():
    same = _final(occ=[{"W": 1, "P2": 3, "count": 9}, {"W": 1, "P2": 2, "count": 8}])
    assert rc.drive38_tickets(same) is None                               # same set {2,3}, only order differs
    assert rc.drive38_tickets(_final(tickets=False)) is None


def test_arms_fire_and_production_final_untouched():
    g = _final()
    before = copy.deepcopy(g)
    for arm in ARMS:
        f = copy.deepcopy(g)
        assert rc.CANDIDATES[arm](f)
        assert len(f["_replace_tickets"]) == 3
    assert g == before
