"""DRIVE25 recorded challenger (Drive 精読 J2 2026-12-08). NON-PRODUCTION shadow candidate only."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc
from test_jra_drive16_kansai_young_growth import _final, _p3, _patch

ARMS = ["FIRST_COURSE_P3", "FIRST_COURSE_MARKET_CONTROL"]
CTX = {"distance_m": 1600, "race_date": "2026-12-12", "venue_name": "中山", "surface": "芝"}


def _r(*vs):
    return {"recent_runs": [{"venue": v, "surface": s} for v, s in vs]}


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE25.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-12"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert "n135" in p["adaptation"]


def test_first_course_rule():
    f = rc.first_course
    assert f(CTX, _r(("東京", "芝"), ("中山", "ダ")))                  # 中山芝は初
    assert not f(CTX, _r(("東京", "芝"), ("中山", "芝")))              # 中山芝の経験あり
    assert not f(CTX, _r(("東京", "芝")))                              # 近走1走
    assert not f(CTX, _r(("東京", "芝"), (None, "芝")))                # 場の欠損
    assert not f(CTX, _r(("東京", "芝"), ("阪神", None)))              # 芝ダの欠損
    assert not f({"venue_name": "中山"}, _r(("東京", "芝"), ("阪神", "芝")))  # 今回の芝ダが無い
    assert not f(CTX, {"recent_runs": []})


def test_arm_fires_with_same_count_control(monkeypatch):
    seen = _r(("中山", "芝"), ("東京", "芝"))
    new = _r(("東京", "芝"), ("中山", "ダ"))
    runners = {str(i): (new if i in (7, 9) else seen) for i in range(1, 11)}
    market = ["1", "9", "2", "10", "3", "6", "7", "8", "4", "5"]
    _patch(monkeypatch, runners, CTX, market)
    g = copy.deepcopy(_final())
    assert rc.CANDIDATES["FIRST_COURSE_P3"](g)
    assert _p3(g) == [4, 5, 7, 9]
    c = copy.deepcopy(_final())
    assert rc.CANDIDATES["FIRST_COURSE_MARKET_CONTROL"](c)
    assert _p3(c) == [1, 2, 4, 5]
    _patch(monkeypatch, {str(i): seen for i in range(1, 11)}, CTX, market)
    assert not rc.CANDIDATES["FIRST_COURSE_P3"](copy.deepcopy(_final()))
    assert not rc.CANDIDATES["FIRST_COURSE_MARKET_CONTROL"](copy.deepcopy(_final()))
