"""DRIVE20 recorded challenger (Drive 精読 J2 2026-12-07). NON-PRODUCTION shadow candidate only."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc
from test_jra_drive16_kansai_young_growth import _final, _p3, _patch

ARMS = ["DEBUT_SPRINT_EXTEND_P3", "DEBUT_SPRINT_EXTEND_MARKET_CONTROL"]
CTX = {"distance_m": 1600, "race_class": "未勝利"}


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE20.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-12"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert "n166" in p["adaptation"]


def _r(dist=1400, fin=10, starts=1, nruns=1):
    return {"career_record": {"starts": starts}, "recent_runs": [{"distance_m": dist, "finish": fin}] * nruns}


def test_debut_sprint_extend_rule():
    f = rc.debut_sprint_extend
    assert f(CTX, _r())
    assert f(CTX, _r(fin=6))                          # 6着は大敗に数える
    assert not f(CTX, _r(fin=5))
    assert not f(CTX, _r(dist=1500))                  # 初戦が短距離でない
    assert not f({"distance_m": 1500}, _r())          # 延長 +100m だけ
    assert f({"distance_m": 1400}, _r(dist=1200))     # +200m ちょうど
    assert not f(CTX, _r(starts=2, nruns=2))          # 3戦目以降
    assert not f(CTX, _r(starts=None))
    assert not f(CTX, _r(fin=None))
    assert not f({}, _r())


def test_arm_fires_with_same_count_control(monkeypatch):
    runners = {str(i): (_r() if i in (7, 9) else _r(starts=3, nruns=3)) for i in range(1, 11)}
    market = ["1", "9", "2", "10", "3", "6", "7", "8", "4", "5"]
    _patch(monkeypatch, runners, CTX, market)
    g = copy.deepcopy(_final())
    assert rc.CANDIDATES["DEBUT_SPRINT_EXTEND_P3"](g)
    assert _p3(g) == [4, 5, 7, 9]
    c = copy.deepcopy(_final())
    assert rc.CANDIDATES["DEBUT_SPRINT_EXTEND_MARKET_CONTROL"](c)
    assert _p3(c) == [1, 2, 4, 5]
    _patch(monkeypatch, runners, {"distance_m": 1400, "race_class": "未勝利"}, market)
    assert not rc.CANDIDATES["DEBUT_SPRINT_EXTEND_P3"](copy.deepcopy(_final()))
    assert not rc.CANDIDATES["DEBUT_SPRINT_EXTEND_MARKET_CONTROL"](copy.deepcopy(_final()))
