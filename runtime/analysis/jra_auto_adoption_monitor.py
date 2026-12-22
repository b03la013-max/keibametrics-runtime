"""Post-adoption monitor and automatic-rollback verdict for JRA auto adoptions.

Owner 2026-11-28 23:3x「本番への採用も自動」: a candidate that meets its pre-registered
promotion rule is adopted as a NEW version (profiles/KM_JRA_AUTO_ADOPTION_LEDGER.json);
after adoption it is watched against the previous version recomputed on the same
races (a shadow), and it is rolled back when, on >= 30 forward races,

  * the pre-registered primary (paired top3 mean rank, new - previous; lower = better)
    is worse with its 95% bootstrap interval entirely above 0, or
  * the max-payout-excluded recovery rate is >= 10 points below the previous version
    (only when both arms have frozen tickets; a weights-only shadow has none, so this
    rule is reported as NOT_COMPUTABLE rather than assumed to pass).

evaluate : write runtime/jra_auto_adoption/monitor.json (verdict per ACTIVE entry).
           Reads signed FINALs (frozen pre-race base values) and official results only.
           Never edits FINALs, results or the ledger; rollback itself is a reviewed PR.
"""
from __future__ import annotations

import argparse
import glob
import json
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))
import jra_index_provenance_builder as B  # noqa: E402
sys.path.insert(0, str(ROOT / "runtime/analysis"))
import jra_exact_verdict as X  # noqa: E402  (record-only integer re-check, #811 / #766)

LEDGER = "profiles/KM_JRA_AUTO_ADOPTION_LEDGER.json"
OUT = "runtime/jra_auto_adoption/monitor.json"
MIN_RACES = 30


def _j(p: Path):
    try:
        return json.loads(p.read_text())
    except (OSError, ValueError):
        return None


def _rank(scores: dict) -> dict:
    order = sorted(scores, key=lambda k: (-scores[k], int(k)))
    return {h: i + 1 for i, h in enumerate(order)}


def _ci(diffs: list, n_boot: int = 2000, seed: int = 20261129):
    if not diffs:
        return None
    rnd = random.Random(seed)
    n = len(diffs)
    means = sorted(sum(rnd.choice(diffs) for _ in range(n)) / n for _ in range(n_boot))
    return [means[int(0.025 * n_boot)], means[int(0.975 * n_boot) - 1]]


def race_rows(root: Path, entry: dict) -> list:
    eff = entry["effective_from_race_date"]
    new_w, old_w = entry["new_weights"], entry["previous_weights"]
    rows = []
    for f in sorted(glob.glob(str(root / "runtime/final_artifacts/KM-JRA-*-R*.json"))):
        m = re.search(r"-(\d{8})-R\d{2}", f)
        if not m or m.group(1) < eff:
            continue
        fin = _j(Path(f))
        rid = (fin or {}).get("race_id")
        res = _j(root / f"runtime/results/{rid}.json") if rid else None
        orr = (res or {}).get("official_result") or {}
        top3 = [str(x) for x in (orr.get("top3") or (orr.get("finish_order") or [])[:3])]
        try:
            runners = fin["final_prediction_package"]["index_provenance_replay"]["runners"]
        except (KeyError, TypeError):
            continue
        if len(top3) < 3:
            continue
        vals = {k: r["base_final_values"] for k, r in runners.items()}
        if any(t not in vals for t in top3):
            continue
        rn = _rank({k: B._weighted_left_sum(v, new_w) for k, v in vals.items()})
        ro = _rank({k: B._weighted_left_sum(v, old_w) for k, v in vals.items()})
        rows.append({"race_id": rid,
                     "new_top3_mean_rank": sum(rn[t] for t in top3) / 3,
                     "previous_top3_mean_rank": sum(ro[t] for t in top3) / 3,
                     "new_winner_in_top3": rn[top3[0]] <= 3, "previous_winner_in_top3": ro[top3[0]] <= 3})
    return rows


def verdict(entry: dict, rows: list) -> dict:
    diffs = [r["new_top3_mean_rank"] - r["previous_top3_mean_rank"] for r in rows]
    ci = _ci(diffs)
    out = {"adoption_id": entry["adoption_id"], "races": len(rows),
           "paired_diff_mean": (sum(diffs) / len(diffs)) if diffs else None, "ci95": ci,
           "winner_in_top3_new": sum(r["new_winner_in_top3"] for r in rows),
           "winner_in_top3_previous": sum(r["previous_winner_in_top3"] for r in rows),
           "pfs_excl_top1_rule": "NOT_COMPUTABLE (weights-only shadow has no frozen tickets)"}
    if len(rows) < MIN_RACES:
        out["verdict"] = "MONITORING"
    elif ci and ci[0] > 0:
        out["verdict"] = "ROLLBACK_DUE"
    else:
        out["verdict"] = "KEEP"
    out["exact_check"] = X.monitor_rank_check(diffs, out["verdict"], MIN_RACES)  # record only
    return out


W_WIDTH_KIND = "ROLE_FORMATION_W_WIDTH"


