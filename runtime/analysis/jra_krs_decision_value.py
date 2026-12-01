"""KCP-JRA CAL-06 decision value (中央版) - monthly, record only, production effect NONE.

Same runner set per race (the frozen FINAL summary). For each actual top-3 horse (W=winner, P2=2nd, P3=3rd):
  KCP-B0  Static only        : the Static role covers that horse (summary[].static_roles contains the role)
  KCP-B1  Static + KRS (now) : B0, or the frozen KRS actionable proposal ADD_<role>_SHADOW names that horse
False additions = actionable KRS role proposals naming a horse that did not take that role.

Same-budget diagnostic (equal width k = frozen role zone size from the FINAL snapshot):
  Static top-k (Static ranking) vs KRS top-k (SSR-<role> rank) capture of the horse that took the role.

Inputs: runtime/krs_oos_measurements/*.json (post-result measurements of the gate) + the signed FINAL.
Nothing here is read by Role, MEC, Capital, FINAL or Delivery; no EV / Kelly / purchase use.

  python runtime/analysis/jra_krs_decision_value.py   # writes runtime/jra_krs_calibration/decision_value_<YYYYMM>.json
"""
from __future__ import annotations

import datetime as dt
import glob
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "runtime/jra_krs_calibration"
PROFILE = "KM-JRA-KCP-CAL06-DECISION-VALUE-v1"
ROLES = ("W", "P2", "P3")


def race_row(meas: dict, final: dict):
    iu = meas.get("incremental_utility") or {}
    rc = iu.get("rank_comparison") or []
    if len(rc) != 3:
        return None
    u = final.get("krs_prediction_utility") or {}
    props = {(int(p["horse_no"]), p.get("proposal")) for p in (u.get("actionable_role_proposals") or [])
             if p.get("actionable", True)}
    row = {"race_id": meas.get("race_id"), "b0": {}, "b1": {}, "static_k": {}, "krs_k": {},
           "false_additions": len(iu.get("false_role_additions") or []),
           "krs_role_proposals": len(props)}
    for x in rc:
        r, h = x["role"], int(x["horse"])
        b0 = bool(x.get("static_role_hit"))
        row["b0"][r] = b0
        row["b1"][r] = b0 or (h, f"ADD_{r}_SHADOW") in props
        k = x.get("frozen_k")
        if isinstance(k, int):
            row["static_k"][r] = x.get("static_rank") is not None and x["static_rank"] <= k
            row["krs_k"][r] = bool(x.get("krs_role_zone_hit"))
    return row


def aggregate(rows: list[dict]) -> dict:
    out = {"races": len(rows), "capture": {}, "same_budget_topk": {}}
    for r in ROLES:
        out["capture"][r] = {"B0": sum(x["b0"].get(r, False) for x in rows),
                             "B1": sum(x["b1"].get(r, False) for x in rows)}
        sb = [x for x in rows if r in x["krs_k"]]
        out["same_budget_topk"][r] = {"races": len(sb), "static_topk": sum(x["static_k"][r] for x in sb),
                                      "krs_topk": sum(x["krs_k"][r] for x in sb)}
    out["krs_role_proposals"] = sum(x["krs_role_proposals"] for x in rows)
    out["false_role_additions"] = sum(x["false_additions"] for x in rows)
    added = sum(sum(x["b1"][r] and not x["b0"][r] for r in ROLES) for x in rows)
    out["b1_minus_b0_captures"] = added
    out["false_additions_per_added_capture"] = round(out["false_role_additions"] / added, 2) if added else "UNKNOWN"
    return out


def build(month: str | None = None) -> dict:
    rows = []
    for p in sorted(glob.glob(str(ROOT / "runtime/krs_oos_measurements/*.json"))):
        try:
            m = json.loads(Path(p).read_text())
        except (OSError, ValueError):
            continue
        rid = m.get("race_id") or ""
        if not rid.startswith("KM-JRA-") or not m.get("eligible"):
            continue
        fp = ROOT / f"runtime/final_artifacts/{rid}.json"
        if not fp.exists():
            continue
        r = race_row(m, json.loads(fp.read_text()))
        if r:
            r["month"] = rid.split("-")[3][:6]
            rows.append(r)
    out = {"profile": PROFILE, "production_effect": "NONE",
           "no_use": "record only; not a purchase, EV or Kelly input",
           "all": aggregate(rows),
           "by_month": {mo: aggregate([r for r in rows if r["month"] == mo]) for mo in sorted({r["month"] for r in rows})}}
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    out = build()
    stamp = dt.date.today().strftime("%Y%m")
    (OUT / f"decision_value_{stamp}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(out["all"], ensure_ascii=False))


if __name__ == "__main__":
    main()
