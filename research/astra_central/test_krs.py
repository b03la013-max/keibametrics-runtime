from copy import deepcopy
from math import inf, nan
import pytest
import lab as L
from jra_krs_measurement import build_krs_prediction_utility, evaluate_against_result
from krs_prediction_utility import evaluate_against_result as occurrence
from checks import krs_inputs_consistent


def response():
    rows = [
        dict(
            horse_no=i,
            Robustness="A",
            **{"SSR-W": i / 55, "SSR-P2": i / 55, "SSR-P3": i / 55, "SSR-T3": 3 * (11 - i) / 55},
        )
        for i in range(1, 11)
    ]
    return dict(
        status="EXECUTED",
        output=dict(
            summary=rows, snapshot=dict(role_zones=dict(w_max_rank=1, p2_max_rank=2, p3_max_rank=3))
        ),
    )


def test_missing_not_zero():
    _, w, m, *_ = L.trial(19)
    k = response()
    for row in k["output"]["summary"]:
        for name in ("SSR-W", "SSR-P2", "SSR-P3", "SSR-T3"):
            del row[name]
    u = build_krs_prediction_utility(w, k)
    assert [x["horse_no"] for x in u["actionable_role_proposals"]] == [1, 2, 3]
    assert all(x["occurrence_rate"] == 0 for x in u["actionable_role_proposals"])
    assert m["tickets"] == L.mec.build_mec_plan(w, u)["tickets"]
    with pytest.raises(ValueError, match="UNAVAILABLE"):
        krs_inputs_consistent(w, k)


@pytest.mark.parametrize("value", [True, nan, inf, -1, None])
def test_invalid_frequency(value):
    _, w, *_ = L.trial(19)
    k = response()
    k["output"]["summary"][0]["SSR-T3"] = value
    with pytest.raises(ValueError, match="UNAVAILABLE"):
        krs_inputs_consistent(w, k)


def test_duplicate_summary_rows():
    _, w, *_ = L.trial(19)
    k = response()
    k["output"]["summary"].append(deepcopy(k["output"]["summary"][0]))
    with pytest.raises(ValueError, match="UNIVERSE"):
        krs_inputs_consistent(w, k)


def test_occurrence_and_role_rank_are_different_questions():
    _, w, m, *_ = L.trial(19)
    k = response()
    krs_inputs_consistent(w, k)
    u = build_krs_prediction_utility(w, k)
    order = [10, 9, 1]
    a = evaluate_against_result(u, order)
    b = occurrence(u, order)
    assert a["rank_comparison"][2]["krs_rank"] == 1
    assert b["rank_comparison"][2]["krs_rank"] == 10
    assert L.mec.build_mec_plan(w, u)["tickets"] == m["tickets"]
