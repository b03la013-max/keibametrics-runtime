"""DRIVE15 recorded challengers (Drive 精読 J2 2026-12-07). NON-PRODUCTION shadow candidates only."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

PAIRS = [("WIND6_HEAVY_Q1_P3", "WIND6_HEAVY_Q1_MARKET_CONTROL"),
         ("FIRST1000_SPRINT_FRONT_P3", "FIRST1000_SPRINT_FRONT_MARKET_CONTROL")]
ARMS = [a for p in PAIRS for a in p]


def _final():
    reg = []
    for col, live in (("W", [1]), ("P2", [2, 3]), ("P3", [4, 5])):
        for r in range(1, 11):
            reg.append({"column": col, "runner_id": r, "status": "CORE" if r in live else "EXCLUDED"})
    return {"race_id": "KM-JRA-NKY-20261212-R01", "static_prediction": {"ranking": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]},
            "role_registry": reg, "pair_dispositions": [{"head": 1, "second": 2, "status": "CORE"}],
            "third_dispositions": []}


def _p3(g):
    return sorted(x["runner_id"] for x in g["role_registry"] if x["column"] == "P3" and x["status"] in rc.LIVE)


def _runners(weights):
    return {str(i): {"horse_no": i, "current_body_weight": w, "recent_runs": []} for i, w in enumerate(weights, 1)}


def _patch(monkeypatch, runners, ctx, market, wind):
    monkeypatch.setattr(rc, "race_card", lambda f, root=rc.ROOT: (ctx, runners))
    monkeypatch.setattr(rc, "market_ranking", lambda f, root=rc.ROOT: list(market))
    monkeypatch.setattr(rc, "jma_wind", lambda f, root=rc.ROOT: wind)


def test_registered_with_controls_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE15.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-12"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert "n105" in p["adaptation"]


def test_heavy_q1_relative_with_ties():
    r = _runners([440, 450, 460, 470, 480, 490, 500, 500, 430, 420])
    assert rc.heavy_q1(r) == {"7", "8", "6"}          # ceil(10/4)=3 -> >=490
    assert rc.heavy_q1(_runners([500, 510, 0])) == set()   # fewer than 4 weights
    r2 = _runners([450, 460, 470, 480, 480])
    assert rc.heavy_q1(r2) == {"4", "5"}              # ceil(5/4)=2 -> >=480, ties included


def test_first1000_sprint_front():
    ctx = {"distance_m": 1000}
    run = lambda d, fp: {"distance_m": d, "passing_positions": [fp, fp], "field_size": 16}
    assert rc.first1000_sprint_front(ctx, {"recent_runs": [run(1200, 2)]})
    assert rc.first1000_sprint_front(ctx, {"recent_runs": [run(1600, 9), run(1400, 1)]})
    assert not rc.first1000_sprint_front(ctx, {"recent_runs": [run(1200, 3)]})               # not front
    assert not rc.first1000_sprint_front(ctx, {"recent_runs": [run(1200, 1), run(1000, 5)]})  # has run 1000m
    assert not rc.first1000_sprint_front({"distance_m": 1200}, {"recent_runs": [run(1400, 1)]})


def test_wind_arm_fires_only_at_6ms_and_control_same_count(monkeypatch):
    r = _runners([440, 450, 460, 470, 480, 490, 500, 510, 430, 420])   # q1 = 8,7,6
    market = ["1", "2", "9", "10", "3", "4", "5", "6", "7", "8"]
    _patch(monkeypatch, r, {"distance_m": 1600, "surface": "芝"}, market, 5.9)
    assert not rc.CANDIDATES["WIND6_HEAVY_Q1_P3"](copy.deepcopy(_final()))
    _patch(monkeypatch, r, {"distance_m": 1600, "surface": "芝"}, market, 6.0)
    g = copy.deepcopy(_final())
    assert rc.CANDIDATES["WIND6_HEAVY_Q1_P3"](g)
    assert _p3(g) == [4, 5, 6, 7]                     # Static order among band 6,7,8 -> max 2
    c = copy.deepcopy(_final())
    assert rc.CANDIDATES["WIND6_HEAVY_Q1_MARKET_CONTROL"](c)
    assert _p3(c) == [1, 2, 4, 5]                     # market order outside band and P3, same count
    _patch(monkeypatch, r, {"distance_m": 1600}, market, None)
    assert not rc.CANDIDATES["WIND6_HEAVY_Q1_MARKET_CONTROL"](copy.deepcopy(_final()))


def test_no_market_no_fire(monkeypatch):
    r = _runners([440, 450, 460, 470, 480, 490, 500, 510, 430, 420])
    monkeypatch.setattr(rc, "race_card", lambda f, root=rc.ROOT: ({"distance_m": 1600}, r))
    monkeypatch.setattr(rc, "market_ranking", lambda f, root=rc.ROOT: None)
    monkeypatch.setattr(rc, "jma_wind", lambda f, root=rc.ROOT: 9.0)
    for a in ARMS:
        assert not rc.CANDIDATES[a](copy.deepcopy(_final()))
