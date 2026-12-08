"""DRIVE23 recorded challenger (Drive 精読 J2 2026-12-08). NON-PRODUCTION shadow candidate only."""
import copy, json, sys
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc
from test_jra_drive16_kansai_young_growth import _final, _p3, _patch

ARMS = ["BLINKER_FIRST_P3", "BLINKER_FIRST_MARKET_CONTROL"]
T0 = datetime(2026, 11, 28, tzinfo=timezone.utc)
T9 = datetime(2026, 12, 12, tzinfo=timezone.utc)
LAST = {"date": "2026-11-29", "venue": "東京"}


def _hist(*rows):
    return {"h": [(fz, d, v, b) for fz, d, v, b in rows]}


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE23.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-12"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert "n115" in p["adaptation"]


def test_blinker_first_rule():
    f = rc.blinker_first
    r = {"horse_profile_token": "h", "recent_runs": [LAST]}
    prev_off = (T0, "2026-11-29", "東京", False)
    assert f(r, True, T9, _hist(prev_off))
    assert not f(r, False, T9, _hist(prev_off))                                   # 今回申告なし
    assert not f(r, None, T9, _hist(prev_off))                                    # 申告不明
    assert not f(r, True, T9, _hist((T0, "2026-11-29", "東京", True)))             # 前走も着用
    assert not f(r, True, T9, _hist(prev_off, (T0, "2026-10-01", "中山", True)))   # 以前に着用歴
    assert not f(r, True, T9, _hist((T0, "2026-11-22", "東京", False)))            # 前走の出馬表が保存されていない
    assert not f(r, True, datetime(2026, 11, 27, tzinfo=timezone.utc), _hist(prev_off))  # 凍結が cutoff より後
    assert not f({"horse_profile_token": "h", "recent_runs": []}, True, T9, _hist(prev_off))
    later_on = (datetime(2026, 12, 20, tzinfo=timezone.utc), "2026-12-19", "中山", True)
    assert f(r, True, T9, _hist(prev_off, later_on))                               # cutoff 後の行は見ない
    today = (T0, "2026-12-12", "中山", True)                                       # 今回の出馬表そのもの
    assert not f(r, True, T9, _hist(prev_off, today))
    assert f(r, True, T9, _hist(prev_off, today), race_date="2026-12-12")


def test_arm_fires_with_same_count_control(monkeypatch):
    runners = {str(i): {"horse_profile_token": f"h{i}", "recent_runs": [LAST]} for i in range(1, 11)}
    market = ["1", "9", "2", "10", "3", "6", "7", "8", "4", "5"]
    _patch(monkeypatch, runners, {"distance_m": 1600, "race_date": "2026-12-12"}, market)
    hist = {f"h{i}": [(T0, LAST["date"], LAST["venue"], False)] for i in range(1, 11)}
    monkeypatch.setattr(rc, "blinker_history_index", lambda root=rc.ROOT: hist)
    eq = {str(i): i in (7, 9) for i in range(1, 11)}
    monkeypatch.setattr(rc, "equipment_declarations", lambda f, root=rc.ROOT: eq)

    def fin():
        g = copy.deepcopy(_final()); g["prediction_cutoff"] = "2026-12-12T10:00:00+09:00"; return g
    g = fin()
    assert rc.CANDIDATES["BLINKER_FIRST_P3"](g)
    assert _p3(g) == [4, 5, 7, 9]
    c = fin()
    assert rc.CANDIDATES["BLINKER_FIRST_MARKET_CONTROL"](c)
    assert _p3(c) == [1, 2, 4, 5]
    monkeypatch.setattr(rc, "equipment_declarations", lambda f, root=rc.ROOT: None)
    assert not rc.CANDIDATES["BLINKER_FIRST_P3"](fin())
    assert not rc.CANDIDATES["BLINKER_FIRST_MARKET_CONTROL"](fin())
