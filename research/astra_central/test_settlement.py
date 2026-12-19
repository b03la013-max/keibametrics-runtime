from copy import deepcopy
import pytest
import settlement_audit as S
from jra_production_postresult import ProductionPostResultError


def test_per_role_is_distinct_from_joint_coverage():
    outcome = S.official([5, 6, 1], tie=True)
    final = S.final_for(0, True)
    settled, r, l = S.review_case(final, outcome)
    assert not settled["winning_tickets"] and r["prediction"]["status"] == "PASS"
    failure = r["failure_localization"]
    assert (
        not failure["joint_all_role_capture_any_valid_order"]
        and not failure["joint_pair_role_capture_any_valid_order"]
    )
    assert S.attribution(r) == "ORDER_DEPENDENCY_REVIEW_REQUIRED"
    assert "PAIR_RESIDUAL" not in l["shadow_candidates"]


def test_no_bet_and_complete_refund():
    f = S.final_for(19, False)
    assert len(f["final_ticket"]["tickets"]) == 1
    x = S.check(f, S.official([2, 4, 6], refund=[5]))
    assert x["profit_loss"] == 0 and x["pfs"] is None and x["effective_investment"] == 0
    f.update(
        capital_policy_decision=dict(decision="PAPER"),
        final_ticket=dict(tickets=[], total_investment=0, no_bet=True),
    )
    settled, r, _ = S.review_case(f, S.official([2, 4, 6]))
    assert (
        settled["recommendation_pfs"] is None
        and r["capital"]["pfs_status"] == "NOT_APPLICABLE_ZERO_EXPOSURE"
    )


def test_both_tied_order_tickets_can_pay_once():
    f = S.final_for(19, False)
    f["final_ticket"] = dict(
        tickets=[
            dict(bet_type=k, selection=s, stake=100)
            for k, s in [
                ("EXACTA", [1, 2]),
                ("EXACTA", [2, 1]),
                ("TRIO", [1, 2, 3]),
                ("TRIFECTA", [1, 2, 3]),
                ("TRIFECTA", [2, 1, 3]),
            ]
        ],
        total_investment=500,
    )
    settled = S.check(f, S.official([1, 2, 3], tie=True))
    assert settled["total_payout"] == 2570 and len(settled["winning_tickets"]) == 5


@pytest.mark.parametrize(
    "fault",
    [
        "duplicate",
        "refund_top",
        "nonfinisher",
        "duplicate_trio",
        "bad_order",
        "missing_payout",
        "ticket",
    ],
)
def test_bad_result_or_repeated_payment_rejected(fault):
    f = S.final_for(19, False)
    x = S.official([1, 2, 3], tie=True)
    if fault == "duplicate":
        x["top3_orders"].append([2, 1, 3])
    elif fault == "refund_top":
        x["refund_runner_ids"] = [1]
    elif fault == "nonfinisher":
        x.update(refund_runner_ids=[4], non_finishers=[dict(horse_no=4, finish_status="DID_NOT_FINISH")])
    elif fault == "duplicate_trio":
        x["payouts"]["TRIO"].append(dict(selection=[3, 2, 1], per_100_yen=410))
    elif fault == "bad_order":
        x["top3_orders"][1] = [2, 1, 4]
    elif fault == "ticket":
        f = deepcopy(f)
        f["final_ticket"]["tickets"] *= 2
    else:
        x["payouts"]["EXACTA"].pop()
    with pytest.raises(ProductionPostResultError):
        S.settle_final(f, x)
