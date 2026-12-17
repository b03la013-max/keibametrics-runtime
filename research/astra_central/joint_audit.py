"""Synthetic tests for compatibility of simulated order counts.

Interpret SSR as exact single-pool frequencies only in a declared synthetic control.
Neither engine semantics nor missing top-list entries are inferred from a receipt.
No signed output, recommendation or official eligibility is produced.
"""

from collections import Counter
from itertools import combinations, permutations
from fractions import Fraction
from copy import deepcopy

import networkx as nx

import lab as L
from jra_krs_measurement import build_krs_prediction_utility as utility
from checks import krs_inputs_consistent

KEYS = ("SSR-W", "SSR-P2", "SSR-P3", "SSR-T3")
COL = ("W", "P2", "P3")
SCOPE = "EXACT_ONE_POOL_NO_TIES_UNROUNDED"


def count_value(v, n):
    if type(v) not in (float, int):
        raise ValueError("FREQUENCY_TYPE")
    try:
        number = Fraction(str(v)) * n
    except ValueError as exc:
        raise ValueError("FREQUENCY_VALUE") from exc
    if not 0 <= number <= n:
        raise ValueError("FREQUENCY_RANGE")
    if number.denominator != 1:
        raise ValueError("PRECISION_OR_POOL_UNCONFIRMED")
    return int(number)


def parse(output, starters):
    """Exact integer marginals and reported cells; the scope is explicit in assess()."""
    n = output["snapshot"]["run_count"]
    if type(n) is not int or n <= 0:
        raise ValueError("RUN_COUNT")
    if (
        len(starters) < 3
        or any(type(k) is not int or not 1 <= k <= 18 for k in starters)
        or len(set(starters)) != len(starters)
    ):
        raise ValueError("STARTER_SET")
    rows = output["summary"]
    ids = [r["horse_no"] for r in rows]
    if any(type(k) is not int for k in ids) or len(ids) != len(starters) or set(ids) != set(starters):
        raise ValueError("ROW_IDS")
    first, second, third, included = [
        {row["horse_no"]: count_value(row[key], n) for row in rows} for key in KEYS
    ]
    if any(sum(m.values()) != n for m in [first, second, third]):
        raise ValueError("COLUMN_TOTAL")
    if any(first[i] + second[i] + third[i] != included[i] for i in ids):
        raise ValueError("TOP_THREE_IDENTITY")

    def extract(key, positions):
        counts = {}
        for row in output.get(key, []):
            cell = tuple(row[k] for k in COL[:positions])
            if any(type(v) is not int or v not in first for v in cell) or len(set(cell)) != positions:
                raise ValueError("ORDER_IDS")
            if cell in counts:
                raise ValueError("DUPLICATE_CELL")
            count = row["count"]
            if (
                type(count) is not int
                or not 0 <= count <= n
                or count != count_value(row["frequency"], n)
            ):
                raise ValueError("CELL_COUNT")
            counts[cell] = count
        return counts

    pairs = extract("top_exacta_occurrence", 2)
    triples = extract("top_trifecta_occurrence", 3)
    return n, first, second, third, pairs, triples


def complete_pair_flow(pairs, third, observed):
    """Maximum compatible total with fixed pair and third marginals.

    All margins must be integer counts; absent triples are free. A reported
    triple (even zero) is an equality and cannot be assigned extra mass.
    """
    pair_remaining = Counter(pairs)
    third_remaining = Counter(third)
    for (a, b, c), v in observed.items():
        pair_remaining[a, b] -= v
        third_remaining[c] -= v
    if min([*pair_remaining.values(), *third_remaining.values()]) < 0:
        raise ValueError("FIXED_CELL_OVERFLOW")
    graph = nx.DiGraph()
    graph.add_nodes_from(["source", "sink"])
    for pair, val in pair_remaining.items():
        if val <= 0:
            continue
        graph.add_edge("source", pair, capacity=val)
        for c, needed in third_remaining.items():
            if needed > 0 and c not in pair and (*pair, c) not in observed:
                graph.add_edge(pair, c, capacity=min(needed, val))
    for c, v in third_remaining.items():
        graph.add_edge(c, "sink", capacity=v)
    result = nx.maximum_flow_value(graph, "source", "sink")
    return int(result + sum(observed.values()))