def w_width_rows(root: Path, entry: dict) -> list:
    """Owner 2026-12-07 decision 1: adopted W width vs the old method recorded in the same FINAL.

    Only races where the widening was APPLIED differ; the old-method tickets are the shadow stored in
    final_prediction_package.w_width_adoption.baseline_tickets. Both are settled by the Production
    settle_final at the official payouts (signed FINAL and official result are never edited)."""
    import copy
    sys.path.insert(0, str(ROOT / "runtime/jra_source_runtime"))
    from jra_production_postresult import settle_final
    eff = entry["effective_from_race_date"]
    rows = []
    for f in sorted(glob.glob(str(root / "runtime/final_artifacts/KM-JRA-*-R*.json"))):
        m = re.search(r"-(\d{8})-R\d{2}", f)
        if not m or m.group(1) < eff:
            continue
        fin = _j(Path(f)) or {}
        rec = (fin.get("final_prediction_package") or {}).get("w_width_adoption") or {}
        if rec.get("status") != "APPLIED" or not (fin.get("final_ticket") or {}).get("tickets"):
            continue
        res = _j(root / f"runtime/results/{fin.get('race_id')}.json")
        official = (res or {}).get("official_result")
        if not official:
            continue
        try:
            adopted = settle_final(fin, official)
            shadow_final = copy.deepcopy(fin)
            shadow_final["final_ticket"] = {**shadow_final["final_ticket"],
                                            "tickets": copy.deepcopy(rec["baseline_tickets"]),
                                            "total_investment": rec["baseline_required_capital"]}
            shadow = settle_final(shadow_final, official)
        except (KeyError, TypeError, ValueError):
            continue
        inv = lambda s: s.get("effective_investment", s.get("total_investment", 0)) or 0
        rows.append({"race_id": fin.get("race_id"),
                     "adopted_investment": inv(adopted), "adopted_payout": adopted.get("total_payout", 0) or 0,
                     "shadow_investment": inv(shadow), "shadow_payout": shadow.get("total_payout", 0) or 0})
    return rows


def _pfs_excl_max(rows, side):
    inv = sum(r[side + "_investment"] for r in rows)
    pays = sorted(r[side + "_payout"] for r in rows)
    return round((sum(pays) - pays[-1]) / inv * 100, 2) if inv and pays else None


def w_width_verdict(entry: dict, rows: list) -> dict:
    diffs = [(r["adopted_payout"] - r["adopted_investment"]) - (r["shadow_payout"] - r["shadow_investment"])
             for r in rows]
    ci = _ci(diffs)
    a_pfs, s_pfs = _pfs_excl_max(rows, "adopted"), _pfs_excl_max(rows, "shadow")
    out = {"adoption_id": entry["adoption_id"], "kind": W_WIDTH_KIND, "races": len(rows),
           "paired_net_diff_mean_yen": (sum(diffs) / len(diffs)) if diffs else None, "ci95": ci,
           "adopted_pfs_excl_max_payout": a_pfs, "shadow_pfs_excl_max_payout": s_pfs,
           "adopted_net_yen": sum(r["adopted_payout"] - r["adopted_investment"] for r in rows),
           "shadow_net_yen": sum(r["shadow_payout"] - r["shadow_investment"] for r in rows)}
    if len(rows) < MIN_RACES:
        out["verdict"] = "MONITORING"
    elif (ci and ci[1] < 0) or (a_pfs is not None and s_pfs is not None and a_pfs <= s_pfs - 10):
        out["verdict"] = "ROLLBACK_DUE"
    else:
        out["verdict"] = "KEEP"
    out["exact_check"] = X.w_width_check(rows, out["verdict"], MIN_RACES)  # record only
    return out


KCP_KIND = "KRS_CALIBRATION_DISPLAY"


def kcp_verdict(root: Path, entry: dict) -> dict:
    """KCP-C2-v1 (display-only calibration of SSR-W): C2 vs B1 win log loss on races >= effective date.

    Rollback when >= 30 races and the paired 95% CI lower bound > 0 (C2 worse than SSR-W as published)."""
    sys.path.insert(0, str(ROOT / "runtime/analysis"))
    import jra_krs_calibration as K
    eff = entry["effective_from_race_date"]
    rows = [r for r in K.races(since=eff) if K.engine_ok(r)] if root == ROOT else []
    if entry.get("kcp_arm") == "KCP-C3":  # ADOPT-20261222-KCPC3-01: 100R, CI lower > 0 or ECE worse
        return dict(K.c3_adoption_check(rows), kind=KCP_KIND)
    d = K.paired_logloss_diff(rows, "KCP-C2", "KCP-B1")
    out = {"adoption_id": entry["adoption_id"], "kind": KCP_KIND, "races": len(rows),
           "paired_logloss_C2_minus_B1": d}
    if len(rows) < MIN_RACES:
        out["verdict"] = "MONITORING"
    elif d.get("ci95") and d["ci95"][0] > 0:
        out["verdict"] = "ROLLBACK_DUE"
    else:
        out["verdict"] = "KEEP"
    return out


def evaluate(root: Path = ROOT) -> dict:
    ledger = _j(root / LEDGER) or {"entries": []}
    res = {"profile": "KM-JRA-AUTO-ADOPTION-MONITOR-v1", "min_races": MIN_RACES, "entries": []}
    for e in ledger.get("entries", []):
        if e.get("status") != "ACTIVE":
            continue
        if e.get("kind") == W_WIDTH_KIND:
            res["entries"].append(w_width_verdict(e, w_width_rows(root, e)))
            continue
        if e.get("kind") == KCP_KIND:
            res["entries"].append(kcp_verdict(root, e))
            continue
        res["entries"].append(verdict(e, race_rows(root, e)))
    out = root / OUT
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n")
    return res


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("evaluate")
    a = ap.parse_args()
    if a.cmd == "evaluate":
        print(json.dumps(evaluate(), ensure_ascii=False))


if __name__ == "__main__":
    main()
