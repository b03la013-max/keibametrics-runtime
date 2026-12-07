"""DRIVE19 recorded challenger (Drive 精読 J2 2026-12-07). NON-PRODUCTION shadow candidate only."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc
from test_jra_drive16_kansai_young_growth import _final, _p3, _patch

ARMS = ["SUMMER_LIGHT_FILLY_P3", "SUMMER_LIGHT_FILLY_MARKET_CONTROL"]
SUMMER = {"race_date": "2027-08-01", "surface": "芝"}


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE19.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-12"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert "n109" in p["adaptation"]


def _r(sex="牝", now=440, runs=()):
    return {"sex": sex, "current_body_weight": now, "recent_runs": [{"finish": f, "body_weight": w} for f, w in runs]}


def test_summer_light_filly_rule():
    f = rc.summer_light_filly
    assert f(SUMMER, _r())                                              # no good run: weight condition not checked
    assert f(SUMMER, _r(now=450, runs=[(5, 470), (2, 460)]))           # -10 edge vs last top-3 run
    assert not f(SUMMER, _r(now=449, runs=[(2, 460)]))                 # -11
    assert not f(SUMMER, _r(now=452))                                  # over 450
    assert not f(SUMMER, _r(sex="牡"))
    assert not f(SUMMER, _r(now=None))
    assert not f({"race_date": "2027-06-30", "surface": "芝"}, _r())  # not summer
    assert not f({"race_date": "2027-07-10", "surface": "ダート"}, _r())
    assert f({"race_date": "2027-09-30", "surface": "芝"}, _r())


def test_arm_fires_with_same_count_control(monkeypatch):
    runners = {str(i): _r(sex="牝" if i in (7, 9) else "牡") for i in range(1, 11)}
    market = ["1", "9", "2", "10", "3", "6", "7", "8", "4", "5"]
    _patch(monkeypatch, runners, SUMMER, market)
    g = copy.deepcopy(_final())
    assert rc.CANDIDATES["SUMMER_LIGHT_FILLY_P3"](g)
    assert _p3(g) == [4, 5, 7, 9]
    c = copy.deepcopy(_final())
    assert rc.CANDIDATES["SUMMER_LIGHT_FILLY_MARKET_CONTROL"](c)
    assert _p3(c) == [1, 2, 4, 5]
    _patch(monkeypatch, runners, {"race_date": "2026-12-12", "surface": "芝"}, market)
    assert not rc.CANDIDATES["SUMMER_LIGHT_FILLY_P3"](copy.deepcopy(_final()))
    assert not rc.CANDIDATES["SUMMER_LIGHT_FILLY_MARKET_CONTROL"](copy.deepcopy(_final()))
