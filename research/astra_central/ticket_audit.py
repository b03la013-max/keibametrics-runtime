"""Read-only synthetic analysis of the difference between MEC and retained tickets."""

from collections import Counter
from itertools import permutations
import json
import lab as L
from jra_aki_capital_preflight import AKICapitalError, verify_aki_ticket_binding, sha
from jra_production_postresult import settle_final, BET_N
from post_result_learning import build_post_result_review, build_learning_state


def coverage_id(ticket):
    kind = ticket["bet_type"]
    expected = BET_N[kind]
    numbers = ticket["selection"]
    if (
        len(numbers) != expected
        or len(set(numbers)) != expected
        or any(type(x) is not int or not 1 <= x <= 18 for x in numbers)
    ):
        raise ValueError("BAD_SELECTION")
    if kind == "TRIO":
        numbers = sorted(numbers)
    label = {"EXACTA": "ORDERED_PAIR", "TRIFECTA": "EXACT_THIRD", "TRIO": "TAIL_SET"}[kind]
    return label + ":" + ">".join(map(str, numbers))


def after_cap(full, plan, record):
    """Independent diagnostic. Preserve full-plan receipt, bind the retained body separately."""
    if full["sha256"] != sha({k: v for k, v in full.items() if k != "sha256"}):
        raise ValueError("FULL_PLAN_HASH")
    universe = {x["id"] for x in full["coverage_units"]}
    if not universe or len(universe) != len(full["coverage_units"]):
        raise ValueError("UNIT_UNIVERSE")
    units = {coverage_id(x): x for x in full["tickets"]}
    if set(units) != universe or len(units) != len(full["tickets"]):
        raise ValueError("FULL_PLAN_COVERAGE")
    tickets = plan["tickets"]
    seen = set()
    for ticket in tickets:
        key = coverage_id(ticket)
        if key in seen or units.get(key) != ticket:
            raise ValueError("UNEXPECTED_TICKET")
        seen.add(key)
    cost = sum(t["stake"] for t in tickets)
    if plan["ticket_count"] != len(tickets) or plan["minimum_required_capital"] != cost:
        raise ValueError("INVALID_TOTAL")
    if record and record.get("status") == "APPLIED":
        if (
            record["final_tickets_sha256"] != sha(tickets)
            or record["dropped_ticket_count"] != len(full["tickets"]) - len(tickets)
            or not 0 <= record["ticket_cap"] == len(tickets) <= len(full["tickets"])
            or cost > record["baseline_required_capital"]
        ):
            raise ValueError("CAP_RECORD_MISMATCH")
    elif seen != universe:
        raise ValueError("UNDECLARED_REDUCTION")
    result = dict(
        full_sha256=full["sha256"],
        retained_sha256=sha(tickets),
        full_units=len(universe),
        retained_units=len(seen),
        retained_ratio=len(seen) / len(universe),
        missing=sorted(universe - seen),
        required_yen=cost,
        ordered_heads=sorted({t["selection"][0] for t in tickets if t["bet_type"] != "TRIO"}),
    )
    return dict(result, diagnostic_sha256=sha(result))


def virtual(w, m, tickets, order, price=100, refunds=()):
    final = dict(
        family_id="JRA",
        race_id=L.RACE,
        role_registry=w["role_registry"],
        minimum_efficient_coverage=m,
        final_receipt_sha256="c" * 64,
        capital_policy_decision=dict(decision="EXECUTE_FULL_MEC"),
        final_ticket=dict(tickets=tickets, total_investment=sum(t["stake"] for t in tickets)),
    )
    official = dict(
        top3=list(order),
        refund_runner_ids=list(refunds),
        payouts={k: dict(selection=list(order[:n]), per_100_yen=price) for k, n in BET_N.items()},
    )
    settlement = settle_final(final, official)
    result = dict(
        race_id=L.RACE,
        official_result=official,
        settlement=settlement,
        frozen_prediction_ref=dict(final_receipt_sha256="c" * 64),
    )
    review = build_post_result_review(result, final, review_semantics="DECISION_AWARE_V3")
    learn = build_learning_state(review, effective_time="2099-01-01T17:00:00+09:00")
    return settlement, review, learn


def hit_set(tickets, n):
    ids = {coverage_id(t) for t in tickets}
    return {
        (a, b, c)
        for a, b, c in permutations(range(1, n + 1), 3)
        if f"ORDERED_PAIR:{a}>{b}" in ids
        or f"EXACT_THIRD:{a}>{b}>{c}" in ids
        or "TAIL_SET:" + ">".join(map(str, sorted((a, b, c)))) in ids
    }


def simulate(count=500, n=10, *, grouped=False):
    from conditional_audit import factored

    stats = Counter()
    examples = []
    for seed in range(count):
        try:
            a, w, m, p, r, cap = L.trial(seed, n, grouped=grouped)
        except AKICapitalError as error:
            stats[str(error)] += 1
            continue
        src = L.synthetic_source([str(i + 1) for i in range(n)])
        verified = verify_aki_ticket_binding(w, m, source=src, current_authority=L.AUTH, root=L.ROOT)
        assert verified["ticket_set_sha256"] == sha(m["tickets"])
        for stage, request in (("aki", a), ("with_width", w)):
            for kind, result in factored(request).items():
                stats[stage + "_" + kind] += result["count"]
                stats[stage + "_" + kind + "_mismatches"] += result["mismatches"]
                assert result["mismatches"] == 0
        stats["verified_full"] += 1
        stats[cap["decision"]] += 1
        diag = after_cap(m, p, r)
        if not r or r["status"] != "APPLIED":
            continue
        stats["applied"] += 1
        old = r["baseline_tickets"]
        assert sum(t["stake"] for t in old) == diag["required_yen"]
        before, after = (hit_set(t, n) for t in (old, p["tickets"]))
        stats["unchanged_tickets"] += int(old == p["tickets"])
        stats["changed_hit_set"] += int(before != after)
        if before != after and "first_changed_seed" not in stats:
            stats["first_changed_seed"] = seed
        stats["lost_orders"] += len(before - after)
        stats["gained_orders"] += len(after - before)
        stats["old_hit_orders"] += len(before)
        stats["new_hit_orders"] += len(after)
        stats["cap_drops"] += int(bool(diag["missing"]))
        stats["added_head_absent"] += int(int(r["added_head"]) not in diag["ordered_heads"])
        if diag["missing"] and len(examples) < 3:
            examples.append(dict(seed=seed, added=r["added_head"], **diag))
    return dict(grouped=grouped, seeds=count, runners=n, counts=dict(stats), examples=examples)


if __name__ == "__main__":
    print(
        json.dumps({"uniform": simulate(), "grouped": simulate(grouped=True)}, indent=2, sort_keys=True)
    )
