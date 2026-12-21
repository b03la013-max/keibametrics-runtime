import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime/analysis"))
import jra_kdp_conversion_audit as K


def _final(W, P2, P3, pairs, thirds, units, tickets, order=("1", "2", "3", "4", "5", "6")):
    reg = []
    for col, live in (("W", W), ("P2", P2), ("P3", P3)):
        for r in order:
            reg.append({"column": col, "runner_id": r, "status": "CORE" if r in live else "EXCLUDED"})
    return {"static_prediction": {"ranking": list(order)}, "role_registry": reg,
            "pair_dispositions": [{"head": h, "second": s, "status": "PURCHASE"} for h, s in pairs],
            "third_dispositions": [{"head": h, "second": s, "third": t, "status": "PURCHASE"} for h, s, t in thirds],
            "minimum_efficient_coverage": {"coverage_units": units},
            "final_ticket": {"tickets": tickets}}


def _t(bt, sel):
    return {"bet_type": bt, "selection": [int(x) for x in sel], "stake": 100}


def test_winner_outside_W_is_first_loss_W():
    f = _final({"1"}, {"2"}, {"3"}, [("1", "2")], [("1", "2", "3")], [], [_t("EXACTA", "12")])
    r = K.funnel_race(f, ["4", "2", "3"])
    assert r["exacta_first_loss"] == "ROLE_W" and r["trifecta_first_loss"] == "ROLE_W"
    assert r["static_rank"]["4"] == 4


def test_pair_and_third_paths():
    units = [{"kind": "ORDERED_PAIR", "parts": ["1", "2"]}]
    tk = [_t("EXACTA", "12"), _t("TRIFECTA", "124")]
    f = _final({"1"}, {"2"}, {"3", "4"}, [("1", "2")], [("1", "2", "4")], units, tk)
    r = K.funnel_race(f, ["1", "2", "3"])
    assert r["exacta_first_loss"] == "HIT"
    assert r["trifecta_first_loss"] == "THIRD"  # 3 is a P3 but the 1>2>3 third was not disposed


def test_mec_unit_loss_and_recovery_is_combination_level_only():
    units = [{"kind": "ORDERED_PAIR", "parts": ["1", "2"]}, {"kind": "TAIL_SET", "parts": ["1", "2", "3"]}]
    tk = [_t("EXACTA", "12"), _t("TRIO", "123")]
    f = _final({"1"}, {"2"}, {"3"}, [("1", "2")], [("1", "2", "3")], units, tk)
    r = K.funnel_race(f, ["1", "2", "3"])
    assert r["trifecta_first_loss"] == "MEC_UNIT" and r["trifecta_recovered_after"] == []
    assert r["trio_mec_set"] and r["trio_ticket"]
    g = _final({"5"}, {"2"}, {"3"}, [], [], [], [_t("EXACTA", "52")])
    assert K.funnel_race(g, ["1", "2", "3"])["exacta_recovered_after"] == []  # P2 role of runner 2 is not a recovery


def test_stake_profile_hit_but_loss():
    tk = [_t("EXACTA", "12"), _t("EXACTA", "13"), _t("TRIO", "234"), _t("TRIFECTA", "123")]
    f = _final({"1"}, {"2", "3"}, {"3", "4"}, [], [], [], tk)
    s = K.stake_profile(f, ["1", "2", "4"])
    assert s["investment"] == 400 and s["hit_stake_by_type"] == {"EXACTA": 100}
    assert s["by_type"] == {"EXACTA": 200, "TRIO": 100, "TRIFECTA": 100}


def test_structure_groups_profile_is_fixed_and_assigns():
    spec = json.loads(K.GROUPS.read_text())
    assert spec["first_forward_date"] == "20261205" and spec["production_effect"] == "NONE"
    g = K.assign({"zai_win_gap12": 0.5, "aki_axis_failure_risk": 50, "static1_dcr": None,
                  "krs_top_exacta_freq": 0.1, "static1_krs_ssr_w_rank": 2, "field_size": 16}, spec)
    assert g == {"zai_win_gap12": "LOW", "aki_axis_failure_risk": "HIGH", "static1_dcr": "MISSING",
                 "krs_top_exacta_freq": "MID", "static1_krs_ssr_w_rank": "DISAGREE", "field_size": ">=16"}


def test_summarize_splits_w_size_and_periods():
    rows = []
    for d, w, loss, inv, pay in (("20261129", ["1"], "ROLE_W", 1000, 0), ("20261206", ["1", "2"], "HIT", 1000, 3000),
                                 ("20261206", ["1", "2", "3", "4"], "ROLE_P2", 2000, 0)):
        rows.append({"date": d, "W": w, "exacta_first_loss": loss, "trifecta_first_loss": loss, "investment": inv,
                     "payout": pay, "exacta_recovered_after": [], "trifecta_recovered_after": [], "top3": ["1", "2", "3"],
                     "static_rank": {"1": 1}, "trio_set_in_roles": False, "trio_mec_set": False, "trio_ticket": False,
                     "venue": "TKY"})
    s = K._summarize(rows)
    assert s["by_w_size"]["1"] == {"races": 1, "winner_in_W": 0, "investment": 1000, "payout": 0, "pfs": 0.0}
    assert s["by_w_size"]["2"]["pfs"] == 300.0 and s["by_w_size"]["3+"]["winner_in_W"] == 1
    assert K.FORWARD_SPLIT == "20261205"
