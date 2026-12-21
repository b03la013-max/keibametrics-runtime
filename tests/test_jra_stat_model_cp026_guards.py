"""Astra HQ3_JRA_CP026 / #758 comment: read-side guards of the STATMODEL shadow summary (record only)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime/analysis"))
sys.path.insert(0, str(ROOT / "runtime"))
import jra_multi_primary_shadow as MP  # noqa: E402
import jra_stat_model_shadow as S  # noqa: E402


def test_missing_winner_is_held_not_replaced_by_next_finisher():
    res = {"order": ["1", "2", "3"], "non_starters": []}
    assert S.prob_metrics({"2": 0.7, "3": 0.3}, res) is None
    m = S.prob_metrics({"1": 0.5, "2": 0.3, "3": 0.2}, res)
    assert m["winner_rank"] == 1 and abs(m["winner_logloss"] - 0.693147) < 1e-5
    assert S.prob_metrics({"1": 1.0}, {"order": [], "non_starters": []}) is None


def test_drawdown_follows_post_time_not_file_name():
    def row(rid, post, pl):
        st = {"status": "SETTLED", "investment": 100, "payout": 100 + pl, "refund": 0, "profit_loss": pl,
              "hit": pl > -100, "by_type": {}}
        return {"race_id": rid, "post": post, "prob": {}, "production": st,
                **{a: dict(st) for a in S.TICKET_ARMS}}
    # file-name order AAA1, AAA2, BBB1; post order AAA1, BBB1, AAA2
    rows = [row("KM-JRA-AAA-20261226-R01", "2026-12-26T01:00:00+00:00", -100),
            row("KM-JRA-AAA-20261226-R02", "2026-12-26T03:00:00+00:00", -100),
            row("KM-JRA-BBB-20261226-R01", "2026-12-26T02:00:00+00:00", 200)]
    assert MP._agg(rows, "production")["max_drawdown"] == -200
    out = S.summarize_rows(rows)["tickets_same_budget"]["production"]
    assert out["max_drawdown"] == -100
    assert out["investment"] == 300 and out["payout"] == 300


def test_empty_payout_list_is_held_not_settled_as_miss():
    t = [{"bet_type": "EXACTA", "selection": [1, 2], "stake": 100},
         {"bet_type": "TRIO", "selection": [1, 2, 3], "stake": 100}]
    pay = {"EXACTA": [], "TRIO": [{"selection": [1, 2, 3], "per_100_yen": 500}]}
    assert S._settle(t, pay, [])["status"] == "PAYOUT_EMPTY"
    assert MP.settle_tickets(t, pay, [])["status"] == "SETTLED"  # shared settler unchanged
    pay["EXACTA"] = [{"selection": [1, 2], "per_100_yen": 300}]
    r = S._settle(t, pay, [])
    assert r["status"] == "SETTLED" and r["payout"] == 800
