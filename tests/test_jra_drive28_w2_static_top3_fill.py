"""DRIVE28 recorded challenger (Drive 精読 J1 2026-12-14, n173). NON-PRODUCTION shadow candidate only."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc
from test_jra_drive16_kansai_young_growth import _final

ARMS = ["W2_STATIC_TOP3_FILL", "W2_STATIC_TOP3_MARKET_CONTROL"]


def _w(g):
    return sorted(x["runner_id"] for x in g["role_registry"] if x["column"] == "W" and x["status"] in rc.LIVE)


def _two_w():
    g = copy.deepcopy(_final())
    rc._promote(g, "W", 2, "T")                      # W = {1, 2}
    return g


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE28.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-19"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert "n173" in p["adaptation"]


def test_fires_only_with_two_w_and_same_count_control(monkeypatch):
    monkeypatch.setattr(rc, "market_ranking", lambda f, root=rc.ROOT: ["1", "3", "8", "2"])
    g = _two_w()
    assert rc.CANDIDATES["W2_STATIC_TOP3_FILL"](g)
    assert _w(g) == [1, 2, 3]                        # Static 3rd = best Static top-3 outside W
    c = _two_w()
    assert rc.CANDIDATES["W2_STATIC_TOP3_MARKET_CONTROL"](c)
    assert _w(c) == [1, 2, 8]                        # market top outside W, not the added horse
    solo = copy.deepcopy(_final())                   # single W is left to W_PLUS_STATIC2 / DRIVE26
    assert not rc.CANDIDATES["W2_STATIC_TOP3_FILL"](solo)
    assert not rc.CANDIDATES["W2_STATIC_TOP3_MARKET_CONTROL"](copy.deepcopy(_final()))
    three = _two_w()
    rc._promote(three, "W", 3, "T")                  # Static top-3 already all in W
    assert not rc.CANDIDATES["W2_STATIC_TOP3_FILL"](three)
    monkeypatch.setattr(rc, "market_ranking", lambda f, root=rc.ROOT: None)
    assert not rc.CANDIDATES["W2_STATIC_TOP3_FILL"](_two_w())          # same firing races only
    assert not rc.CANDIDATES["W2_STATIC_TOP3_MARKET_CONTROL"](_two_w())


def test_added_head_gets_mirrored_pairs(monkeypatch):
    monkeypatch.setattr(rc, "market_ranking", lambda f, root=rc.ROOT: ["1", "3", "8"])
    g = _two_w()
    rc.CANDIDATES["W2_STATIC_TOP3_FILL"](g)
    heads = {str(p["head"]) for p in g["pair_dispositions"]}
    assert "3" in heads                              # W2 -> P2 exacta structure exists


def test_production_final_untouched(monkeypatch):
    monkeypatch.setattr(rc, "market_ranking", lambda f, root=rc.ROOT: ["1", "3", "8"])
    g = _two_w()
    before = copy.deepcopy(g)
    rc.CANDIDATES["W2_STATIC_TOP3_FILL"](copy.deepcopy(g))
    assert g == before
