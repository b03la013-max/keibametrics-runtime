"""DRIVE26 recorded challenger (Drive 精読 J1 2026-12-14, n190). NON-PRODUCTION shadow candidate only."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc
from test_jra_drive16_kansai_young_growth import _final

ARMS = ["SOLO_W_HIGH_ASI_STATIC2", "SOLO_W_HIGH_ASI_MARKET_CONTROL"]


def _w(g):
    return sorted(x["runner_id"] for x in g["role_registry"] if x["column"] == "W" and x["status"] in rc.LIVE)


def _with_asi(asi):
    g = copy.deepcopy(_final())
    if asi is not None:
        g["static_prediction"]["aki_jra_v21"] = {"axes": {"ASI": asi}}
    return g


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE26.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-19"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert "n190" in p["adaptation"] and rc.DRIVE26_ASI_MIN == 75.0


def test_solo_w_asi():
    assert rc.solo_w_asi(_with_asi(80)) == 80.0
    assert rc.solo_w_asi(_with_asi(None)) is None
    assert rc.solo_w_asi(_with_asi("x")) is None
    g = _with_asi(80)
    rc._promote(g, "W", 2, "T")                      # two W heads -> not solo
    assert rc.solo_w_asi(g) is None


def test_arm_fires_only_on_high_asi_with_same_count_control(monkeypatch):
    monkeypatch.setattr(rc, "_drive26_market", lambda f, root=rc.ROOT: ["1", "2", "7", "3"])
    g = _with_asi(75)
    assert rc.CANDIDATES["SOLO_W_HIGH_ASI_STATIC2"](g)
    assert _w(g) == [1, 2]                           # Static 2nd
    c = _with_asi(75)
    assert rc.CANDIDATES["SOLO_W_HIGH_ASI_MARKET_CONTROL"](c)
    assert _w(c) == [1, 7]                           # market top outside W, not the Static 2nd
    for asi in (74.9, None):
        assert not rc.CANDIDATES["SOLO_W_HIGH_ASI_STATIC2"](_with_asi(asi))
        assert not rc.CANDIDATES["SOLO_W_HIGH_ASI_MARKET_CONTROL"](_with_asi(asi))
    monkeypatch.setattr(rc, "_drive26_market", lambda f, root=rc.ROOT: None)
    assert not rc.CANDIDATES["SOLO_W_HIGH_ASI_STATIC2"](_with_asi(90))   # same firing races only
    assert not rc.CANDIDATES["SOLO_W_HIGH_ASI_MARKET_CONTROL"](_with_asi(90))


def test_production_final_untouched(monkeypatch):
    monkeypatch.setattr(rc, "_drive26_market", lambda f, root=rc.ROOT: ["1", "2", "7"])
    g = _with_asi(90)
    before = copy.deepcopy(g)
    rc.CANDIDATES["SOLO_W_HIGH_ASI_STATIC2"](copy.deepcopy(g))
    assert g == before
