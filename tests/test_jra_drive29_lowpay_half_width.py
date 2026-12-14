"""DRIVE29 recorded challenger (Drive 精読 J1 2026-12-14, n139). NON-PRODUCTION shadow candidate only."""
import collections, copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc
from test_jra_drive27_role_formation import _with_tickets

ARMS = ["LOWPAY_STRUCT_HALF_WIDTH", "NONLOWPAY_HALF_WIDTH_CONTROL"]


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE29.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-19"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert "n139" in p["adaptation"]
    assert (rc.DRIVE29_FIELD_MAX, rc.DRIVE29_FAV_ODDS_MAX, rc.DRIVE29_MIN_TICKETS) == (10, 2.0, 8)


def test_low_payout_definition():
    assert rc.drive29_low_payout((10, 5.0)) and rc.drive29_low_payout((16, 2.0))
    assert not rc.drive29_low_payout((11, 2.1))


def test_half_keeps_mix_core_first_and_stakes():
    g = _with_tickets()                              # 4 EXACTA + 20 TRIFECTA + 6 TRIO = 30
    tk = g["final_ticket"]["tickets"]
    tk[1]["stake"] = 300
    half = rc.drive29_half(tk)
    assert len(half) == 15
    mix = collections.Counter(t["bet_type"] for t in half)
    assert mix == {"TRIFECTA": 10, "TRIO": 3, "EXACTA": 2}
    assert [t["mec_tier"] for t in half if t["bet_type"] == "EXACTA"][0] == "CORE"
    assert any(t["stake"] == 300 for t in half)      # original stake kept (not reset to 100)
    assert all(t in tk for t in half)                # subset of Production, original stakes
    assert rc.drive29_half(tk[:7]) is None           # fewer than 8 points: no arm


def test_arms_split_races_by_structure(monkeypatch):
    for struct, fires in (((9, 6.0), "LOWPAY_STRUCT_HALF_WIDTH"), ((16, 1.8), "LOWPAY_STRUCT_HALF_WIDTH"),
                          ((16, 4.5), "NONLOWPAY_HALF_WIDTH_CONTROL")):
        monkeypatch.setattr(rc, "market_structure", lambda f, root=rc.ROOT, s=struct: s)
        for arm in ARMS:
            g = _with_tickets()
            assert rc.CANDIDATES[arm](g) == (arm == fires)
            if arm == fires:
                assert len(g["_replace_tickets"]) == 15
    monkeypatch.setattr(rc, "market_structure", lambda f, root=rc.ROOT: None)
    assert not any(rc.CANDIDATES[a](_with_tickets()) for a in ARMS)


def test_production_final_untouched(monkeypatch):
    monkeypatch.setattr(rc, "market_structure", lambda f, root=rc.ROOT: (8, 3.0))
    g = _with_tickets()
    before = copy.deepcopy(g)
    rc.CANDIDATES["LOWPAY_STRUCT_HALF_WIDTH"](copy.deepcopy(g))
    assert g == before
