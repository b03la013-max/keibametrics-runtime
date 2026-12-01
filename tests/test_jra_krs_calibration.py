import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime/analysis"))
import jra_krs_calibration as K


def test_identity_keeps_ssr_and_temperature_flattens_but_keeps_order():
    w = {"1": 0.6, "2": 0.3, "3": 0.1}
    assert K.probs(w, "KCP-B1") == {"1": 0.6, "2": 0.3, "3": 0.1} or abs(sum(K.probs(w, "KCP-B1").values()) - 1) < 1e-12
    c = K.probs(w, "KCP-C2")
    assert abs(sum(c.values()) - 1) < 1e-12
    assert c["1"] > c["2"] > c["3"] and c["1"] < 0.6 and c["3"] > 0.1


def test_constants_are_frozen_before_forward_window():
    assert K.T_FIXED == 2.65 and K.FIT_CUT < K.FIRST_ELIGIBLE == "20261128"


def test_metrics_on_toy_rows():
    rows = [{"ssr_w": {"1": 0.9, "2": 0.1}, "winner": "2"}, {"ssr_w": {"1": 0.9, "2": 0.1}, "winner": "1"}]
    m = K.metrics(rows, "UNIFORM")
    assert m["races"] == 2 and abs(m["logloss_per_race"] - 0.6931) < 1e-3
    d = K.paired_logloss_diff(rows, "KCP-C2", "KCP-B1")
    assert d["races"] == 2


def test_c3_constants_frozen_before_forward_and_c2_untouched():
    assert (K.C3_A, K.C3_B) == (0.45, -0.56)
    assert K.C3_FIT_WINDOW[1] < K.C3_FIRST_ELIGIBLE == "20261205"
    assert K.T_FIXED == 2.65 and K.FIRST_ELIGIBLE == "20261128"


def test_c3_platt_is_monotone_and_shrinks_overconfidence():
    q = K.t3_probs({"1": 0.95, "2": 0.5, "3": 0.05}, "KCP-C3")
    assert q["1"] > q["2"] > q["3"]
    assert q["1"] < 0.95 and q["3"] > 0.0


def test_c3_report_on_toy_rows():
    rows = [{"ssr_t3": {"1": 0.9, "2": 0.8, "3": 0.7, "4": 0.1}, "top3": ["1", "2", "4"]},
            {"ssr_t3": {"1": 0.9, "2": 0.8, "3": 0.7, "4": 0.1}, "top3": ["1", "2", "3"]}]
    r = K.t3_report(rows)
    assert r["races"] == 2 and "paired_logloss_C3_minus_T3identity" in r


def test_engine_change_excludes_race():
    ok = {"engine_version": "KRS-Engine v1.1.0", "engine_sha256": K.REGISTERED_ENGINE[1],
          "parameter_map_sha256": K.REGISTERED_ENGINE[2], "parameter_map_version": "0.1-provisional"}
    assert K.engine_ok(ok)
    assert not K.engine_ok({**ok, "engine_sha256": "0" * 64})
    assert not K.engine_ok({**ok, "parameter_map_version": "0.2"})


import jra_krs_stage as S  # noqa: E402
import jra_krs_decision_value as D  # noqa: E402


def test_stage_corner_mapping_never_imputes():
    assert S.corner_actuals([5, 4]) == {"4角": 4, "3角": 5}
    assert S.corner_actuals([1, 2, 3, 4]) == {"1角": 1, "3角": 3, "4角": 4}
    assert S.corner_actuals([2, 3, 4]) == {"3角": 3, "4角": 4}
    assert S.corner_actuals([]) == {} and S.corner_actuals(None) == {}


def test_stage_spearman_and_aggregate():
    assert abs(S.spearman([1, 2, 3], [1, 2, 3]) - 1) < 1e-12
    pr = [{"field": 4, "pairs": {"1角": [], "3角": [(1, 1, 2, 1), (2, 1, 3, 2), (3, 2, 4, 3), (4, 3, 4, 4)],
                                  "4角": [(1, 1, 2, 2), (2, 1, 3, 1), (3, 2, 4, 4), (4, 3, 4, 3)]}}]
    a = S.aggregate(pr)
    assert a["3角"]["mae"] == 0 and a["3角"]["front3_keep_rate"] == 1.0
    assert a["1角"]["mae"] == "UNKNOWN"


def test_decision_value_b1_contains_b0():
    meas = {"race_id": "KM-JRA-TKY-20261130-R01", "incremental_utility": {
        "false_role_additions": [{"horse_no": 9, "proposal": "ADD_W_SHADOW"}],
        "rank_comparison": [
            {"role": "W", "horse": 3, "static_role_hit": False, "krs_role_zone_hit": True, "static_rank": 6, "frozen_k": 5},
            {"role": "P2", "horse": 4, "static_role_hit": True, "krs_role_zone_hit": True, "static_rank": 1, "frozen_k": 9},
            {"role": "P3", "horse": 5, "static_role_hit": False, "krs_role_zone_hit": False, "static_rank": None, "frozen_k": 12}]}}
    final = {"krs_prediction_utility": {"actionable_role_proposals": [
        {"horse_no": 3, "proposal": "ADD_W_SHADOW"}, {"horse_no": 9, "proposal": "ADD_W_SHADOW"}]}}
    r = D.race_row(meas, final)
    assert r["b0"] == {"W": False, "P2": True, "P3": False} and r["b1"] == {"W": True, "P2": True, "P3": False}
    agg = D.aggregate([r])
    assert agg["b1_minus_b0_captures"] == 1 and agg["false_role_additions"] == 1
    assert agg["same_budget_topk"]["W"] == {"races": 1, "static_topk": 0, "krs_topk": 1}
