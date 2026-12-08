"""DRIVE24 recorded challenger (Drive 精読 J2 2026-12-08). NON-PRODUCTION shadow candidate only."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc
from test_jra_drive16_kansai_young_growth import _final, _p3, _patch

ARMS = ["FIRST_LONG_LAYOFF_P3", "FIRST_LONG_LAYOFF_MARKET_CONTROL"]
CTX = {"distance_m": 1600, "race_date": "2026-12-12"}


def _r(*dates):
    return {"recent_runs": [{"date": d} for d in dates]}


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE24.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-12"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert "n135" in p["adaptation"]


def test_first_long_layoff_rule():
    f = rc.first_long_layoff
    assert f(CTX, _r("2026-05-02", "2026-03-22", "2026-01-11"))          # 224日ぶり、過去の間隔は短い
    assert f(CTX, _r("2026-06-15", "2026-05-01"))                        # ちょうど 180日
    assert not f(CTX, _r("2026-06-16", "2026-05-01"))                    # 179日
    assert not f(CTX, _r("2026-05-02", "2025-08-01"))                    # 以前にも長期休養
    assert not f(CTX, _r("2026-05-02"))                                  # 近走1走は過去の間隔が見えない
    assert not f(CTX, _r("2026-05-02", None))                            # 日付欠損
    assert not f({"race_date": None}, _r("2026-05-02", "2026-03-22"))    # 今回の日付が無い
    assert not f(CTX, {"recent_runs": []})


def test_arm_fires_with_same_count_control(monkeypatch):
    short = _r("2026-11-29", "2026-11-01")
    lay = _r("2026-05-02", "2026-03-22")
    runners = {str(i): (lay if i in (7, 9) else short) for i in range(1, 11)}
    market = ["1", "9", "2", "10", "3", "6", "7", "8", "4", "5"]
    _patch(monkeypatch, runners, CTX, market)
    g = copy.deepcopy(_final())
    assert rc.CANDIDATES["FIRST_LONG_LAYOFF_P3"](g)
    assert _p3(g) == [4, 5, 7, 9]
    c = copy.deepcopy(_final())
    assert rc.CANDIDATES["FIRST_LONG_LAYOFF_MARKET_CONTROL"](c)
    assert _p3(c) == [1, 2, 4, 5]
    _patch(monkeypatch, {str(i): short for i in range(1, 11)}, CTX, market)
    assert not rc.CANDIDATES["FIRST_LONG_LAYOFF_P3"](copy.deepcopy(_final()))
    assert not rc.CANDIDATES["FIRST_LONG_LAYOFF_MARKET_CONTROL"](copy.deepcopy(_final()))
