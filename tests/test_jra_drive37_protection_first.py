"""DRIVE37 recorded challenger (Drive 精読 J1 2026-12-15, n189 PROTECTION_FIRST). NON-PRODUCTION shadow candidate only."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

ARMS = ["PROTECTION_FIRST", "TRIFECTA_FIRST_SAME_POOL_CONTROL"]


def _final(n=6):
    pairs = [{"head": 1, "second": 3, "status": "PROTECT"}, {"head": 1, "second": 2, "status": "PURCHASE"},
             {"head": 1, "second": 6, "status": "EXCLUDE"}, {"head": 4, "second": 4, "status": "PURCHASE"}]
    thirds = []
    for h, s in ((1, 2), (1, 3)):
        for t in (5, 3, 2, 4):
            if t not in (h, s):
                thirds.append({"head": h, "second": s, "third": t, "status": "PURCHASE"})
    thirds.append({"head": 1, "second": 2, "third": 9, "status": "EXCLUDE"})
    tk = [{"bet_type": "TRIFECTA", "selection": [1, 2, 3], "stake": 300, "mec_tier": "CORE"}] * n
    return {"race_id": "KM-JRA-TST-20261219-R01", "pair_dispositions": pairs, "third_dispositions": thirds,
            "static_prediction": {"ranking": [1, 2, 3, 4, 5, 6, 7, 8, 9]}, "final_ticket": {"tickets": tk}}


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE37.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-19"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert "n189" in p["adaptation"]


def test_pool_uses_live_pairs_and_pair_local_thirds_only():
    pool = rc.drive37_pool(_final())
    assert [t["selection"] for t in pool["EXACTA"]] == [[1, 2], [1, 3]]      # PURCHASE first; EXCLUDE / head=second dropped
    assert [t["selection"] for t in pool["TRIFECTA"]] == [[1, 2, 3], [1, 2, 4], [1, 2, 5], [1, 3, 2], [1, 3, 4], [1, 3, 5]]
    assert [t["selection"] for t in pool["TRIO"]] == [[1, 2, 3], [1, 2, 4], [1, 2, 5], [1, 3, 4], [1, 3, 5]]  # dedup sets
    assert all(9 not in t["selection"] for b in pool.values() for t in b)


def test_same_count_priority_and_control_reverse():
    f = _final(6)
    cand = rc.drive37_tickets(f)
    ctl = rc.drive37_tickets(f, control=True)
    assert len(cand) == len(ctl) == 6
    assert [t["bet_type"] for t in cand] == ["EXACTA"] * 2 + ["TRIO"] * 4
    assert [t["bet_type"] for t in ctl] == ["TRIFECTA"] * 6
    assert all(t["stake"] == 100 for t in cand + ctl)


def test_no_fire_when_pool_not_larger_than_production():
    assert rc.drive37_tickets(_final(13)) is None                          # pool is exactly 13
    assert rc.drive37_tickets(_final(0)) is None
    assert len(rc.drive37_tickets(_final(12))) == 12


def test_arms_fire_and_production_final_untouched():
    g = _final()
    before = copy.deepcopy(g)
    for arm in ARMS:
        f = copy.deepcopy(g)
        assert rc.CANDIDATES[arm](f)
        assert len(f["_replace_tickets"]) == 6
    assert g == before
    assert not rc.CANDIDATES["PROTECTION_FIRST"]({"final_ticket": {"tickets": []}})