def subset_limits(pairs, third, n):
    """For complete pairs, no fixed triples and valid margins these are sufficient too."""
    gaps = []
    for a, b in combinations(sorted(third), 2):
        excess = third[a] + third[b] + pairs.get((a, b), 0) + pairs.get((b, a), 0) - n
        if excess > 0:
            gaps.append(dict(excluded=[a, b], excess=excess))
    return gaps


def assess(output, starters, *, scope=None):
    """Conditional checks only. No missing cell is silently assigned probability zero."""
    if scope != SCOPE:
        return {"state": "UNKNOWN", "reason": "POOL_DEFINITION_UNCONFIRMED"}
    try:
        n, f, s, t, pairs, triples = parse(output, starters)
        known = Counter()
        thirds = Counter()
        for (a, b, c), v in triples.items():
            known[a, b] += v
            thirds[c] += v
        for k, v in pairs.items():
            if known[k] > v:
                raise ValueError("TRIPLE_ABOVE_PAIR")
            known[k] = v
        for i in f:
            if (
                sum(v for (a, b), v in known.items() if a == i) > f[i]
                or sum(v for (a, b), v in known.items() if b == i) > s[i]
                or thirds[i] > t[i]
            ):
                raise ValueError("MARGINAL_OVERFLOW")
        gaps = subset_limits(known, t, n)
        data = dict(runs=n, known_pair_mass=sum(known.values()), subset_violations=gaps)
        if data["known_pair_mass"] < n:
            # No certificate for the unobserved portion. A partial lower bound
            # can still refute a common pool if there is a subset violation.
            return dict(
                data,
                state="INCOMPATIBLE" if gaps else "UNKNOWN",
                reason="SUBSET_OVERFLOW" if gaps else "TRUNCATED_PAIR_TABLE",
            )
        matched = complete_pair_flow(known, t, triples)
        if not triples:
            assert (matched == n) == (not gaps)
        return dict(
            data,
            state="COMPATIBLE" if matched == n else "INCOMPATIBLE",
            max_matched=matched,
            shortage=n - matched,
        )
    except ValueError as exc:
        reason = str(exc)
        return dict(
            state="UNKNOWN" if reason == "PRECISION_OR_POOL_UNCONFIRMED" else "INVALID", reason=reason
        )
    except (TypeError, KeyError, AttributeError):
        return dict(state="UNKNOWN", reason="INSUFFICIENT_STRUCTURE")


def output(n, ids, pairs, third, triples=None):
    def row(i):
        w = sum(v for (a, b), v in pairs.items() if a == i)
        p = sum(v for (a, b), v in pairs.items() if b == i)
        z = third.get(i, 0)
        return {
            "horse_no": i,
            **dict(zip(KEYS, [w / n, p / n, z / n, (w + p + z) / n], strict=True)),
            "Robustness": "A",
        }

    def display(table):
        return [
            dict(zip(COL, order), count=v, frequency=v / n)
            for order, v in sorted(table.items(), key=lambda x: (-x[1], x[0]))
        ]

    return dict(
        summary=[row(i) for i in ids],
        snapshot=dict(run_count=n, role_zones=dict(w_max_rank=1, p2_max_rank=2, p3_max_rank=3)),
        top_exacta_occurrence=display(pairs),
        top_trifecta_occurrence=display(triples or {}),
    )


def fixture(*, cross=False, amount=1750, multiplier=1):
    ids = list(range(1, 5))
    linked = [{1, 3}, {2, 4}] if cross else [{1, 2}, {3, 4}]
    pairs = {(a, b): multiplier * (1100 if {a, b} in linked else 75) for a, b in permutations(ids, 2)}
    t = {i: multiplier * (amount if i <= 2 else 2500 - amount) for i in ids}
    return output(5000 * multiplier, ids, pairs, t)


