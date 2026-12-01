"""KCP-JRA CAL-03 Stage check (中央版) - record only, production effect NONE.

Compares the KRS predicted corner positions frozen in the signed FINAL
(krs_prediction_utility.summary[].positions["1角"/"3角"/"4角"].median) with the official per-runner
passing order (runtime/jra_results_history/<YYYY>/<YYYY-MM-DD>.json, runners[].passing).

Corner mapping (JRA publishes the passing order only for the corners it records, in course order):
  4角 = passing[-1], 3角 = passing[-2] (len >= 2), 1角 = passing[0] only when len == 4.
  Anything else (len 1, 1角 of a 2/3-corner race, missing passing, non-finishers) is UNKNOWN and dropped;
  nothing is imputed. Race laps and per-horse laps are not used here (per-horse laps are not published).

Metrics per corner: MAE of median vs actual position, per-race Spearman rank correlation (mean),
p25-p75 interval coverage, 先行維持率 = of the 3 runners with the lowest predicted median, the share whose
actual position at that corner is <= 3. Context baseline MAE_MID: every runner predicted at (N+1)/2.

  python runtime/analysis/jra_krs_stage.py         # writes runtime/jra_krs_calibration/stage_summary.json
"""
from __future__ import annotations

import glob
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "runtime/jra_krs_calibration"
PROFILE = "KM-JRA-KCP-CAL03-STAGE-v1"
FORWARD_FROM = "20261128"
CORNERS = ("1角", "3角", "4角")


def corner_actuals(passing) -> dict:
    p = [x for x in (passing or []) if isinstance(x, int)]
    if len(p) != len(passing or []) or not p:
        return {}
    out = {"4角": p[-1]}
    if len(p) >= 2:
        out["3角"] = p[-2]
    if len(p) == 4:
        out["1角"] = p[0]
    return out


def _rank(v: list[float]) -> list[float]:
    order = sorted(range(len(v)), key=lambda i: v[i])
    r = [0.0] * len(v)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def spearman(a: list[float], b: list[float]):
    if len(a) < 3:
        return None
    ra, rb = _rank(a), _rank(b)
    ma, mb = sum(ra) / len(ra), sum(rb) / len(rb)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    den = (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** 0.5
    return num / den if den else None


def history_index() -> dict:
    idx = {}
    for p in glob.glob(str(ROOT / "runtime/jra_results_history/*/*.json")):
        try:
            d = json.loads(Path(p).read_text())
        except (OSError, ValueError):
            continue
        for r in d.get("races") or []:
            idx[r.get("race_id")] = r
    return idx


def race_pairs(final: dict, hist: dict) -> dict:
    """{corner: [(pred_median, p25, p75, actual), ...]} for one race."""
    summ = (final.get("krs_prediction_utility") or {}).get("summary") or []
    act = {}
    for x in hist.get("runners") or []:
        if isinstance(x.get("finish"), int):
            act[str(x.get("horse_no"))] = corner_actuals(x.get("passing"))
    out = {c: [] for c in CORNERS}
    for s in summ:
        a = act.get(str(s.get("horse_no"))) or {}
        pos = s.get("positions") or {}
        for c in CORNERS:
            q = pos.get(c) or {}
            if c in a and isinstance(q.get("median"), (int, float)):
                out[c].append((float(q["median"]), q.get("p25"), q.get("p75"), a[c]))
    return out


def aggregate(per_race: list[dict]) -> dict:
    res = {}
    for c in CORNERS:
        n = ae = mid_ae = cov = 0.0
        rhos, keep = [], [0, 0]
        races = 0
        for r in per_race:
            pts = r["pairs"][c]
            if len(pts) < 3:
                continue
            races += 1
            m = r["field"]
            for med, p25, p75, a in pts:
                n += 1
                ae += abs(med - a)
                mid_ae += abs((m + 1) / 2 - a)
                if isinstance(p25, (int, float)) and isinstance(p75, (int, float)) and p25 <= a <= p75:
                    cov += 1
            rho = spearman([p[0] for p in pts], [p[3] for p in pts])
            if rho is not None:
                rhos.append(rho)
            front = sorted(pts, key=lambda p: p[0])[:3]
            keep[0] += sum(1 for p in front if p[3] <= 3)
            keep[1] += len(front)
        res[c] = {"races": races, "runners": int(n),
                  "mae": round(ae / n, 3) if n else "UNKNOWN",
                  "mae_mid_baseline": round(mid_ae / n, 3) if n else "UNKNOWN",
                  "spearman_mean": round(sum(rhos) / len(rhos), 3) if rhos else "UNKNOWN",
                  "iqr_coverage": round(cov / n, 3) if n else "UNKNOWN",
                  "front3_keep_rate": round(keep[0] / keep[1], 3) if keep[1] else "UNKNOWN"}
    return res


def build() -> dict:
    hist = history_index()
    per_race, no_hist = [], []
    for p in sorted(glob.glob(str(ROOT / "runtime/final_artifacts/KM-JRA-*.json"))):
        rid = Path(p).stem
        m = re.search(r"-(\d{8})-R\d+$", rid)
        if not m:
            continue
        h = hist.get(rid)
        if not h:
            no_hist.append(rid)
            continue
        try:
            final = json.loads(Path(p).read_text())
        except (OSError, ValueError):
            continue
        rec = ((final.get("krs_run_receipt") or {}).get("receipt") or {})
        per_race.append({"race_id": rid, "date": m.group(1),
                         "surface": (h.get("race") or {}).get("going_surface") or "UNKNOWN",
                         "field": (h.get("race") or {}).get("field_size") or len(h.get("runners") or []),
                         "engine": f"{rec.get('engine_version')}|{rec.get('parameter_map_version')}",
                         "pairs": race_pairs(final, h)})
    per_race = [r for r in per_race if any(r["pairs"][c] for c in CORNERS)]
    out = {"profile": PROFILE, "production_effect": "NONE",
           "no_use": "record only; not read by Role, MEC, Capital, FINAL or Delivery",
           "races_with_stage": len(per_race), "finals_without_history": len(no_hist),
           "engines": sorted({r["engine"] for r in per_race}),
           "all": aggregate(per_race),
           "known_context_before_forward": aggregate([r for r in per_race if r["date"] < FORWARD_FROM]),
           "forward_from_20261128": aggregate([r for r in per_race if r["date"] >= FORWARD_FROM]),
           "by_surface": {s: aggregate([r for r in per_race if r["surface"] == s])
                          for s in sorted({r["surface"] for r in per_race})}}
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    out = build()
    (OUT / "stage_summary.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps({"races_with_stage": out["races_with_stage"], "all": out["all"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
