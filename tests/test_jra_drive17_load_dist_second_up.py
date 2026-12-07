"""DRIVE17 recorded challengers (Drive 精読 J2 2026-12-07). NON-PRODUCTION shadow candidates only."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc
from test_jra_drive16_kansai_young_growth import _final, _p3, _patch

PAIRS = [("LOAD_DIST_LIGHT_P3", "LOAD_DIST_LIGHT_MARKET_CONTROL"),
         ("SECOND_UP_P3", "SECOND_UP_MARKET_CONTROL")]
ARMS = [a for p in PAIRS for a in p]


def test_registered_with_controls_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE17.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-12"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert {"n96", "n299"} <= set(p["adaptation"])


def test_load_dist_lengths():
    runners = {str(i): {"assigned_weight": w} for i, w in enumerate([58, 56, 56, 54, 52], 1)}   # mean 55.2
    L = rc.load_dist_lengths({"distance_m": 2400, "weight_rule": "ハンデ"}, runners)
    assert L["5"] == round(3.2 * 1.5, 3) and L["4"] == round(1.2 * 1.5, 3) and L["1"] < 0
    S = rc.load_dist_lengths({"distance_m": 1200, "weight_rule": "ハンデ"}, runners)
    assert S["5"] == 2.4 and S["4"] < 2.0                              # 同じ kg 差でも短距離は小さい
    assert rc.load_dist_lengths({"distance_m": 2400, "weight_rule": "定量"}, runners) == {}
    assert rc.load_dist_lengths({"distance_m": 2400, "weight_rule": "別定"}, dict(list(runners.items())[:3])) == {}


def test_second_up_rule():
    run = lambda d, fin, mg: {"date": d, "finish": fin, "margin": mg}
    ctx = {"race_date": "2026-12-12"}
    ok = {"recent_runs": [run("2026-11-15", 5, 0.4), run("2026-07-20", 2, 0.1)]}
    assert rc.second_up(ctx, ok)
    assert not rc.second_up(ctx, {"recent_runs": [run("2026-11-15", 5, 0.4), run("2026-09-20", 2, 0.1)]})   # 56日
    assert not rc.second_up(ctx, {"recent_runs": [run("2026-10-20", 5, 0.4), run("2026-06-20", 2, 0.1)]})   # 53日空き
    assert not rc.second_up(ctx, {"recent_runs": [run("2026-11-15", 3, 0.2), run("2026-07-20", 2, 0.1)]})   # 3着
    assert not rc.second_up(ctx, {"recent_runs": [run("2026-11-15", 6, 0.9), run("2026-07-20", 2, 0.1)]})   # 大差
    assert not rc.second_up(ctx, {"recent_runs": [run("2026-11-15", 5, 0.4)]})
    assert not rc.second_up({"race_date": None}, ok)


def test_arms_fire_with_same_count_control(monkeypatch):
    runners = {str(i): {"horse_no": i, "assigned_weight": (52 if i in (7, 9) else 57)} for i in range(1, 11)}
    market = ["1", "9", "2", "10", "3", "6", "7", "8", "4", "5"]
    _patch(monkeypatch, runners, {"distance_m": 2000, "weight_rule": "ハンデ"}, market)
    g = copy.deepcopy(_final())
    assert rc.CANDIDATES["LOAD_DIST_LIGHT_P3"](g)
    assert _p3(g) == [4, 5, 7, 9]
    c = copy.deepcopy(_final())
    assert rc.CANDIDATES["LOAD_DIST_LIGHT_MARKET_CONTROL"](c)
    assert _p3(c) == [1, 2, 4, 5]
    _patch(monkeypatch, runners, {"distance_m": 2000, "weight_rule": "定量"}, market)
    assert not rc.CANDIDATES["LOAD_DIST_LIGHT_P3"](copy.deepcopy(_final()))
    assert not rc.CANDIDATES["LOAD_DIST_LIGHT_MARKET_CONTROL"](copy.deepcopy(_final()))
    assert not rc.CANDIDATES["SECOND_UP_P3"](copy.deepcopy(_final()))
