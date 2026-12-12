"""DRIVE21 recorded challenger (Drive 精読 J2 2026-12-08). NON-PRODUCTION shadow candidate only."""
import copy, json, sys
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc
from test_jra_drive16_kansai_young_growth import _final, _p3, _patch

ARMS = ["FRONT_HELD_COLLAPSE_P3", "FRONT_HELD_COLLAPSE_MARKET_CONTROL"]
T0 = datetime(2026, 12, 1, tzinfo=timezone.utc)
T9 = datetime(2026, 12, 20, tzinfo=timezone.utc)
KEY = ("2026-11-30", "東京", "芝", 2000, "3勝クラス", 18)


def _run(lc=5, fin=5, n=18):
    return {"date": KEY[0], "venue": KEY[1], "surface": KEY[2], "distance_m": KEY[3], "race_class_text": KEY[4],
            "field_size": n, "passing_positions": [3, lc], "finish": fin}


def _peers(tops=((1, 12), (2, 14), (3, 10)), fz=T0):
    return [(fz, KEY, f"h{f}", f, lc) for f, lc in tops]


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE21.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-12"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert "n298" in p["adaptation"]


def test_prior_race_collapsed_rule():
    f = rc.prior_race_collapsed
    assert f(KEY, T9, _peers())
    assert not f(KEY, T9, _peers(tops=((1, 12), (2, 4))))         # 上位に先行馬がいる
    assert not f(KEY, T9, _peers(tops=((1, 12),)))                # 上位が1頭しか見えない
    assert not f(KEY, datetime(2026, 11, 30, tzinfo=timezone.utc), _peers())  # 凍結が cutoff より後
    assert not f(KEY[:5] + (0,), T9, _peers())


def test_front_held_collapse_rule():
    f = rc.front_held_collapse
    assert f({"recent_runs": [_run()]}, T9, _peers())
    assert f({"recent_runs": [_run(lc=7, fin=6)]}, T9, _peers())     # 7/18=0.39 ≤ 0.4, 6着
    assert not f({"recent_runs": [_run(lc=8)]}, T9, _peers())        # 先行でない
    assert not f({"recent_runs": [_run(fin=7)]}, T9, _peers())       # 踏ん張れていない
    assert not f({"recent_runs": [_run()]}, T9, _peers(tops=((1, 2), (2, 14))))
    assert not f({"recent_runs": []}, T9, _peers())


def test_arm_fires_with_same_count_control(monkeypatch):
    runners = {str(i): {"recent_runs": [_run() if i in (7, 9) else _run(lc=15)]} for i in range(1, 11)}
    market = ["1", "9", "2", "10", "3", "6", "7", "8", "4", "5"]
    _patch(monkeypatch, runners, {"distance_m": 2000}, market)
    monkeypatch.setattr(rc, "peer_runs_index", lambda root=rc.ROOT: _peers())
    def fin():
        g = copy.deepcopy(_final()); g["prediction_cutoff"] = "2026-12-12T10:00:00+09:00"; return g
    g = fin()
    assert rc.CANDIDATES["FRONT_HELD_COLLAPSE_P3"](g)
    assert _p3(g) == [4, 5, 7, 9]
    c = fin()
    assert rc.CANDIDATES["FRONT_HELD_COLLAPSE_MARKET_CONTROL"](c)
    assert _p3(c) == [1, 2, 4, 5]
    monkeypatch.setattr(rc, "peer_runs_index", lambda root=rc.ROOT: _peers(tops=((1, 2), (2, 14))))
    assert not rc.CANDIDATES["FRONT_HELD_COLLAPSE_P3"](fin())
    assert not rc.CANDIDATES["FRONT_HELD_COLLAPSE_MARKET_CONTROL"](fin())
