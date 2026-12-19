"""Identifier sensitivity at exact WIN ties in the R56 column selector.

Synthetic established runners only. All evidence stays with the runner. No new
tie rule, production recommendation, real odds, or qualification decision.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import permutations
import lab as L
import math_audit
from jra_aki_capital_preflight import AKICapitalError
from jra_aki_no_bet_terminal import diagnose
from ticket_audit import hit_set
from coverage_controls import bits
from jra_aki_capital_preflight import sha

# Two vectors over the 71 registered features differ in exactly three entries.
DIFFERENCE = {
    "jockey_quality": ("POSITIVE", "EXCEPTIONAL"),
    "physical_readiness": ("EXCEPTIONAL", "VERY_WEAK"),
    "target_intent": ("CAUTION", "EXCEPTIONAL"),
}
SCENARIOS = ("width", "capital", "pair")


def proof():
    profiles = L.M["index_profiles"]["ESTABLISHED"]
    scale = L.M["category_scale"]
    table = {}
    for name, weight in (
        ("WIN", L.idx.ZAI_WIN_WEIGHTS["v1.2"]),
        ("PLACE", L.idx.ZAI_PLACE_WEIGHTS["v1.2"]),
    ):
        contributions = {}
        for feature, (a, b) in DIFFERENCE.items():
            v = sum(F(str(weight[k])) * F(str(record.get(feature, 0))) for k, record in profiles.items())
            contributions[feature] = v * (scale[a] - scale[b])
        total = sum(contributions.values())
        table[name] = dict(
            exact_difference=str(total), terms={k: float(v) for k, v in contributions.items()}
        )
    assert table["WIN"]["exact_difference"] == "0"
    return table


def field(scenario, a=2, b=10, *, reverse=False):
    assert scenario in SCENARIOS and a != b and min(a, b) >= 1 and max(a, b) <= 10
    rng = L.random.Random(63)
    order = [3, 4, 5, 6, 7, 8, 9, 1, 2, 10]
    rest = [n for n in order if n not in {a, b}]
    mapping = dict(zip([a, b] + rest, "ABCDEFGHIJ", strict=True))
    ids = range(1, 11)
    runners = []
    for n in ids:
        label = mapping[n]
        strong = label in ("ABCDEF" if scenario == "capital" else "ABCDE")
        row = L.runner(n, rng, constant="POSITIVE" if strong else "NEUTRAL")
        row["name"] = "FICTION_" + label
        evidence = row["evidence_features"]
        if label in ("A", "B"):
            for f, v in DIFFERENCE.items():
                evidence[f] = L.feature(f, v[label == "B"])
            evidence["pedigree_surface"] = L.feature(
                "pedigree_surface", "EXCEPTIONAL" if scenario == "pair" else "STRONG"
            )
        if label == "F" and scenario == "capital":
            evidence["jockey_quality"] = L.feature("jockey_quality", "NEUTRAL")
        runners.append(row)
    if reverse:
        runners.reverse()
    source = L.synthetic_source([str(i) for i in ids])
    for item in source["aki_external_observations"]:
        item["win_odds"] = {str(i): 5.0 for i in ids}
    # This is a feature-level control. Race context and number-specific
    # evidence are held constant. A live lane switch is not measured.
    q = L.static(L.full(runners), source)
    return mapping, source, q


def evaluate(scenario, a=2, b=10, *, reverse=False):
    mapping, source, q = field(scenario, a, b, reverse=reverse)

    def label(n):
        return mapping[int(n)]

    scores = {label(r["runner_id"]): L.values(r) for r in q["runners"]}
    for r in q["runners"]:
        math_audit.independent(r)
    assert scores["A"]["ZAI_WIN"] == scores["B"]["ZAI_WIN"] == max(r["ZAI_WIN"] for r in scores.values())
    facts = L.compile_features(q, source, L.POLICY)["aki_selection_features"]["runners"]
    anchors = {role: label(f["source_fact"]["anchor_runner"]) for role, f in facts[str(a)].items()}
    numeric = label(q["static_prediction"]["ranking"][0])
    gaps = {label(n): round(data["P2"]["source_fact"]["normalized_gap"], 8) for n, data in facts.items()}
    assert numeric == label(min(a, b))
    assert anchors["W"] == label(min(str(a), str(b)))
    try:
        selected = L.apply_authorized_v21(q, source, L.AUTH, root=L.ROOT)
    except AKICapitalError as exc:
        if str(exc) != "AKI_SELECTED_HEAD_WITHOUT_MATERIAL_PAIR":
            raise
        info = diagnose(q, source, authority=L.AUTH, root=L.ROOT)
        assert info["code"] == str(exc) and info["heads_without_material_pair"]
        axes = info["axes"]
        chosen = info
        planned = executable = 0
        decision = "AKI_SELECTION_INSUFFICIENT_NO_BET_DIAGNOSTIC"
        tickets = []
    else:
        chosen = selected["aki_column_selection"]
        axes = selected["static_prediction"]["aki_jra_v21"]["axes"]
        w = L.width.apply(selected, root=L.ROOT)
        plan = L.mec.build_mec_plan(w, None, strict_head_closure=True, min_stake=100)
        L.mec.validate_mec_plan(plan)
        capped, rec = L.width.same_budget_plan(w, plan)
        assert rec["status"] == "NOT_APPLICABLE_W_NOT_SINGLE_HEAD"
        capital = L.resolve_capital_policy(w, capped)
        decision = capital["decision"]
        planned = capital["required_capital"]
        tickets = [] if capital["no_bet"] else capped["tickets"]
        executable = sum(int(t["stake"]) for t in tickets)
        assert planned == 100 * len(capped["tickets"])
        assert executable == (0 if capital["no_bet"] else planned)
    orders = {tuple(label(n) for n in t) for t in hit_set(tickets, 10)}
    assert len(orders) == bits(tickets, 10).bit_count()
    normalized = []
    for t in tickets:
        kind = t["bet_type"]
        ordered = [label(n) for n in t["selection"]]
        normalized.append((kind, sorted(ordered) if kind == "TRIO" else ordered, t["stake"]))
    cols = {k: sorted(label(n) for n in v) for k, v in chosen["columns"].items()}
    return dict(
        input_scores_sha256=sha(scores),
        scores={k: {m: scores[k][m] for m in ("ZAI_WIN", "ZAI_PLACE", "T3I")} for k in "AB"},
        runner_numbers=[a, b],
        static_top=numeric,
        anchors=anchors,
        mixed_tie_order=numeric != anchors["W"],
        p2_gap=gaps,
        axes=axes,
        columns=cols,
        triggers=chosen["triggers"],
        decision=decision,
        required=planned,
        effective_plan_yen=executable,
        effective_tickets=len(tickets),
        ticket_set_sha256=sha(sorted(normalized)),
        covered_order_count=len(orders),
    ), orders


def control(scenario):
    out = Counter()
    class_sets = {}
    order_mismatches = 0
    hashes = set()
    prices = set()
    directions = {}
    for a, b in permutations(range(1, 11), 2):
        row, hits = evaluate(scenario, a, b)
        hashes.add(row["input_scores_sha256"])
        prices.add(row["effective_plan_yen"])
        order_mismatches += int(row["mixed_tie_order"])
        code = row["anchors"]["W"] + "_" + row["decision"] + "_" + str(row["required"])
        out[code] += 1
        class_sets.setdefault(code, set()).add(row["ticket_set_sha256"])
        if (a, b) in ((2, 10), (10, 2)):
            directions[(a, b)] = (row, hits)
    assert len(hashes) == 1 and order_mismatches == 16
    x, h1 = directions[(2, 10)]
    y, h2 = directions[(10, 2)]
    return dict(
        allocations=sum(out.values()),
        score_profiles=len(hashes),
        sensitivity=shadow(field(scenario)[2]["runners"]),
        mixed_orders=order_mismatches,
        groups=dict(sorted(out.items())),
        unique_normalized_ticket_sets={k: len(v) for k, v in sorted(class_sets.items())},
        min_effective_yen=min(prices),
        max_effective_yen=max(prices),
        first=x,
        swapped=y,
        orders_first_only=len(h1 - h2),
        orders_swapped_only=len(h2 - h1),
        common_orders=len(h1 & h2),
        admission=False,
    )


def run():
    return dict(synthetic_only=True, proof=proof(), scenarios={s: control(s) for s in SCENARIOS})


def discordance_bounds(ranks):
    """Exact inversion extrema under all shared tie orders on two descending metrics.

    Ties in both metrics always use the same relative order. For a tie in
    just one metric, sorting shared identifiers by decreasing (x+y) makes
    every such pair agree. Reversing that order makes all of them disagree.
    No independence assumption on individual pairs.
    """
    from itertools import combinations
    from math import comb, isfinite

    if len(ranks) < 2 or any(
        len(row) != 2 or any(type(v) not in (int, float) or not isfinite(v) for v in row)
        for row in ranks
    ):
        raise ValueError("DISCORDANCE_INPUT")
    n = comb(len(ranks), 2)
    fixed = one = both = 0
    for (a, b), (c, d) in combinations(ranks, 2):
        if a == c and b == d:
            both += 1
        elif a == c or b == d:
            one += 1
        else:
            fixed += int((a < c) != (b < d))
    return dict(denominator=n, low=fixed, high=fixed + one, common_ties=both)


def shadow(rows):
    """No alternative selection. Return potential P2 differences at a fixed review mode."""
    from statistics import pstdev

    if len(rows) < 3 or len({r["runner_id"] for r in rows}) != len(rows):
        raise ValueError("TIE_FIELD")
    scores = {r["runner_id"]: L.values(r) for r in rows}
    for r in rows:
        math_audit.independent(r)
    vals = list(scores.values())
    policy = L.POLICY
    upper = sorted((v["ZAI_PLACE"] for v in vals), reverse=True)[: (len(vals) + 1) // 2]
    scale = max(policy["dispersion_floor"], pstdev(upper))
    top = max(x["ZAI_WIN"] for x in vals)
    tie = [k for k, v in scores.items() if v["ZAI_WIN"] == top]
    anchored = {k: max(v["ZAI_PLACE"] for j, v in scores.items() if j != k) for k in tie}
    eligible = {
        k: v
        for k, v in scores.items()
        if v["ZAI_PLACE"] >= policy["role_quality_floor"]
        and sum(v[m] >= policy["support_floor"] for m in policy["support_groups"]["P2"]) >= 2
    }
    unstable = {}
    for mode, edge in policy["column_gap"]["P2"].items():
        unstable[mode] = sorted(
            [
                k
                for k, v in eligible.items()
                if len(
                    {max(0, (anchor - v["ZAI_PLACE"]) / scale) <= edge for anchor in anchored.values()}
                )
                > 1
            ]
        )
    disc = discordance_bounds([(v["ZAI_WIN"], v["T3I"]) for v in vals])

    def band(value):
        return sum(value >= F(str(edge)) for edge in policy["discordance_edges"])

    return dict(
        tied_heads=sorted(tie),
        p2_anchor_range=[min(anchored.values()), max(anchored.values())],
        sensitive_p2=unstable,
        discordance=disc,
        possible_discordance_band_change=(
            band(F(disc["low"], disc["denominator"])) != band(F(disc["high"], disc["denominator"]))
        ),
        authority=False,
    )
