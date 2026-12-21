"""Exact (integer) re-check of the JRA research / adoption verdicts, recorded BESIDE the published verdict.

Drive reading 2026-12-21 (Astra 6.3 HQ3_JRA_CP016/CP017, GitHub #811 and #766):
the published judgments divide three-rank sums by 3 (and round PFS to 0.01) before comparing with
0 / -2pt / +0.3 rank / -10pt.  At an exact boundary the float error (about 2.2e-16) or the rounding
can flip KEEP <-> ROLLBACK_DUE or CONTINUE <-> PROMOTION/REJECTED.  The registered conditions are
not changed here.  This module recomputes the same rule with integers:

  * each paired difference of two "mean of three ranks" is an exact multiple of 1/3, so it is kept as
    the integer difference of the rank sums;
  * the bootstrap uses the same seed, the same number of draws and the same retained order statistics,
    and because random.choice only depends on the list length, it draws exactly the same races;
  * the W-width PFS rule (excl. max payout, >= 10 points lower) is compared with integer yen cross
    products, inclusive as registered.

Record only: callers store the result under "exact_check" and never change their own verdict here.
Whether the exact verdict replaces the published one is a separate reviewed change.
"""
from __future__ import annotations

import random

TOL = 1e-9


def rank_units(diffs: list) -> list | None:
    """Paired differences of three-rank means -> integer rank-sum differences, or None if not of that form."""
    out = []
    for d in diffs:
        v = round(d * 3)
        if abs(d * 3 - v) > TOL:
            return None
        out.append(int(v))
    return out


def boot_sum_bounds(units: list, seed: int, n_boot: int = 2000, lo: int = 50, hi: int = 1949):
    """Integer resampled sums at the same order statistics as the published float bootstrap."""
    if not units:
        return None
    rnd = random.Random(seed)
    n = len(units)
    sums = sorted(sum(rnd.choice(units) for _ in range(n)) for _ in range(n_boot))
    return [sums[lo], sums[hi]]


def rank_interval(diffs: list, seed: int, n_boot: int = 2000, lo: int = 50, hi: int = 1949) -> dict | None:
    """Exact sign of the interval ends (integer) plus the display value (sum / 3n)."""
    units = rank_units(diffs)
    if units is None or not units:
        return None
    b = boot_sum_bounds(units, seed, n_boot, lo, hi)
    n = len(units)
    return {"races": n, "rank_sum_diff_total": sum(units), "bound_sums": b,
            "ci95": [b[0] / (3 * n), b[1] / (3 * n)],
            "lower_gt_0": b[0] > 0, "upper_lt_0": b[1] < 0}


def monitor_rank_check(diffs: list, published: str, min_races: int = 30) -> dict:
    """jra_auto_adoption_monitor.verdict (seed 20261129, indices 50 / 1949) with integers."""
    r = rank_interval(diffs, 20261129)
    if r is None:
        return {"verdict": "NOT_COMPUTABLE", "published_verdict": published, "agrees": None}
    v = "MONITORING" if r["races"] < min_races else ("ROLLBACK_DUE" if r["lower_gt_0"] else "KEEP")
    return {**r, "verdict": v, "published_verdict": published, "agrees": v == published}


def w_pfs_due(rows: list) -> bool | None:
    """adopted PFS(excl. max payout) <= shadow PFS(excl. max payout) - 10 points, in integer yen."""
    def amt(side):
        pays = [int(r[side + "_payout"]) for r in rows]
        return sum(pays) - max(pays, default=0), sum(int(r[side + "_investment"]) for r in rows)
    a, i = amt("adopted")
    s, j = amt("shadow")
    if i <= 0 or j <= 0:
        return None
    # a/i*100 <= s/j*100 - 10  <=>  100*a*j <= 100*s*i - 10*i*j
    return 100 * (s * i - a * j) >= 10 * i * j


def w_width_check(rows: list, published: str, min_races: int = 30) -> dict:
    """jra_auto_adoption_monitor.w_width_verdict with integer yen (net diff CI is already integer)."""
    diffs = [int((r["adopted_payout"] - r["adopted_investment"]) - (r["shadow_payout"] - r["shadow_investment"]))
             for r in rows]
    b = boot_sum_bounds(diffs, 20261129) if diffs else None
    due = w_pfs_due(rows) if rows else None
    if len(rows) < min_races:
        v = "MONITORING"
    elif (b and b[1] < 0) or due:
        v = "ROLLBACK_DUE"
    else:
        v = "KEEP"
    return {"races": len(rows), "net_diff_bound_sums_yen": b, "pfs_10pt_due_exact": due,
            "verdict": v, "published_verdict": published, "agrees": v == published}


def zaiw_v12_check(rows: list, published: str) -> dict:
    """jra_zaiw_rebase_v12.judge (seed 1115) with integers; conditions as registered, unchanged."""
    diff = [r["challenger"]["top3_mean_rank"] - r["champion_v1_2"]["top3_mean_rank"] for r in rows]
    r = rank_interval(diff, 1115)
    if r is None:
        return {"verdict": "NOT_COMPUTABLE", "published_verdict": published, "agrees": None}
    n = len(rows)
    wins = sum(int(bool(x["challenger"]["winner_in_top3"])) - int(bool(x["champion_v1_2"]["winner_in_top3"]))
               for x in rows)
    strata = {}
    for x in rows:
        strata.setdefault(x.get("surface") or "UNKNOWN", []).append(
            x["challenger"]["top3_mean_rank"] - x["champion_v1_2"]["top3_mean_rank"])
    worse = []
    for k, v in strata.items():
        u = rank_units(v)
        # mean > 0.3 rank  <=>  sum(units) / (3 m) > 3/10  <=>  10 * sum(units) > 9 m
        if u is not None and len(u) >= 30 and 10 * sum(u) > 9 * len(u):
            worse.append(k)
    conds = {"races_ge_100": n >= 100, "ci_upper_lt_0": r["upper_lt_0"],
             "winner_in_top3_not_worse_2pt": 100 * wins >= -2 * n, "no_surface_ge30_worse_0_3": not worse}
    if n >= 30 and r["lower_gt_0"]:
        v = "REJECTED_DEGRADATION"
    elif all(conds.values()):
        v = "PROMOTION_ELIGIBLE_VS_V1_2"
    else:
        v = "CONTINUE"
    return {**r, "winner_in_top3_count_diff": wins, "conditions": conds, "verdict": v,
            "published_verdict": published, "agrees": v == published}


def research_forward_check(diffs: list, published_status: str) -> dict:
    """jra_index_research.evaluate_forward (seed 3): REJECTED if n>=30 and lower>0, PROMOTION_ELIGIBLE if
    n>=100 and upper<0.  Only the boundary sign is reported; the published status is not touched."""
    r = rank_interval(diffs, 3)
    if r is None:
        return {"verdict": "NOT_COMPUTABLE", "published_status": published_status}
    n = r["races"]
    hint = ("REJECTED" if n >= 30 and r["lower_gt_0"] else
            "PROMOTION_ELIGIBLE" if n >= 100 and r["upper_lt_0"] else "NO_CHANGE")
    return {**r, "verdict": hint, "published_status": published_status}
