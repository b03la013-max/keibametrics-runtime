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
    return out


def evaluate(root: Path = ROOT) -> dict:
    ledger = _j(root / LEDGER) or {"entries": []}
    res = {"profile": "KM-JRA-AUTO-ADOPTION-MONITOR-v1", "min_races": MIN_RACES, "entries": []}
    for e in ledger.get("entries", []):
        if e.get("status") != "ACTIVE":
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
