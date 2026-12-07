"""DRIVE18 recorded challenger (Drive 精読 J2 2026-12-07). NON-PRODUCTION shadow candidate only."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc
from test_jra_drive16_kansai_young_growth import _final, _p3, _patch

ARMS = ["TIER_DROP_P3", "TIER_DROP_MARKET_CONTROL"]


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE18.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-12"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert "n306" in p["adaptation"]


def _run(venue, cls, fin, mg):
    return {"venue": venue, "race_class_text": cls, "finish": fin, "margin": mg}


def test_tier_drop_rule():
    ctx = {"venue_id": "FKS", "race_class": "1勝クラス"}
    assert rc.tier_drop(ctx, {"recent_runs": [_run("阪神", "1勝クラス", 3, 0.3)]})
    assert rc.tier_drop({"venue_name": "小倉", "race_class": "2勝クラス"}, {"recent_runs": [_run("京都", "3勝クラス", 5, 0.5)]})
    assert not rc.tier_drop(ctx, {"recent_runs": [_run("新潟", "1勝クラス", 3, 0.3)]})          # 同じ格
    assert not rc.tier_drop({"venue_id": "KYO", "race_class": "1勝クラス"}, {"recent_runs": [_run("東京", "1勝クラス", 2, 0.1)]})  # 格上へ
    assert not rc.tier_drop(ctx, {"recent_runs": [_run("阪神", "未勝利", 2, 0.1)]})            # 前走が下のクラス
    assert not rc.tier_drop(ctx, {"recent_runs": [_run("阪神", "1勝クラス", 1, 0.0)]})         # 勝ち
    assert not rc.tier_drop(ctx, {"recent_runs": [_run("阪神", "1勝クラス", 4, 0.8)]})         # 大差
    assert not rc.tier_drop({"venue_id": "SAP", "race_class": "1勝クラス"}, {"recent_runs": [_run("阪神", "1勝クラス", 2, 0.1)]})  # 格なし
    assert not rc.tier_drop({"venue_id": "FKS", "race_class": "2歳新馬"}, {"recent_runs": [_run("阪神", "1勝クラス", 2, 0.1)]})
    assert not rc.tier_drop(ctx, {"recent_runs": []})


def test_arm_fires_with_same_count_control(monkeypatch):
    runners = {str(i): {"horse_no": i, "recent_runs": [_run("阪神" if i in (7, 9) else "福島", "1勝クラス", 3, 0.2)]}
               for i in range(1, 11)}
    market = ["1", "9", "2", "10", "3", "6", "7", "8", "4", "5"]
    _patch(monkeypatch, runners, {"venue_id": "FKS", "race_class": "1勝クラス"}, market)
    g = copy.deepcopy(_final())
    assert rc.CANDIDATES["TIER_DROP_P3"](g)
    assert _p3(g) == [4, 5, 7, 9]
    c = copy.deepcopy(_final())
    assert rc.CANDIDATES["TIER_DROP_MARKET_CONTROL"](c)
    assert _p3(c) == [1, 2, 4, 5]
    _patch(monkeypatch, runners, {"venue_id": "KYO", "race_class": "1勝クラス"}, market)
    assert not rc.CANDIDATES["TIER_DROP_P3"](copy.deepcopy(_final()))
    assert not rc.CANDIDATES["TIER_DROP_MARKET_CONTROL"](copy.deepcopy(_final()))
