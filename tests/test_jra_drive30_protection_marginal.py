"""DRIVE30 recorded challenger (Drive 精読 J1 2026-12-14, n172). NON-PRODUCTION shadow candidate only."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc
from test_jra_drive27_role_formation import _with_tickets

ARMS = ["CORE_ONLY_DROP_PROTECTION", "CORE_DROP_SAME_COUNT_CONTROL"]


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE30.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-19"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert "n172" in p["adaptation"]
    assert rc.DRIVE30_OUTER == ("PROTECTION", "TAIL")


def test_candidate_keeps_core_side_only():
    g = _with_tickets()                              # EXACTA: 1 CORE + 3 PROTECTION, 20 TRIFECTA CORE, 6 TRIO TAIL
    tk = g["final_ticket"]["tickets"]
    tk[5]["stake"] = 300
    out = rc.drive30_core_only(tk)
    assert len(out) == 21
    assert all(t["mec_tier"] == "CORE" for t in out)
    assert any(t["stake"] == 300 for t in out)       # original stakes
    assert all(t in tk for t in out)


def test_control_drops_same_count_from_core_tail():
    tk = _with_tickets()["final_ticket"]["tickets"]
    out = rc.drive30_core_drop_control(tk)
    assert len(out) == len(tk) - 9                   # 3 PROTECTION + 6 TAIL = 9 outer
    assert sum(t["mec_tier"] in rc.DRIVE30_OUTER for t in out) == 9
    kept_core = [t for t in out if t["mec_tier"] not in rc.DRIVE30_OUTER]
    assert kept_core == [t for t in tk if t["mec_tier"] not in rc.DRIVE30_OUTER][:12]


def test_untiered_counts_as_core_and_no_fire_cases():
    only_core = [{"bet_type": "EXACTA", "selection": [1, 2], "stake": 100, "mec_tier": "CORE"}] * 4
    assert rc.drive30_core_only(only_core) is None and rc.drive30_core_drop_control(only_core) is None
    only_prot = [{"bet_type": "EXACTA", "selection": [1, 2], "stake": 100, "mec_tier": "PROTECTION"}] * 3
    assert rc.drive30_core_only(only_prot) is None
    mixed = [{"bet_type": "EXACTA", "selection": [1, 2], "stake": 100}] * 2 + only_prot[:1]
    assert len(rc.drive30_core_only(mixed)) == 2     # no mec_tier -> CORE side
    small = [{"bet_type": "EXACTA", "selection": [1, 2], "stake": 100, "mec_tier": "CORE"}] + only_prot[:1]
    assert rc.drive30_core_drop_control(small) is None   # CORE side must exceed outer count


def test_arms_fire_and_production_final_untouched():
    g = _with_tickets()
    before = copy.deepcopy(g)
    for arm in ARMS:
        f = copy.deepcopy(g)
        assert rc.CANDIDATES[arm](f)
        assert f["_replace_tickets"]
    assert g == before
    assert not rc.CANDIDATES["CORE_ONLY_DROP_PROTECTION"]({"final_ticket": {"tickets": []}})
