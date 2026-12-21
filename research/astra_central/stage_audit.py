"""In-memory controls for record-only CAL-03 and CAL-06 diagnostics.

No date-only forward certification, eligibility, calibration, or live receipt.
Bounds quantify tie selection and unknown passing order, not success probabilities.
"""

from math import isfinite
import json
from analysis import jra_krs_stage as stage
from analysis import jra_krs_decision_value as decision
from krs_prediction_utility import evaluate_against_result


def valid(v, n):
    return type(v) in (int, float) and isfinite(v) and 1 <= v <= n


def passing(x, n):
    if not isinstance(x, (list, tuple)) or len(x) not in (2, 3, 4):
        return {}
    if not all(type(v) is int and valid(v, n) for v in x):
        return {}
    return stage.corner_actuals(x)


def checked_front(medians, actual, k=3):
    """Freeze candidates before seeing actuals. Allow all ties at the boundary."""
    if type(k) is not int or not 0 < k <= len(medians):
        return None
    if not all(valid(v, len(medians)) for v in medians.values()):
        return None
    threshold = sorted(medians.values())[k - 1]
    fixed = [i for i, v in medians.items() if v < threshold]
    tied = [i for i, v in medians.items() if v == threshold]
    need = k - len(fixed)

    def interval(ids):
        known = [actual.get(i) for i in ids if valid(actual.get(i), len(medians))]
        hits = sum(int(x <= k) for x in known)
        return hits, hits + len(ids) - len(known)

    a, b = interval(fixed)
    c, d = interval(tied)
    low = a + max(0, c - (len(tied) - need))
    high = b + min(need, d)
    return dict(
        lower=low / k,
        upper=high / k,
        at_boundary=len(tied),
        take=need,
        known=sum(valid(actual.get(i), len(medians)) for i in medians),
    )


def index_rows(rows, n):
    index = {r.get("horse_no"): r for r in rows}
    if len(index) != len(rows) or len(rows) > n or any(type(i) is not int or i <= 0 for i in index):
        raise ValueError("AMBIGUOUS_IDS")
    return index


def audit(final, hist, corner="4角"):
    if corner not in stage.CORNERS:
        raise ValueError("UNKNOWN_CORNER")
    n = hist["race"]["field_size"]
    if type(n) is not int or n < 3:
        raise ValueError("INVALID_FIELD")
    predictions = index_rows(final["krs_prediction_utility"]["summary"], n)
    observed = index_rows(hist["runners"], n)
    if len(predictions) != n or not set(observed) <= set(predictions):
        raise ValueError("FIELD_MISMATCH")
    actual = {}
    medians = {}
    covered = available = invalid = 0
    for i, p in predictions.items():
        row = observed.get(i, {})
        if type(row.get("finish")) is int and valid(row["finish"], n):
            actual[i] = passing(row.get("passing"), n).get(corner)
        q = p.get("positions", {}).get(corner) or {}
        medians[i] = q.get("median")
        a, b = q.get("p25"), q.get("p75")
        if not valid(medians[i], n):
            invalid += 1
            continue
        if a is None or b is None:
            continue
        if not (valid(a, n) and valid(b, n) and a <= medians[i] <= b):
            invalid += 1
            continue
        if actual.get(i) is not None:
            available += 1
            covered += int(a <= actual[i] <= b)
    return dict(
        checked_front=checked_front(medians, actual),
        eligible_intervals=available,
        covered=covered,
        invalid=invalid,
        coverage=covered / available if available else None,
    )


def reference():
    final = dict(
        krs_prediction_utility=dict(
            summary=[
                dict(horse_no=i, positions={"4角": dict(median=i, p25=i, p75=i)}) for i in range(1, 7)
            ]
        )
    )
    hist = dict(
        race=dict(field_size=6),
        runners=[dict(horse_no=i, finish=i, passing=[i, i]) for i in range(1, 7)],
    )
    return final, hist


def trial(scenario):
    final, hist = reference()
    summary = final["krs_prediction_utility"]["summary"]
    if scenario in ("partial", "absent"):
        for s in summary[3 if scenario == "partial" else 0 :]:
            s["positions"]["4角"] = dict(median=s["horse_no"])
    elif scenario in ("tied", "reversed"):
        for s in summary:
            s["positions"]["4角"] = dict(median=3.5, p25=1, p75=6)
        if scenario == "reversed":
            summary.reverse()
    elif scenario == "one":
        for row in hist["runners"]:
            row["passing"] = row["passing"][:1]
    elif scenario == "lead_missing":
        hist["runners"][0]["passing"] = []
    elif scenario != "complete":
        raise ValueError("INVALID_SCENARIO")
    baseline = stage.aggregate([dict(field=6, pairs=stage.race_pairs(final, hist))])["4角"]
    return dict(existing=baseline, independent=audit(final, hist))


def checked_pairs(record, field):
    """CAL-06 needs an observed rank on both sides for a same-k comparison."""
    rows = record["incremental_utility"]["rank_comparison"]
    if len(rows) != 3 or {v.get("role") for v in rows} != {"W", "P2", "P3"}:
        raise ValueError("ROLE_SCOPE")
    if len({r.get("horse") for r in rows}) != 3:
        raise ValueError("HORSE_SCOPE")
    out = {}
    for row in rows:
        k, a, b = (row.get(x) for x in ("frozen_k", "static_rank", "krs_rank"))
        key = row["role"]
        if not all(type(x) is int and valid(x, field) for x in (k, a, b)):
            out[key] = None
            continue
        if row.get("krs_role_zone_hit") is not (b <= k):
            raise ValueError("ZONE_DIVERGENCE")
        out[key] = dict(static_hit=a <= k, krs_hit=b <= k)
    return out


def missing_rank():
    util = dict(
        summary=[dict(horse_no=i, ranks={"SSR-W": i, "SSR-P2": i, "SSR-P3": i}) for i in range(1, 7)],
        snapshot=dict(role_zones=dict(W=1, P2=2, P3=3)),
    )
    del util["summary"][1]["ranks"]["SSR-P2"]
    final = dict(krs_prediction_utility=util)
    incremental = evaluate_against_result(util, [1, 2, 3], static_ranking=[1, 2, 3, 4, 5, 6])
    record = dict(race_id="KM-JRA-NKY-20990101-R11", incremental_utility=incremental)
    assert incremental["rank_comparison"][1]["krs_missing"]
    base = decision.aggregate([decision.race_row(record, final)])
    return dict(existing=base["same_budget_topk"], independent=checked_pairs(record, 6))


def run():
    return dict(
        cal03={
            k: trial(k)
            for k in ("complete", "partial", "absent", "tied", "reversed", "one", "lead_missing")
        },
        cal06=missing_rank(),
        real_measurements=False,
        production_effect="NONE",
    )


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, sort_keys=True, indent=2))
