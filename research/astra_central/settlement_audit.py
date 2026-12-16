"""Deterministic payout and review controls. Artificial amounts and exhaustive orders only."""

from itertools import permutations
from collections import Counter
import json
import lab as L
from jra_production_postresult import settle_final
from post_result_learning import build_post_result_review, build_learning_state
from ticket_audit import hit_set

PRICES = {"EXACTA": 250, "TRIO": 410, "TRIFECTA": 830}


def final_for(seed, grouped):
    _, w, m, p, _, c = L.trial(seed, grouped=grouped)
    return dict(
        family_id="JRA",
        race_id=L.RACE,
        role_registry=w["role_registry"],
        minimum_efficient_coverage=m,
        capital_policy_decision=c,
        final_receipt_sha256="c" * 64,
        final_ticket=dict(
            tickets=p["tickets"], total_investment=p["minimum_required_capital"], no_bet=False
        ),
    )


def official(order, *, tie=False, refund=()):
    a, b, c = order
    valid = [[a, b, c]]
    if tie:
        assert a < b
        valid.append([b, a, c])
    p = {}
    for k, yen in PRICES.items():
        selected = [sorted(order)] if k == "TRIO" else [o[:2] if k == "EXACTA" else o for o in valid]
        p[k] = [dict(selection=s, per_100_yen=yen) for s in selected]
    out = dict(top3=valid[0], payouts=p, refund_runner_ids=list(refund))
    if tie:
        out.update(
            top3_orders=valid,
            finish_groups=[dict(finish=1, horse_numbers=[a, b]), dict(finish=3, horse_numbers=[c])],
            dead_heat=True,
        )
    return out


def check(final, outcome):
    orders = outcome.get("top3_orders", [outcome["top3"]])
    price = refund = stake = 0
    for ticket in final["final_ticket"]["tickets"]:
        selection = ticket["selection"]
        kind = ticket["bet_type"]
        stake += ticket["stake"]
        if set(selection) & set(outcome["refund_runner_ids"]):
            refund += ticket["stake"]
            continue
        if any(
            (set(order) == set(selection) if kind == "TRIO" else order[: len(selection)] == selection)
            for order in orders
        ):
            price += PRICES[kind] * (ticket["stake"] // 100)
    settlement = settle_final(final, outcome)
    assert (settlement["total_payout"], settlement["profit_loss"], settlement["refund"]) == (
        price,
        price + refund - stake,
        refund,
    )
    assert settlement["pfs"] == (100 * price / (stake - refund) if stake != refund else None)
    assert settlement["actual_purchase_pfs"] is None
    return settlement


def review_case(final, outcome):
    settled = check(final, outcome)
    result = dict(
        race_id=L.RACE,
        official_result=outcome,
        settlement=settled,
        frozen_prediction_ref=dict(final_receipt_sha256=final["final_receipt_sha256"]),
    )
    review = build_post_result_review(result, final, review_semantics="DECISION_AWARE_V3")
    learned = build_learning_state(review, effective_time="2099-01-01T17:00:00+09:00")
    assert (
        not learned["production_change_authorized"]
        and learned["source_review_sha256"] == review["sha256"]
    )
    return settled, review, learned


def attribution(review):
    failure = review["failure_localization"]
    primary = failure["first_material_failure"]
    if primary in failure["dependent_conversion_failures"]:
        return "ORDER_DEPENDENCY_REVIEW_REQUIRED"
    return primary


def run():
    results = []
    for seed, grouped in [(9, False), (19, False), (0, True), (28, True), (352, True)]:
        f = final_for(seed, grouped)
        winners = hit_set(f["final_ticket"]["tickets"], 10)
        counts = Counter()
        for o in permutations(range(1, 11), 3):
            result = check(f, official(o))
            counts["unique_orders"] += 1
            assert bool(result["winning_tickets"]) == (o in winners)
            counts["paid_orders"] += int(bool(result["winning_tickets"]))
            if o[0] < o[1]:
                check(f, official(o, tie=True))
                counts["tied_first"] += 1
            if 1 not in o:
                check(f, official(o, refund=(1,)))
                counts["refund_cases"] += 1
        results.append(dict(seed=seed, grouped=grouped, counts=dict(counts)))
    settlement, r, l = review_case(final_for(0, True), official([5, 6, 1], tie=True))
    return dict(
        cases=results,
        dead_heat=dict(
            roles=r["prediction"]["status"],
            winner_exists=bool(settlement["winning_tickets"]),
            failure=r["failure_localization"],
            dominant_owner=r["pfs_improvement"]["dominant_pfs_loss_owner"]["owner"],
            tracks=l["shadow_candidates"],
            diagnostic=attribution(r),
        ),
    )


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
