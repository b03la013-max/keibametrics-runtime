"""KCP-JRA (KeibaMetrics KRS Calibration Program, 中央版) - CAL-05 probability calibration, record only.

Owner approval 2026-11-26 19:4x (「登録してよい（推奨）」, ChatGPT KCP v1.0 plan, 中央版 part).
Production effect NONE: SSR-W stays an uncalibrated frequency; nothing here is read by Role, MEC,
Capital, FINAL or Delivery, and no EV / Kelly use is allowed.

Inputs are only frozen pre-race artefacts: the signed FINAL (krs_prediction_utility.summary, SSR-W per
runner, KRS-Engine v1.1.0, parameter_map 0.1-provisional) and, after the race, the stored official
result. The transform of a frozen FINAL with a constant fixed here is itself fixed before the race, so
the forward ledger needs no separate freeze step: any FINAL of a race on or after FIRST_ELIGIBLE is
forward out-of-sample by construction.

Arms (KCP v1.0 numbering):
  KCP-B1  identity        SSR-W as published (already normalised to 1 per race)
  KCP-C2  temperature     p_i proportional to SSR-W_i ** (1/T), T = T_FIXED, fitted on the race days
                          before FIT_CUT (209 races) and never refitted inside the evaluation
  KCP-C3  T3 Platt        q_i = sigmoid(C3_A * logit(SSR-T3_i) + C3_B), per runner (3着内), fitted by grid on
                          race days 20261011..20261130 (408 races), registered 2026-12-01, forward from
                          C3_FIRST_ELIGIBLE; primary = paired per-race sum of binary log loss (C3 - T3 identity)
Baselines: UNIFORM (1/N).

  python runtime/analysis/jra_krs_calibration.py baseline      # known-result context report
  python runtime/analysis/jra_krs_calibration.py forward       # races >= FIRST_ELIGIBLE only
"""
from __future__ import annotations

import argparse
import glob
import hashlib
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "runtime/jra_krs_calibration"
PROFILE = "KM-JRA-KCP-CAL05-v1"
T_FIXED = 2.65
FIT_CUT = "20261108"          # fit used race days 20261011..20261107 (209 races)
FIRST_ELIGIBLE = "20261128"
EPS = 1e-6
C3_A = 0.45
C3_B = -0.56
C3_FIT_WINDOW = ("20261011", "20261130")
C3_FIRST_ELIGIBLE = "20261205"


def races(since: str = "00000000", until: str = "99999999") -> list[dict]:
    out = []
    for p in sorted(glob.glob(str(ROOT / "runtime/final_artifacts/KM-JRA-*.json"))):
        rid = Path(p).stem
        m = re.search(r"-(\d{8})-R\d+$", rid)
        if not m or not since <= m.group(1) < until:
            continue
        rp = ROOT / f"runtime/results/{rid}.json"
        if not rp.exists():
            continue
        try:
            final = json.loads(Path(p).read_text())
            res = json.loads(rp.read_text()).get("official_result") or {}
        except (OSError, ValueError):
            continue
        top3 = [str(x) for x in (res.get("top3") or [])]
        util = final.get("krs_prediction_utility") or {}
        summ = util.get("summary") or []
        w = {str(x["horse_no"]): float(x["SSR-W"]) for x in summ if "SSR-W" in x}
        t3 = {str(x["horse_no"]): float(x["SSR-T3"]) for x in summ if "SSR-T3" in x}
        if len(top3) < 1 or not w or top3[0] not in w:
            continue
        eng = util.get("engine") or {}
        rec = (final.get("krs_run_receipt") or {}).get("receipt") or {}
        out.append({"race_id": rid, "date": m.group(1), "venue": rid.split("-")[2], "ssr_w": w, "winner": top3[0],
                    "ssr_t3": t3, "top3": top3,
                    "engine_version": rec.get("engine_version"), "engine_sha256": rec.get("engine_sha256"),
                    "parameter_map_sha256": rec.get("parameter_map_sha256"),
                    "parameter_map_version": eng.get("parameter_map_version"),
                    "final_sha256": hashlib.sha256(Path(p).read_bytes()).hexdigest()})
    return out


def probs(w: dict, arm: str) -> dict:
    if arm == "UNIFORM":
        return {k: 1.0 / len(w) for k in w}
    t = 1.0 if arm == "KCP-B1" else T_FIXED
    z = {k: max(v, EPS) ** (1.0 / t) for k, v in w.items()}
    s = sum(z.values())
    return {k: v / s for k, v in z.items()}


def metrics(rows: list[dict], arm: str) -> dict:
    if not rows:
        return {"races": 0}
    brier = ll = 0.0
    n = 0
    bins = [[0, 0.0, 0.0] for _ in range(10)]
    for r in rows:
        p = probs(r["ssr_w"], arm)
        for k, v in p.items():
            y = 1.0 if k == r["winner"] else 0.0
            brier += (v - y) ** 2
            n += 1
            b = bins[min(9, int(v * 10))]
            b[0] += 1; b[1] += v; b[2] += y
        ll += -math.log(max(p[r["winner"]], EPS))
    return {"races": len(rows), "brier": round(brier / n, 5), "logloss_per_race": round(ll / len(rows), 4),
            "ece": round(sum(abs(b[1] - b[2]) for b in bins) / n, 4),
            "reliability": [{"bin": f"{i/10:.1f}", "n": b[0], "mean_p": round(b[1] / b[0], 3),
                             "win_rate": round(b[2] / b[0], 3)} for i, b in enumerate(bins) if b[0]]}