def pair_origin(request, report):
    """Audit-only labels from existing dispositions and actual KRS proposals."""
    active = {(int(p["head"]), int(p["second"])): p["status"] for p in request["pair_dispositions"]}
    new = {(p["head"], p["second"]) for p in report["actionable_ordered_pair_proposals"]}
    diagnostics = []
    for item in report["actionable_pair_third_proposals"]:
        key = item["head"], item["second"]
        status = active.get(key, "ABSENT")
        label = {"PROTECT": "CURRENT_PROTECT", "PURCHASE": "CURRENT_PURCHASE"}.get(status)
        if not label:
            label = "KRS_ACTIONABLE_PAIR" if key in new else "UNKNOWN"
        diagnostics.append(
            dict(
                key=[*key, item["third"]],
                pair_status=status,
                new_pair=key in new,
                received=item["pair_source"],
                diagnostic=label,
                conflict=label != item["pair_source"],
            )
        )
    return sorted(diagnostics, key=lambda x: x["key"])


def provenance(order):
    _, w, m, *_ = L.trial(19)
    ids = list(range(1, 11))
    h, s, t = order
    out = output(5000, ids, {(h, s): 5000}, {t: 5000}, {order: 5000})
    verified = assess(out, ids, scope=SCOPE)
    assert verified["state"] == "COMPATIBLE"
    u = utility(w, dict(status="EXECUTED", output=out))
    before = deepcopy(u)
    note = pair_origin(w, u)
    assert u == before
    found = next(x for x in note if x["key"] == list(order))
    return dict(
        found,
        production_effect=u["production_effect"],
        same_mec=L.mec.build_mec_plan(w, u)["tickets"] == m["tickets"],
    )


def source_grid():
    """One coherent, deliberately degenerate support table per order."""
    _, w, m, *_ = L.trial(19)
    counts = Counter()
    ids = list(range(1, 11))
    for order in permutations(ids, 3):
        h, s, t = order
        output_view = output(5000, ids, {(h, s): 5000}, {t: 5000}, {order: 5000})
        u = utility(w, dict(status="EXECUTED", output=output_view))
        note = pair_origin(w, u)
        assert u["production_effect"] == "NONE"
        assert len(note) <= 1
        counts["orders"] += 1
        if not note:
            counts["no_third_proposal"] += 1
            continue
        p = note[0]
        assert p["key"] == list(order)
        counts[p["diagnostic"]] += 1
        counts["mismatch"] += int(p["conflict"])
        assert p["conflict"] == (p["pair_status"] == "PROTECT")
        if p["conflict"]:
            assert not p["new_pair"]
            assert L.mec.build_mec_plan(w, u)["tickets"] == m["tickets"]
    counts["third_proposals"] = counts["orders"] - counts["no_third_proposal"]
    return dict(counts)


def run():
    ids = list(range(1, 5))
    from conditional_audit import constant_field

    w, _, _ = constant_field(4)
    panels = {}
    for multiplier in (1, 4):
        flows = {}
        for name, obj in [
            ("clustered", fixture(multiplier=multiplier)),
            ("crossed", fixture(cross=True, multiplier=multiplier)),
            ("edge", fixture(amount=1400, multiplier=multiplier)),
            ("over", fixture(amount=1401, multiplier=multiplier)),
        ]:
            response = dict(status="EXECUTED", output=obj)
            krs_inputs_consistent(w, response)
            report = utility(w, response)
            a = assess(obj, ids, scope=SCOPE)
            assert report["production_effect"] == "NONE"
            flows[name] = dict(
                a, role_ranks=[{k: row["ranks"][k] for k in KEYS} for row in report["summary"]]
            )
        assert flows["clustered"]["role_ranks"] == flows["crossed"]["role_ranks"]
        panels[str(5000 * multiplier)] = flows
    incomplete = fixture()
    incomplete["top_exacta_occurrence"] = incomplete["top_exacta_occurrence"][:2]
    return dict(
        synthetic_only=True,
        engine_executed=False,
        forward_admissions=0,
        panels=panels,
        partial=assess(incomplete, ids, scope=SCOPE),
        undeclared=assess(incomplete, ids),
        source_grid=source_grid(),
        pair_origin=[provenance(x) for x in ((1, 5, 2), (5, 9, 2), (9, 5, 2))],
    )
