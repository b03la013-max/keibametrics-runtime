"""Exact structural controls over synthetic, equal-stake sets. No ticket recommendations."""

from collections import Counter, defaultdict
from itertools import combinations, permutations
from functools import lru_cache
from math import comb
import json
import lab as L
from ticket_audit import coverage_id, hit_set
from jra_aki_capital_preflight import AKICapitalError


@lru_cache
def masks(n):
    # Build by order rather than by ticket; one bit for each possible order.
    index = defaultdict(int)
    for i, (a, b, c) in enumerate(permutations(range(1, n + 1), 3)):
        index["ORDERED_PAIR:" + str(a) + ">" + str(b)] |= 1 << i
        index["EXACT_THIRD:" + str(a) + ">" + str(b) + ">" + str(c)] |= 1 << i
        index["TAIL_SET:" + ">".join(map(str, sorted((a, b, c))))] |= 1 << i
    return dict(index)


def bits(tickets, n):
    table = masks(n)
    ids = [coverage_id(t) for t in tickets]
    if len(ids) != len(set(ids)):
        raise ValueError("DUPLICATE")
    seen = 0
    for k in ids:
        seen |= table[k]
    return seen


def bounds(full, current, head, n):
    tickets = full["tickets"]
    kept = current["tickets"]
    if not all(type(t.get("stake")) is int and t["stake"] == 100 for t in tickets):
        raise ValueError("UNEQUAL_STAKES")
    core = [t for t in tickets if t["mec_tier"] == "CORE"]
    other = [t for t in tickets if t["mec_tier"] != "CORE"]
    if any(t not in kept for t in core) or any(t not in tickets for t in kept):
        raise ValueError("CORE_NOT_PRESERVED")
    k = len(kept) - len(core)

    def first(t):
        return t["bet_type"] != "TRIO" and t["selection"][0] == int(head)

    ref = bits(kept, n)
    fixed = bits(core, n)
    fixed_head = any(map(first, core))
    allmask = bits(tickets, n)
    overlaps = sum(masks(n)[coverage_id(t)].bit_count() for t in kept) - ref.bit_count()
    best = 0
    best_with_head = 0
    lossless = False
    count = 0
    current_present = False
    for group in combinations(other, k):
        count += 1
        cover = fixed | bits(group, n)
        best = max(best, cover.bit_count())
        current_present |= cover == ref
        if fixed_head or any(map(first, group)):
            best_with_head = max(best_with_head, cover.bit_count())
            if ref & ~cover == 0 and cover != ref:
                lossless = True
    assert current_present and count == comb(len(other), k)
    return dict(
        subsets=count,
        free_points=k,
        full_orders=allmask.bit_count(),
        covered=ref.bit_count(),
        overlaps=overlaps,
        max_structural=best,
        max_with_added_head=best_with_head,
        includes_added_head=any(map(first, kept)),
        strict_superset_with_head=lossless,
    )


def simulate(count=500, n=10, *, grouped=True):
    stats = Counter()
    examples = {}
    for seed in range(count):
        try:
            _, w, m, p, r, c = L.trial(seed, n, grouped=grouped)
        except AKICapitalError:
            continue
        if not r or r["status"] != "APPLIED":
            continue
        v = bounds(m, p, r["added_head"], n)
        old = r["baseline_tickets"]
        baseline = bits(old, n)
        real = bits(p["tickets"], n)
        assert baseline.bit_count() == len(hit_set(old, n)) and real.bit_count() == len(
            hit_set(p["tickets"], n)
        )
        assert sum(t["stake"] for t in old) == sum(t["stake"] for t in p["tickets"])
        stats["applied"] += 1
        stats["no_free_point"] += int(v["free_points"] == 0)
        stats["role_expanded_without_ordered_ticket"] += int(not v["includes_added_head"])
        stats["head_infeasible"] += int(v["max_with_added_head"] == 0)
        stats["strict_superset_with_head"] += int(v["strict_superset_with_head"])
        stats["below_max"] += int(v["covered"] < v["max_structural"])
        stats["any_overlap"] += int(v["overlaps"] > 0)
        stats["orders_lost_vs_old"] += (baseline & ~real).bit_count()
        stats["orders_gained_vs_old"] += (real & ~baseline).bit_count()
        for key in ("subsets", "covered", "overlaps", "max_structural", "full_orders"):
            stats[key] += v[key]
        if v["free_points"] > 0 and "first_free" not in examples:
            examples["first_free"] = dict(seed=seed, **v)
        if v["strict_superset_with_head"] and "superset" not in examples:
            examples["superset"] = dict(seed=seed, **v)
        if v["covered"] < v["max_structural"] and "below_max" not in examples:
            examples["below_max"] = dict(seed=seed, **v)
    return dict(seeds=count, grouped=grouped, field=n, counts=dict(stats), examples=examples)


if __name__ == "__main__":
    print(
        json.dumps(dict(uniform=simulate(grouped=False), grouped=simulate()), sort_keys=True, indent=2)
    )
