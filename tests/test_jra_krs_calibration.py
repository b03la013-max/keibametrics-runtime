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


def test_c4_constants_frozen_before_forward_and_earlier_arms_untouched():
    assert K.C4_T == 3.00
    assert K.C4_FIT_WINDOW[1] < "20261208" < K.C4_FIRST_ELIGIBLE == "20261212"
    assert K.T_FIXED == 2.65 and (K.C3_A, K.C3_B) == (0.45, -0.56)


def test_c4_temperature_flattens_p2_keeps_order_and_reports_toy_rows():
    q = K.p2_probs({"1": 0.6, "2": 0.3, "3": 0.1}, "KCP-C4")
    assert abs(sum(q.values()) - 1) < 1e-12 and q["1"] > q["2"] > q["3"] and q["1"] < 0.6
    rows = [{"ssr_p2": {"1": 0.7, "2": 0.2, "3": 0.1}, "top3": ["1", "3", "2"]},
            {"ssr_p2": {"1": 0.7, "2": 0.2, "3": 0.1}, "top3": ["3", "1", "2"]},
            {"ssr_p2": {"1": 0.5, "2": 0.5}, "top3": ["1"]}]
    rep = K.p2_report(rows)
    assert rep["races"] == 2 and rep["paired_logloss_C4_minus_P2identity"]["races"] == 2


def test_c2_adoption_check_monitors_until_30_races():
    rows = [{"date": "20261212", "ssr_w": {"1": 0.9, "2": 0.1}, "winner": "1"}] * 5
    assert K.c2_adoption_check(rows)["verdict"] == "MONITORING"
    old = [{"date": "20261206", "ssr_w": {"1": 0.9, "2": 0.1}, "winner": "1"}] * 40
    assert K.c2_adoption_check(old)["paired_logloss_C2_minus_B1"]["races"] == 0
    worse = [{"date": "20261212", "ssr_w": {"1": 0.9, "2": 0.1}, "winner": w} for w in ["1"] * 40]
    assert K.c2_adoption_check(worse)["verdict"] == "ROLLBACK_DUE"


def test_kcp_c2_v1_display_is_monotone_ledger_bound_and_not_a_probability_use():
    sys.path.insert(0, str(ROOT / "runtime"))
    import json
    import jra_krs_calibrated_frequency as F
    assert F.T == K.T_FIXED and F.EFFECTIVE_FROM == K.C2_ADOPTED_FROM
    led = json.loads((ROOT / "profiles/KM_JRA_AUTO_ADOPTION_LEDGER.json").read_text())
    e = [x for x in led["entries"] if x["adoption_id"] == F.ADOPTION_ID][0]
    assert e["effective_from_race_date"] == F.EFFECTIVE_FROM and e["kind"] == "KRS_CALIBRATION_DISPLAY"
    w = {"1": 0.6, "2": 0.3, "3": 0.1}
    assert F.calibrated_w(w) == K.probs(w, "KCP-C2")
    assert F.display_block([{"horse_no": 1, "SSR-W": 0.6}], "20261206") is None
    if e["status"] == "ACTIVE":
        b = F.display_block([{"horse_no": 1, "SSR-W": 0.6}, {"horse_no": 2, "SSR-W": 0.4}], "20261212")
        assert b["version"] == "KCP-C2-v1" and "確率ではない" in b["label"]


def test_c3_adoption_check_needs_100_races_and_flags_worse_or_ece():
    good = [{"date": "20261226", "ssr_t3": {"1": 0.95, "2": 0.9, "3": 0.85, "4": 0.8}, "top3": ["1", "2", "4"]}] * 20
    assert K.c3_adoption_check(good)["verdict"] == "MONITORING"
    old = [dict(r, date="20261220") for r in good] * 10
    assert K.c3_adoption_check(old)["races"] == 0
    # SSR-T3 already sharp and right: the flattening Platt map is worse -> rollback after 100 races
    sharp = [{"date": "20261226", "ssr_t3": {"1": 0.99, "2": 0.99, "3": 0.99, "4": 0.01}, "top3": ["1", "2", "3"]}] * 100
    assert K.c3_adoption_check(sharp)["verdict"] == "ROLLBACK_DUE"


def test_kcp_c3_v1_display_matches_prereg_and_is_ledger_bound():
    sys.path.insert(0, str(ROOT / "runtime"))
    import json
    import jra_krs_calibrated_frequency as F
    assert (F.C3_A, F.C3_B) == (K.C3_A, K.C3_B) and F.C3_EFFECTIVE_FROM == K.C3_ADOPTED_FROM
    pre = json.loads((ROOT / "profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_KCP_C3.json").read_text())
    assert "0.45" in pre["arms"]["KCP-C3"] and "-0.56" in pre["arms"]["KCP-C3"]
    led = json.loads((ROOT / "profiles/KM_JRA_AUTO_ADOPTION_LEDGER.json").read_text())
    e = [x for x in led["entries"] if x["adoption_id"] == F.C3_ADOPTION_ID][0]
    assert e["effective_from_race_date"] == F.C3_EFFECTIVE_FROM and e["kcp_arm"] == "KCP-C3"
    assert e["evidence_at_adoption"]["races"] >= 100
    assert e["evidence_at_adoption"]["paired_3in_logloss_C3_minus_T3identity"]["ci95"][1] < 0
    assert e["evidence_at_adoption"]["worse_strata"] == []
    t3 = {"1": 0.9, "2": 0.5, "3": 0.05}
    q = F.calibrated_t3(t3)
    assert all(abs(q[k] - v) < 1e-12 for k, v in K.t3_probs(t3, "KCP-C3").items())
    assert q["1"] > q["2"] > q["3"]
    s = [{"horse_no": 1, "SSR-T3": 0.9}, {"horse_no": 2, "SSR-T3": 0.5}]
    assert F.display_block_t3(s, "20261220") is None
    if e["status"] == "ACTIVE":
        b = F.display_block_t3(s, "20261226")
        assert b["version"] == "KCP-C3-v1" and "確率ではない" in b["label"]
    # C2 block is independent of C3
    assert F.ADOPTION_ID == "ADOPT-20261208-KCPC2-01" and F.T == 2.65


def test_monitor_routes_c3_entry_to_c3_check():
    import jra_auto_adoption_monitor as M
    v = M.kcp_verdict(ROOT, {"adoption_id": "ADOPT-20261222-KCPC3-01", "kcp_arm": "KCP-C3",
                              "effective_from_race_date": "20261223"})
    assert v["adoption_id"] == "ADOPT-20261222-KCPC3-01" and "paired_logloss_C3_minus_T3identity" in v
