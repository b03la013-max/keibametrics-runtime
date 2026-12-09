import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))
sys.path.insert(0, str(ROOT / "runtime/analysis"))

import jra_nep_forward_oos as N  # noqa: E402

RID = "KM-JRA-NKY-20261212-R05"
JST = dt.timezone(dt.timedelta(hours=9))


def _final(n=8):
    hs = [str(i) for i in range(1, n + 1)]
    return {
        "race_id": RID, "sha256": "x", "scheduled_post_at": "2026-12-12T12:00:00+09:00",
        "prediction_cutoff": "2026-12-12T11:30:00+09:00",
        "static_prediction": {"ranking": hs},  # 1 が最上位、8 が最下位
        "final_prediction_package": {"index_provenance_replay": {"runners": {h: {} for h in hs}}},
        "final_ticket": {"tickets": [
            {"bet_type": "EXACTA", "selection": [1, 2], "stake": 100, "mec_tier": "CORE"},
            {"bet_type": "EXACTA", "selection": [1, 8], "stake": 100, "mec_tier": "CORE"},
            {"bet_type": "TRIO", "selection": [1, 2, 7], "stake": 100, "mec_tier": "EXTENDED"},
            {"bet_type": "TRIO", "selection": [1, 2, 3], "stake": 100, "mec_tier": "EXTENDED"}]},
    }


def _request(root, market_rank):
    p = root / "runtime/requests" / f"{RID}-LIVE-R1-FORMAL.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"source_snapshot": {"jra_official_market_observation": {
        "status": "PASS", "captured_at": "2026-12-12T11:20:00+09:00",
        "runners": [{"runner_id": h, "popularity_rank": i + 1} for i, h in enumerate(market_rank)]}}}))


def test_excluded_is_bottom_quarter_and_needs_full_order():
    runners = [str(i) for i in range(1, 9)]
    assert N.excluded([str(i) for i in range(1, 9)], runners) == ["7", "8"]
    assert N.excluded(["1", "2", "3"], runners) is None          # 順位に無い馬がいれば除外しない
    assert N.excluded(["1", "2", "3"], ["1", "2", "3"]) is None  # k = 0


def test_drop_and_realloc_keep_budget_core_first():
    f = _final()
    kept = N.drop_tickets(f["final_ticket"]["tickets"], ["7", "8"])
    assert [t["selection"] for t in kept] == [[1, 2], [1, 2, 3]]
    tk = N.realloc(kept, 400)
    assert sum(t["stake"] for t in tk) == 400
    assert [t["stake"] for t in tk] == [200, 200]  # 空いた2単位は CORE の券から順に1単位ずつ
    tk3 = N.realloc(kept, 500)
    assert [t["stake"] for t in tk3] == [300, 200]  # 端数は CORE の券が先
    assert N.realloc([], 400) == []


def test_freeze_before_post_only_and_immutable(tmp_path, monkeypatch):
    f = _final()
    (tmp_path / "runtime/final_artifacts").mkdir(parents=True)
    (tmp_path / "runtime/final_artifacts" / f"{RID}.json").write_text(json.dumps(f))
    _request(tmp_path, ["2", "1", "3", "4", "5", "6", "8", "7"])
    monkeypatch.setattr(N, "statb_order", lambda final, root, now: (None, "TEST_NO_MODEL"))
    late = dt.datetime(2026, 12, 12, 12, 0, tzinfo=JST)
    assert N.freeze("2026-12-12", tmp_path, now=late) == []
    early = dt.datetime(2026, 12, 12, 11, 40, tzinfo=JST)
    assert N.freeze("2026-12-12", tmp_path, now=early) == [RID]
    pre = json.loads((tmp_path / N.OUT / RID / "pre_result.json").read_text())
    assert pre["production_effect"] == "NONE" and pre["k"] == 2
    assert pre["arms"]["NEP_STATIC_Q25"]["excluded"] == ["7", "8"]
    assert pre["arms"]["NEP_MARKET_Q25"]["excluded"] == ["7", "8"]
    assert pre["arms"]["NEP_STATB_Q25"] is None and pre["statb_status"] == "TEST_NO_MODEL"
    assert pre["arms"]["NEP_MARKET_Q25_REALLOC"]["investment"] == 400
    assert pre["arms"]["NEP_MARKET_Q25"]["investment"] == 200
    assert N.freeze("2026-12-12", tmp_path, now=early) == []  # 上書きしない


def test_market_after_cutoff_is_not_used(tmp_path):
    f = _final()
    p = tmp_path / "runtime/requests" / f"{RID}-LIVE-R1-FORMAL.json"
    p.parent.mkdir(parents=True)
    p.write_text(json.dumps({"source_snapshot": {"jra_official_market_observation": {
        "status": "PASS", "captured_at": "2026-12-12T11:45:00+09:00",
        "runners": [{"runner_id": "1", "popularity_rank": 1}]}}}))
    assert N.market_order(f, tmp_path) is None


def test_aggregate_misexclusion_and_combo_kept():
    rec = {"race_id": RID, "top3": ["1", "2", "8"], "k": 2, "n": 8,
           "production": {"investment": 400, "payout": 1000, "tickets": 4},
           "math_reduction": N._math_reduction(8, 2),
           "arms": {a: None for a in N.ARMS}}
    rec["arms"]["NEP_MARKET_Q25"] = {"investment": 200, "payout": 0, "tickets": 2, "misexcluded": [0, 0, 1],
                                     "top3_all_kept": False, "winning_combo_kept": False}
    agg = N.aggregate([rec])
    m = agg["NEP_MARKET_Q25"]
    assert m["misexclusion_rate"]["3着"] == 1.0 and m["winning_combo_kept_rate"] == 0.0
    assert m["ticket_reduction_actual"] == 0.5
    assert agg["PRODUCTION"]["pfs"] == 250.0 and m["pfs"] == 0.0
    assert agg["NEP_STATIC_Q25"]["pfs"] == 250.0  # 発火しないレースは本番の券のまま
    assert round(N._math_reduction(8, 2)["EXACTA"], 4) == round(1 - 30 / 56, 4)