def paired_logloss_diff(rows: list[dict], a: str, b: str) -> dict:
    d = [-math.log(max(probs(r["ssr_w"], a)[r["winner"]], EPS)) + math.log(max(probs(r["ssr_w"], b)[r["winner"]], EPS))
         for r in rows]
    if len(d) < 2:
        return {"races": len(d)}
    mean = sum(d) / len(d)
    sd = (sum((x - mean) ** 2 for x in d) / (len(d) - 1)) ** 0.5
    return {"races": len(d), "mean": round(mean, 4), "ci95": [round(mean - 1.96 * sd / len(d) ** 0.5, 4),
                                                              round(mean + 1.96 * sd / len(d) ** 0.5, 4)]}


def t3_probs(t3: dict, arm: str) -> dict:
    if arm == "T3-IDENTITY":
        return {k: min(max(v, EPS), 1 - EPS) for k, v in t3.items()}
    out = {}
    for k, v in t3.items():
        v = min(max(v, 1e-4), 1 - 1e-4)
        q = 1.0 / (1.0 + math.exp(-(C3_A * math.log(v / (1 - v)) + C3_B)))
        out[k] = min(max(q, EPS), 1 - EPS)
    return out


def t3_rows(rows: list[dict]) -> list[dict]:
    return [r for r in rows if len(r.get("top3") or []) >= 3 and r.get("ssr_t3")
            and all(h in r["ssr_t3"] for h in r["top3"][:3])]


def t3_race_ll(r: dict, arm: str) -> float:
    y = set(r["top3"][:3])
    return sum(-math.log(q if k in y else 1 - q) for k, q in t3_probs(r["ssr_t3"], arm).items())


def t3_report(rows: list[dict]) -> dict:
    rows = t3_rows(rows)
    out = {"arm": "KCP-C3", "a": C3_A, "b": C3_B, "fit_window": list(C3_FIT_WINDOW),
           "first_eligible": C3_FIRST_ELIGIBLE, "races": len(rows)}
    if not rows:
        return out
    for arm in ("T3-IDENTITY", "KCP-C3"):
        n = br = 0.0
        bins = [[0, 0.0, 0.0] for _ in range(10)]
        for r in rows:
            y = set(r["top3"][:3])
            for k, q in t3_probs(r["ssr_t3"], arm).items():
                t = 1.0 if k in y else 0.0
                br += (q - t) ** 2; n += 1
                b = bins[min(9, int(q * 10))]; b[0] += 1; b[1] += q; b[2] += t
        out[arm] = {"logloss_per_race": round(sum(t3_race_ll(r, arm) for r in rows) / len(rows), 4),
                    "brier": round(br / n, 5), "ece": round(sum(abs(b[1] - b[2]) for b in bins) / n, 4)}
    d = [t3_race_ll(r, "KCP-C3") - t3_race_ll(r, "T3-IDENTITY") for r in rows]
    if len(d) >= 2:
        mean = sum(d) / len(d)
        sd = (sum((x - mean) ** 2 for x in d) / (len(d) - 1)) ** 0.5
        h = 1.96 * sd / len(d) ** 0.5
        out["paired_logloss_C3_minus_T3identity"] = {"races": len(d), "mean": round(mean, 4),
                                                     "ci95": [round(mean - h, 4), round(mean + h, 4)]}
    return out


REGISTERED_ENGINE = ("KRS-Engine v1.1.0", "9929df994aa7964173edef9af7e9a705628ce377babf22df3af4e280fc275421",
                     "75cc9d0e8b15de0e95bbfd76d9ed4425fa6b9076d022d1a9c6b5bc812fa3dedc")


def engine_ok(r: dict) -> bool:
    """Missing receipt fields are tolerated (older artefacts); a present, different value excludes the race."""
    got = (r.get("engine_version"), r.get("engine_sha256"), r.get("parameter_map_sha256"))
    return all(g is None or g == e for g, e in zip(got, REGISTERED_ENGINE)) and \
        r.get("parameter_map_version") in (None, "0.1-provisional")


def report(rows: list[dict], kind: str) -> dict:
    arms = ["KCP-B1", "KCP-C2", "UNIFORM"]
    return {"profile": PROFILE, "kind": kind, "production_effect": "NONE", "t_fixed": T_FIXED, "fit_cut": FIT_CUT,
            "first_eligible": FIRST_ELIGIBLE, "races": len(rows),
            "parameter_map_versions": sorted({str(r["parameter_map_version"]) for r in rows}),
            "arms": {a: metrics(rows, a) for a in arms},
            "paired_logloss_C2_minus_B1": paired_logloss_diff(rows, "KCP-C2", "KCP-B1"),
            "races_list": [{"race_id": r["race_id"], "final_sha256": r["final_sha256"]} for r in rows]}


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("baseline")
    sub.add_parser("forward")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    if a.cmd == "baseline":
        rows = races(until=FIRST_ELIGIBLE)
        out = report(rows, "KNOWN_RESULT_CONTEXT_ONLY")
        out["fit_window"] = report([r for r in rows if r["date"] < FIT_CUT], "FIT_WINDOW")["arms"]
        out["after_fit_window"] = report([r for r in rows if r["date"] >= FIT_CUT], "AFTER_FIT_CONTEXT")
        out["after_fit_window"].pop("races_list")
        (OUT / "baseline.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    else:
        allrows = races(since=FIRST_ELIGIBLE)
        rows = [r for r in allrows if engine_ok(r)]
        out = report(rows, "FORWARD_OOS")
        out["excluded_engine_change"] = [r["race_id"] for r in allrows if not engine_ok(r)]
        out["kcp_c3"] = t3_report([r for r in rows if r["date"] >= C3_FIRST_ELIGIBLE])
        (OUT / "forward_summary.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps({k: out[k] for k in ("kind", "races", "paired_logloss_C2_minus_B1")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
