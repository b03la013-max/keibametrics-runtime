"""Structural checks on fabricated fields. Do not load saved FINALs or run a live workflow."""

from collections import Counter
from itertools import permutations, product
import json
import lab as L
from analysis import jra_role_candidate_replay as replay


def factored(request):
    """Rebuild *all* statuses from single-runner roles only, without Pair/Third data."""
    cols = ("W", "P2", "P3")
    roles = {k: {} for k in cols}
    for row in request["role_registry"]:
        k, r, status = row["column"], str(row["runner_id"]), row["status"]
        if k not in roles or r in roles[k] or status not in ("CORE", "PROTECTED", "EXCLUDED"):
            raise ValueError("BAD_ROLE_LEDGER")
        roles[k][r] = status
    ids = {str(x["runner_id"]) for x in request["runners"]}
    if not ids or any(set(roles[k]) != ids for k in cols):
        raise ValueError("ROLE_UNIVERSE")
    live = {k: [r for r in roles[k] if roles[k][r] != "EXCLUDED"] for k in cols}

    def tensor(d):
        expected = {}
        for sequence in product(*(live[k] for k in cols[:d])):
            if len(set(sequence)) != d:
                continue
            core = all(roles[k][r] == "CORE" for k, r in zip(cols, sequence))
            expected[sequence] = "PURCHASE" if core else "PROTECT"
        return expected

    def compare(expected, records, keys):
        observed = {}
        for row in records:
            seq = tuple(str(row[k]) for k in keys)
            if seq in observed:
                raise ValueError("DUPLICATE_DISPOSITION")
            observed[seq] = row["status"]
        diff = sum(expected.get(k) != observed.get(k) for k in set(expected) | set(observed))
        return dict(count=len(observed), mismatches=diff)

    return dict(
        pairs=compare(tensor(2), request["pair_dispositions"], ("head", "second")),
        thirds=compare(tensor(3), request["third_dispositions"], ("head", "second", "third")),
    )


def constant_field(n, starts=6):
    rng = L.random.Random(63)
    rows = [L.runner(i, rng, starts=starts, constant="STRONG") for i in range(1, n + 1)]
    s = L.synthetic_source([str(i + 1) for i in range(n)])
    q = L.static(L.full(rows), s)
    a = L.apply_authorized_v21(q, s, L.AUTH, root=L.ROOT)
    w = L.width.apply(a, root=L.ROOT)
    m = L.mec.build_mec_plan(w, None, strict_head_closure=True, min_stake=100)
    L.mec.validate_mec_plan(m)
    plan, _ = L.width.same_budget_plan(w, m)
    return w, plan, L.resolve_capital_policy(w, plan)


def strong_field_controls():
    results = []
    for age, n in [(6, 3), (6, 4), (6, 5), (6, 6), (0, 4)]:
        w, m, capital = constant_field(n, age)
        assert m["ticket_count"] == n * (n - 1) ** 2
        results.append(
            dict(
                starters=n,
                prior_starts=age,
                **factored(w),
                tickets=m["ticket_count"],
                required=capital["required_capital"],
                decision=capital["decision"],
                limit=capital["ticket_count_limit"],
                gate=w["aki_information_gate"]["action"],
            )
        )
    return results


def worlds():
    # A and B have identical single-position marginals, but no common first pair.
    forward = [tuple((a + b) % 4 + 1 for b in range(4)) for a in range(4)]
    backward = [tuple((a - b) % 4 + 1 for b in range(4)) for a in range(4)]
    # The parity split preserves *every two-position margin*.
    # Once two positions have been fixed, swapping the other two flips parity.
    parity = [[], []]
    for seq in permutations(range(1, 5)):
        inversions = sum(a > b for i, a in enumerate(seq) for b in seq[i + 1 :])
        parity[inversions % 2].append(seq)
    return forward, backward, *parity


def margin(world, *fields):
    return Counter(tuple(seq[k] for k in fields) for seq in world)


def selections(fn, f):
    arms = [fn(f, control=v) for v in (False, True)]
    if not any(arms):
        return None
    assert all(arms) and len(arms[0]) == len(arms[1])
    sets = []
    for arm in arms:
        picked = {tuple(row["selection"]) for row in arm}
        assert len(picked) == len(arm) and all(r["stake"] == 100 for r in arm)
        sets.append(picked)
    assert sets[0] != sets[1]
    return sets


def probes():
    """Feed known structural controls to the public, record-only DRIVE selectors."""
    w, m, _ = constant_field(4)
    # These are selector-level fixtures. Restrict the base to ordered pairs so
    # that the continuation pool is non-empty. No claim of a signed FINAL.
    pairs = [t for t in m["tickets"] if t["bet_type"] == "EXACTA"]
    f = {**w, "final_ticket": {"tickets": pairs}}
    forward, backward, even, odd = worlds()
    assert len(pairs) == len(replay.drive38_widths(f)) * 3 == 12
    assert all(margin(forward, k) == margin(backward, k) for k in range(4))
    assert all(margin(even, i, j) == margin(odd, i, j) for i, j in permutations(range(4), 2))
    assert not margin(forward, 0, 1).keys() & margin(backward, 0, 1).keys()
    assert not margin(even, 0, 1, 2).keys() & margin(odd, 0, 1, 2).keys()
    assert replay.drive38_tickets(f) is replay.drive39_tickets(f) is None

    def probe(world, other, d, fn):
        rows = [dict(zip(("W", "P2", "P3")[:d], s[:d])) for s in world]
        key = "top_exacta_occurrence" if d == 2 else "top_trifecta_occurrence"
        # Deliberately feed the *known* order support, an oracle positive control.
        choices = selections(fn, {**f, "krs_prediction_utility": {key: rows}})
        result = dict(field_orders=len(world), points_per_arm=len(choices[0]))
        for label, picked in zip(("oracle", "static"), choices):
            result[label] = dict(
                on_own_support=sum(s[:d] in picked for s in world),
                on_opposite_support=sum(s[:d] in picked for s in other),
            )
        if d == 2:
            assert Counter(x[0] for x in choices[0]) == Counter(x[0] for x in choices[1])
        return result

    # Probe DRIVE40 with one artificial base triple that does not include W as third.
    f40 = {**w, "final_ticket": {"tickets": [dict(bet_type="TRIFECTA", selection=[1, 2, 3], stake=100)]}}
    left, right = selections(replay.drive40_tickets, f40)
    assert {u[:2] for u in left} == {u[:2] for u in right}
    assert replay.drive40_tickets({**w, "final_ticket": {"tickets": m["tickets"]}}) is None
    assert len(replay.drive39_pool({**w, "final_ticket": {"tickets": m["tickets"]}})) == 0
    return dict(
        drive38=probe(forward, backward, 2, replay.drive38_tickets),
        drive39=probe(even, odd, 3, replay.drive39_tickets),
        drive40=dict(points_per_arm=len(left), same_pairs=True),
        parity_worlds=dict(
            orders_each=len(even), shared_ordered_pairs=len(margin(even, 0, 1)), common_ordered_triples=0
        ),
        synthetic_only=True,
        actual_engine_run=False,
        forward_oos=False,
    )


def run():
    return dict(strong_fields=strong_field_controls(), selectors=probes())


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
