"""Structural limits of positive-exponent sequential rank models.
Fictional fixed inputs. No calibration, market exercise or real-world claims.
"""

from collections import Counter
from itertools import product
from math import fsum

import lab as L
from analysis import jra_stat_model_shadow as sm
from jra_aki_capital_preflight import AKICapitalError
from coverage_controls import bits
from ticket_audit import hit_set


def rank(x):
    return sorted(x, key=lambda h: (-x[h], int(h)))


def strengths(n):
    return {str(i): i / (n * (n + 1) / 2) for i in range(1, n + 1)}


def grid():
    rows = []
    for n in (3, 4, 6, 10, 18):
        p = strengths(n)
        baseline = sm.order_probs(p)
        tally = Counter()
        largest = 0.0
        p_order = rank(p)
        for a, b in product(sm.LAMBDA_GRID, repeat=2):
            z = sm.order_probs(p, a, b)
            for key, total in (("P1", 1), ("Ptop2", 2), ("Ptop3", 3), ("exacta", 1), ("trifecta", 1)):
                largest = max(largest, abs(fsum(z[key].values()) - total))
            r2, r3 = rank(z["Ptop2"]), rank(z["Ptop3"])
            tally["combinations"] += 1
            tally["p2_reordered"] += int(r2 != p_order)
            if n > 3:
                tally["p3_reordered"] += int(r3 != p_order)
            else:
                assert all(abs(x - 1) < 1e-12 for x in z["Ptop3"].values())
                tally["saturated_not_bitwise_tied"] += int(len(set(z["Ptop3"].values())) > 1)
            tally["top3_six_digit_ties"] += int(len({round(v, 6) for v in z["Ptop3"].values()}) < n)
            tally["triple_spectrum_changed"] += int(
                any(abs(v - baseline["trifecta"][key]) > 1e-11 for key, v in z["trifecta"].items())
            )
        assert largest < 1e-11
        rows.append(dict(starters=n, max_total_error=largest, **tally))
    return rows


def view(w):
    """Minimal view consumed by the arm builder. Uses the actual synthetic roles."""
    return dict(
        w,
        final_prediction_package={
            "index_provenance_replay": {"runners": {r["runner_id"]: {} for r in w["runners"]}}
        },
    )


def measure(seed, grouped=False):
    _, w, _, p, _, capital = L.trial(seed, grouped=grouped)
    if capital["no_bet"]:
        return dict(status="NO_BET")
    orig = p["tickets"]
    demand = sum(t["stake"] for t in orig)
    before = sm.role_counts(w)
    fixture = view(w)
    op = sm.order_probs(strengths(10))
    op2 = sm.order_probs(strengths(10), 0.5, 1.5)
    arm = sm.build_arm(fixture, op, demand)
    other = sm.build_arm(fixture, op2, demand)
    assert arm["roles"] == other["roles"]
    after = {k: len(v) for k, v in arm["roles"].items()}
    assert before["W"] == after["W"] and before["P3"] == after["P3"]
    expected = before["P2"] == 1
    assert after["P2"] == before["P2"] + int(expected)
    if arm["status"] != "BUILT" or other["status"] != "BUILT":
        return dict(status="MEC_REFUSED", expanded=expected)
    assert arm["investment"] == other["investment"] == demand

    def profile(tickets):
        cover = bits(tickets, 10)
        assert cover.bit_count() == len(hit_set(tickets, 10))
        return dict(
            orders=cover.bit_count(), tickets=len(tickets), stake=sum(t["stake"] for t in tickets)
        )

    def key(tickets):
        return sorted((t["bet_type"], tuple(t["selection"]), t["stake"]) for t in tickets)

    return dict(
        status="BUILT",
        old=before,
        new=after,
        expanded=expected,
        original=profile(orig),
        harville=profile(arm["tickets"]),
        discount=profile(other["tickets"]),
        same_ticket_allocation=key(arm["tickets"]) == key(other["tickets"]),
    )


def sample(grouped, count=100):
    counts = Counter()
    for seed in range(count):
        try:
            case = measure(seed, grouped)
        except AKICapitalError as exc:
            if not str(exc).startswith("AKI_"):
                raise
            counts["AKI_STOP"] += 1
            continue
        counts[case["status"]] += 1
        if case["status"] == "BUILT":
            counts["expanded_p2"] += int(case["expanded"])
            counts["different_tickets"] += int(not case["same_ticket_allocation"])
            counts["different_coverage_size"] += int(
                case["harville"]["orders"] != case["discount"]["orders"]
            )
    return dict(fictional_fields=count, **counts)


def run():
    return dict(
        grid=grid(),
        conditioning=conditioning(),
        example=measure(9),
        uniform=sample(False),
        grouped=sample(True),
        forward_races=0,
        production_effect="NONE",
    )


def stable_order(p, a, b):
    """Same analytical rule and floor, summing only available scores at each step."""
    from math import isfinite

    if (
        len(p) < 3
        or any(type(v) not in (float, int) or not isfinite(v) or v < 0 for v in p.values())
        or abs(fsum(p.values()) - 1) > 1e-12
        or any(type(v) not in (float, int) or not 0.5 <= v <= 1.5 for v in (a, b))
    ):
        raise ValueError("PL_INPUT")
    second = {i: max(1e-15, v) ** a for i, v in p.items()}
    third = {i: max(1e-15, v) ** b for i, v in p.items()}
    pairs = {}
    triples = {}
    for i, v in p.items():
        rest = [j for j in p if j != i]
        denom = fsum(second[j] for j in rest)
        for j in rest:
            pairs[i, j] = v * (second[j] / denom)
            ends = [k for k in rest if k != j]
            remaining = fsum(third[k] for k in ends)
            for k in ends:
                triples[i, j, k] = pairs[i, j] * (third[k] / remaining)

    def marginal(cells):
        return {i: fsum(v for order, v in cells.items() if i in order) for i in p}

    return dict(
        P1=dict(p), Ptop2=marginal(pairs), Ptop3=marginal(triples), exacta=pairs, trifecta=triples
    )


def conditioning():
    from itertools import permutations

    rows = []
    for epsilon in (0.001, 1e-6, 1e-8, 1e-10, 1e-11, 1e-12, 1e-15):
        for a, b in ((1.0, 1.0), (0.5, 1.5)):
            p = {"1": 0.8, "2": 0.2 - epsilon, "3": epsilon}
            old = []
            new = []
            for keys in permutations(p):
                v = {k: p[k] for k in keys}
                observed = sm.order_probs(v, a, b)
                alt = stable_order(v, a, b)
                old.append(fsum(observed["trifecta"].values()))
                new.append(fsum(alt["trifecta"].values()))
                assert max(abs(x - 1) for x in alt["Ptop3"].values()) <= 1e-14
            rows.append(
                dict(
                    epsilon=epsilon,
                    lambda2=a,
                    lambda3=b,
                    published=old[0],
                    old_min=min(old),
                    old_max=max(old),
                    new_max_abs_error=max(abs(x - 1) for x in new),
                )
            )
    return rows
