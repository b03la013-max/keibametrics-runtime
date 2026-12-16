"""Exact-decimal comparisons of registered AKI bands, offline only."""

from fractions import Fraction
from math import isfinite
import json
import lab as L
import flow
import bridge


def ratio(x):
    if type(x) not in (float, int) or not isfinite(x) or x <= 0:
        raise ValueError("BAD_ODDS")
    return Fraction(str(x))


def exact_band(first, last, edges):
    """Use after R56 has validated authority, times, identity and the field."""
    if not first or set(first) != set(last):
        raise ValueError("FIELD_MISMATCH")
    low, high = map(ratio, edges)
    if not low < high:
        raise ValueError("BAD_EDGES")
    change = max(abs(ratio(last[k]) / ratio(first[k]) - 1) for k in first)
    return "LOW" if change < low else "MID" if change < high else "HIGH"


def external(first, last, edges):
    if not first.get("going") or not last.get("going"):
        raise ValueError("UNKNOWN_GOING")
    band = exact_band(first["win_odds"], last["win_odds"], edges)
    return "HIGH" if first["going"] != last["going"] else band


def run_case(initial, final):
    b = flow.sample()
    del b["records"]["WE"]
    b["records"]["O1"] = flow.f.ent(
        [flow.f.o1(t, {1: x, 2: 15, 3: 20}) for t, x in (("01011430", initial), ("01011445", final))]
    )
    i, e, r = bridge.prepare(b)
    q = bridge.handoff(i, e, r)
    source = e["artifact"]
    first, last = source["aki_external_observations"]
    fact = L.compile_features(q, source, L.POLICY)["aki_evidence_features"]["external_state"]
    calc = q["static_prediction"]["aki_jra_v21"]
    old = calc["axes"]["external_change"]
    new = external(first, last, L.POLICY["external_change_edges"])
    return dict(
        start=initial,
        end=final,
        first_stored=first["win_odds"]["1"],
        last_stored=last["win_odds"]["1"],
        binary_change=fact["source_fact"]["max_odds_relative_change"],
        registered=fact["category"],
        exact_decimal=new,
        external_change=old,
        AKI_total=calc["total"],
        solid=calc["axes"]["solid_finish_correction"],
        columns=q["aki_column_selection"]["columns"],
    )


def sweep():
    # 1.0 .. 999.9 are artificial decimal-grid values for arithmetic only.
    edges = L.POLICY["external_change_edges"]
    assert edges == [0.1, 0.3]
    results = {}
    for pct in (-30, -10, 10, 30):
        count = bad = 0
        for tick in range(10, 10000):
            new, remainder = divmod(tick * (100 + pct), 100)
            if remainder or new < 10 or new > 9999:
                continue
            a, b = tick / 10, new / 10
            delta = abs(b / a - 1)
            old = "LOW" if delta < edges[0] else "MID" if delta < edges[1] else "HIGH"
            correct = "MID" if abs(pct) == 10 else "HIGH"
            assert exact_band({"1": a}, {"1": b}, edges) == correct
            count += 1
            bad += int(old != correct)
        results[str(pct)] = dict(pairs=count, binary_mismatches=bad)
    return results


def tie(reduced_quality):
    rng = L.random.Random(7)
    rows = [L.runner(i, rng, constant="STRONG" if i in (2, 10) else "POSITIVE") for i in range(1, 11)]
    for name in (
        "official_recent_quality",
        "same_course_distance_quality",
        "training_comments_quality",
        "bodyweight_history_quality",
    ):
        rows[reduced_quality - 1]["evidence_features"][name] = L.feature(name, "VERY_WEAK")
    source = L.synthetic_source([str(i) for i in range(1, 11)])
    q = L.static(L.full(rows), source)
    facts = L.compile_features(q, source, L.POLICY)["aki_evidence_features"]
    req = L.apply_authorized_v21(q, source, L.AUTH, root=L.ROOT)
    return dict(
        reduced_quality=reduced_quality,
        static_top=q["static_prediction"]["ranking"][:2],
        tied_scores=[L.values(q["runners"][i - 1])["ZAI_WIN"] for i in (2, 10)],
        compiler_axis=facts["axis_reliability"]["source_fact"]["axis"],
        ASI=req["official_aki_package"]["components"]["ASI"]["value"],
        triggers=req["aki_column_selection"]["triggers"],
    )


def run():
    return dict(
        cases=[run_case(10, x) for x in (7, 9, 10, 11, 13)],
        boundary_grid=sweep(),
        ties=[tie(i) for i in (2, 10)],
    )


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
