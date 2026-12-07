"""DRIVE22 recorded challenger (Drive 精読 J2 2026-12-08). NON-PRODUCTION shadow candidate only."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc
from test_jra_drive16_kansai_young_growth import _final, _p3, _patch

ARMS = ["FIRST_DIRT_UPPER_TURF_P3", "FIRST_DIRT_UPPER_TURF_MARKET_CONTROL"]
CTX = {"surface": "ダ", "distance_m": 1800, "race_class": "3歳以上2勝クラス"}


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE22.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-12"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert "n145" in p["adaptation"]


def _r(surf=("芝", "芝"), cls="3勝クラス"):
    return {"recent_runs": [{"surface": s, "race_class_text": cls} for s in surf]}


def test_first_dirt_upper_turf_rule():
    f = rc.first_dirt_upper_turf
    assert f(CTX, _r())
    assert f(CTX, _r(cls="2勝クラス"))                         # 同じクラス
    assert not f(CTX, _r(cls="1勝クラス"))                     # 下のクラスから
    assert not f(CTX, _r(surf=("芝", "ダ")))                   # ダート経験あり
    assert not f({**CTX, "surface": "芝"}, _r())               # 今回芝
    assert not f({**CTX, "race_class": "1勝クラス"}, _r())     # 今回が下級条件
    assert f({**CTX, "race_class": "オープン"}, _r(cls="G3"))
    assert not f(CTX, _r(cls="新馬"))                          # クラス不明
    assert not f(CTX, {"recent_runs": []})


def test_arm_fires_with_same_count_control(monkeypatch):
    runners = {str(i): (_r() if i in (7, 9) else _r(surf=("ダ",))) for i in range(1, 11)}
    market = ["1", "9", "2", "10", "3", "6", "7", "8", "4", "5"]
    _patch(monkeypatch, runners, CTX, market)
    g = copy.deepcopy(_final())
    assert rc.CANDIDATES["FIRST_DIRT_UPPER_TURF_P3"](g)
    assert _p3(g) == [4, 5, 7, 9]
    c = copy.deepcopy(_final())
    assert rc.CANDIDATES["FIRST_DIRT_UPPER_TURF_MARKET_CONTROL"](c)
    assert _p3(c) == [1, 2, 4, 5]
    _patch(monkeypatch, runners, {**CTX, "race_class": "1勝クラス"}, market)
    assert not rc.CANDIDATES["FIRST_DIRT_UPPER_TURF_P3"](copy.deepcopy(_final()))
    assert not rc.CANDIDATES["FIRST_DIRT_UPPER_TURF_MARKET_CONTROL"](copy.deepcopy(_final()))
