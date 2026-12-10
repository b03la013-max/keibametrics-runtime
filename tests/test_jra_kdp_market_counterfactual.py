import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime/analysis"))
import jra_kdp_market_counterfactual as M


def _final_with_popularity(pops):
    runners = {}
    for rid, k in pops.items():
        runners[rid] = {"base_index_trace": {"VMI": {"components": [
            {"feature": "market_rank", "source_fact": f"Official current win odds=3.0; popularity rank={k}/{len(pops)}."}]}}}
    return {"final_prediction_package": {"index_provenance_replay": {"runners": runners}}}


def test_popularity_order_parsed_from_frozen_vmi_trace():
    f = _final_with_popularity({"1": 3, "2": 1, "3": 2})
    assert M.popularity_from_final(f) == ["2", "3", "1"]


def test_popularity_missing_for_a_runner_gives_none():
    f = _final_with_popularity({"1": 1, "2": 2})
    f["final_prediction_package"]["index_provenance_replay"]["runners"]["3"] = {"base_index_trace": {}}
    assert M.popularity_from_final(f) is None


def test_rank_metrics():
    m = M._rank_metrics(["5", "1", "2", "3", "4"], ["1", "4", "9"])
    assert m["winner_rank"] == 2 and m["winner_top1"] == 0 and m["winner_top3"] == 1
    assert m["top3_mean_rank"] == (2 + 5 + 6) / 3  # unseen runner = field + 1
    assert m["top3_in_top5"] == 2


def test_freeze_must_precede_result_timezone_aware():
    off = ({"captured_at": "2026-12-05T01:30:00+00:00"}, ["1", "2", "3"])
    assert M._before("2026-12-05T10:00:00+09:00", off)       # 01:00Z < 01:30Z
    assert not M._before("2026-12-05T10:45:00+09:00", off)   # 01:45Z
    assert not M._before("2026-12-05T10:00:00+09:00", None)


def test_prereg_verdict_rules():
    assert M.prereg_verdict({"races": 30, "ci95": [0.01, 0.3]}) == "REJECT_RULE_MET"
    assert M.prereg_verdict({"races": 29, "ci95": [0.01, 0.3]}) == "EVALUATING"
    assert M.prereg_verdict({"races": 100, "ci95": [-0.3, -0.01]}).startswith("PROMOTION_RULE_MET")
    assert M.prereg_verdict({"races": 99, "ci95": [-0.3, -0.01]}) == "EVALUATING"


def test_conditional_capture_counts_against_baseline_roles():
    base = {"W": {"1"}, "P2": {"2"}, "P3": {"3"}}
    arm = {"W": {"1"}, "P2": {"2", "4"}, "P3": {"3"}}
    rows = [{"race_id": "KM-JRA-TKY-20261205-R01", "top3": ["1", "4", "3"],
             "baseline": {"roles": base, "inv": 1000, "pay": 0},
             "X": {"roles": arm, "inv": 1100, "pay": 5000}}]
    b = M._cond(rows, "baseline")
    x = M._cond(rows, "X")
    assert b["second_in_P2_given_W"] == "0/1" and x["second_in_P2_given_W"] == "1/1"
    assert x["third_in_P3_given_W_P2"] == "1/1" and x["added_P2"] == 1
    assert x["net_vs_production_yen_per_race"] == (5000 - 1100) - (0 - 1000)


def test_spearman_identity_and_reverse():
    assert abs(M._spearman([1, 2, 3, 4], [10, 20, 30, 40]) - 1) < 1e-9
    assert abs(M._spearman([1, 2, 3, 4], [4, 3, 2, 1]) + 1) < 1e-9
    assert M._spearman([1, 1, 1], [1, 2, 3]) is None


def test_structural_vmi_weights_follow_production_formula():
    w = M.structural_vmi_weights()
    assert w["v1.2"]["ZAI_WIN"] == 0.0997 and w["v1.1"]["ZAI_WIN"] == 0.05
    assert w["v1.2"]["T3I"] == round(0.35 * 0.05 + 0.05, 4)  # VMI enters T3I twice
    assert w["v1.2"]["TPI"] == 0.0


def test_drift_rule_is_fixed():
    assert M.DRIFT_RULE == {"min_week_races": 15, "decline_weeks": 3, "auc_drop": 0.03, "min_earlier_weeks": 3,
                            "missing_weeks": 2, "missing_rise": 0.10}
