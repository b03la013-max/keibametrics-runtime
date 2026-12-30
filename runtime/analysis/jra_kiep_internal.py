"""KIEP-JRA 内部成分の研究（KIEP-02〜05、中央版）- record only, production effect NONE.

Owner 2026-11-26 21:43「永続的に実施してください」(ChatGPT KIEP v1.0, 中央版 part).
Known-result context only: nothing here is a forward result, a promotion or a Production change.

For a weak base index (chosen from formula_ledger discrimination + the ablation of
jra_kiep_component.py; currently BVI and PRI, and GCI from 2026-12-16 because removing it from
ZAI-WIN v1.2 improves the top-3 mean rank by -0.044 [-0.075, -0.014] on 465R and its single-index AUC
0.594 is the next weakest) this measures, with the real Production consumer
(jra_evidence_to_base_production._weighted_index on each frozen FORMAL request):
  * index-internal variants: drop one input feature from that index only (all profiles), or
    scale its weight x0.5 / x2 (the other indices keep the feature, unlike KIEP-03 which drops
    the feature from every index);
  * discrimination of the index alone and of ZAI-WIN (current Production weights, v1.2 for every
    race so the baseline is today's Production): winner rank, top-3 mean rank, within-race AUC
    (top-3 vs the rest, ties 0.5); deltas are variant - baseline (negative rank = better,
    positive AUC = better) with a normal 95% interval;
  * overlap between indices (KIEP-05): features used by more than one index, the mean
    within-race Spearman correlation of every index pair, and the incremental value of each
    index given the others (ZAI-WIN with that index removed, weights renormalised).
Time order is fixed (train / validation / holdout by race date, see SPLIT); each variant is
reported per split so a later candidate is chosen on train+validation only.

  python runtime/analysis/jra_kiep_internal.py run [--since 20261011] [--targets PRI,BVI]
"""
from __future__ import annotations

import argparse
import copy
import glob
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime")); sys.path.insert(0, str(ROOT / "runtime/analysis"))
import jra_evidence_to_base_production as P  # noqa: E402
import jra_index_provenance_builder as B  # noqa: E402
import jra_feature_challenger as FC  # noqa: E402

OUT = ROOT / "runtime/jra_kiep"
PROFILE = "KM-JRA-KIEP-INTERNAL-v1"
ZAI_VERSION = "v1.2"
# Fixed time-ordered split (set 2026-12-02 before any variant was looked at; never re-chosen on
# the holdout). train: 10/11-11/08, validation: 11/14-11/23, holdout: 11/28-11/30.
SPLIT = (("train", "20261011", "20261108"), ("validation", "20261114", "20261123"),
         ("holdout", "20261128", "20261130"))
SCALES = (0.5, 2.0)
# 2026-12-09 (KIEP weekly): joint index-local drops, measured record-only. PRI without the
# gate/dash inputs it shares with HPI/SSI ("PRI as positioning only"), and BVI without its
# surface/distance aptitude inputs (pedigree_surface is shared with CFI/GCI), leaving the class
# and dam-line signals. Fixed before this week's run was looked at.
COMBOS = {"PRI": (("gate_quality", "dash_quality"),),
          "BVI": (("pedigree_surface", "pedigree_distance"),)}


def split_of(d8):
    for name, lo, hi in SPLIT:
        if lo <= d8 <= hi:
            return name
    return "later"


def rank_of(score):
    return sorted(score, key=lambda k: (-score[k], int(k) if k.isdigit() else k))


def metrics(score, top3):
    """(top3 mean rank, winner rank, AUC of top-3 vs rest) for one race."""
    rk = rank_of(score)
    pos = {k: i + 1 for i, k in enumerate(rk)}
    t = [x for x in top3 if x in pos]
    t3 = sum(pos[x] for x in t) / len(t) if t else float("nan")
    win = pos.get(top3[0], len(rk)) if top3 else len(rk)
    pos_set, neg = set(t), [k for k in score if k not in t]
    pairs = conc = 0.0
    for a in pos_set:
        for b in neg:
            pairs += 1
            conc += 1.0 if score[a] > score[b] else (0.5 if score[a] == score[b] else 0.0)
    auc = conc / pairs if pairs else float("nan")
    return t3, float(win), auc


def ci(d):
    d = [x for x in d if x == x]
    n = len(d)
    if n < 2:
        return {"n": n}
    m = sum(d) / n
    sd = (sum((x - m) ** 2 for x in d) / (n - 1)) ** 0.5
    h = 1.96 * sd / n ** .5
    return {"n": n, "mean": round(m, 4), "ci95": [round(m - h, 4), round(m + h, 4)]}


def spearman(a, b):
    def rk(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
                j += 1
            for k in range(i, j + 1):
                r[order[k]] = (i + j) / 2
            i = j + 1
        return r
    ra, rb = rk(a), rk(b)
    n = len(a)
    ma, mb = sum(ra) / n, sum(rb) / n
    sa = sum((x - ma) ** 2 for x in ra) ** .5
    sb = sum((x - mb) ** 2 for x in rb) ** .5
    if sa == 0 or sb == 0:
        return None
    return sum((x - ma) * (y - mb) for x, y in zip(ra, rb)) / (sa * sb)


def variant_mapping(mapping, index, feature=None, scale=None):
    """feature may be one name or a tuple of names (drop/scale them together, index-local)."""
    m = copy.deepcopy(mapping)
    feats = (feature,) if isinstance(feature, str) or feature is None else tuple(feature)
    for prof, per in m["index_profiles"].items():
        w = per.get(index) or {}
        for f in feats:
            if f not in w:
                continue
            if scale is None:
                w.pop(f)
            else:
                w[f] = float(w[f]) * scale
    return m


def index_values(req, mapping, index):
    out = {}
    for r in req["runners"]:
        feats = dict(r.get("evidence_features") or {})
        prof = P._profile_for_runner(r)
        try:
            out[str(r["runner_id"])] = P._weighted_index(
                index, prof, feats, mapping,
                acquisition_failure=r.get("bvi_acquisition_failure") if index == "BVI" else None)["value"]
        except Exception:  # noqa: BLE001 - a variant that makes coverage fail is recorded as missing
            return None
    return out


def load_races(since):
    races = []
    for p in sorted(glob.glob(str(ROOT / "runtime/requests/KM-JRA-*-LIVE-R1-FORMAL.json"))):
        rid = Path(p).name.replace("-LIVE-R1-FORMAL.json", "")
        d8 = re.search(r"-(\d{8})-R", rid).group(1)
        if d8 < since:
            continue
        t = FC._top3(rid)
        if not t:
            continue
        races.append((rid, d8, json.loads(Path(p).read_text()), [str(x) for x in t]))
    return races


def run(since="20261011", targets=("PRI", "BVI", "GCI")):
    mapping = FC._mapping()
    w = B.ZAI_WIN_WEIGHTS[ZAI_VERSION]
    races = load_races(since)
    per_race = []
    for rid, d8, req, top3 in races:
        try:
            base = {i: index_values(req, mapping, i) for i in B.BASE}
        except Exception:  # noqa: BLE001
            continue
        if any(v is None for v in base.values()):
            continue
        surf = str((req.get("race") or req.get("race_context") or {}).get("surface") or req.get("surface") or "UNKNOWN")
        per_race.append((rid, d8, req, top3, base, surf))

    def zai(vals, weights=w):
        return {k: B._weighted_left_sum({i: vals[i][k] for i in weights}, weights) for k in vals[next(iter(weights))]}

    # --- baselines and index-alone discrimination
    alone = {i: {"t3": [], "win": [], "auc": []} for i in B.BASE}
    zbase = {}
    for rid, d8, req, top3, base, surf in per_race:
        zbase[rid] = metrics(zai(base), top3)
        for i in B.BASE:
            t3, wn, a = metrics(base[i], top3)
            alone[i]["t3"].append(t3); alone[i]["win"].append(wn); alone[i]["auc"].append(a)
    zall = list(zbase.values())

    def mean(x):
        x = [v for v in x if v == v]
        return round(sum(x) / len(x), 4) if x else None

    out = {"profile": PROFILE, "kind": "KNOWN_RESULT_CONTEXT_ONLY", "production_effect": "NONE",
           "generated_at": datetime.now(timezone.utc).isoformat(), "since": since, "races": len(per_race),
           "zai_version_used_for_every_race": ZAI_VERSION, "split": [list(s) for s in SPLIT],
           "races_by_split": {}, "metric": "variant - baseline; rank: negative = better; auc: positive = better",
           "baseline_zai_win": {"top3_mean_rank": mean([z[0] for z in zall]), "winner_rank": mean([z[1] for z in zall]),
                                "auc": mean([z[2] for z in zall])},
           "index_alone": {i: {"top3_mean_rank": mean(v["t3"]), "winner_rank": mean(v["win"]), "auc": mean(v["auc"])}
                           for i, v in alone.items()}}
    for _, d8, *_ in per_race:
        s = split_of(d8)
        out["races_by_split"][s] = out["races_by_split"].get(s, 0) + 1

    # --- index-internal variants
    out["internal"] = {}
    for idx in targets:
        inputs = sorted({f for per in mapping["index_profiles"].values() for f in (per.get(idx) or {})})
        variants = [(f"drop:{f}", f, None) for f in inputs] + [(f"x{s}:{f}", f, s) for f in inputs for s in SCALES]
        variants += [("drop:" + "+".join(c), c, None) for c in COMBOS.get(idx, ()) if len(c) > 1 and set(c) <= set(inputs)]
        res = {}
        for name, f, s in variants:
            vm = variant_mapping(mapping, idx, f, s)
            rec = {"alone": {"t3": [], "win": [], "auc": []}, "zai": {"t3": [], "win": [], "auc": []},
                   "zai_by_split": {}, "zai_by_surface": {}, "failed": 0}
            for rid, d8, req, top3, base, surf in per_race:
                v = index_values(req, vm, idx)
                if v is None:
                    rec["failed"] += 1
                    continue
                at3, aw, aa = metrics(v, top3)
                bt3, bw, ba = metrics(base[idx], top3)
                rec["alone"]["t3"].append(at3 - bt3); rec["alone"]["win"].append(aw - bw); rec["alone"]["auc"].append(aa - ba)
                vals = dict(base); vals[idx] = v
                zt3, zw, za = metrics(zai(vals), top3)
                b = zbase[rid]
                rec["zai"]["t3"].append(zt3 - b[0]); rec["zai"]["win"].append(zw - b[1]); rec["zai"]["auc"].append(za - b[2])
                rec["zai_by_split"].setdefault(split_of(d8), []).append(zt3 - b[0])
                rec["zai_by_surface"].setdefault(surf, []).append(zt3 - b[0])
            res[name] = {"alone": {k: ci(x) for k, x in rec["alone"].items()},
                         "zai_win": {k: ci(x) for k, x in rec["zai"].items()},
                         "zai_top3_by_split": {k: ci(x) for k, x in rec["zai_by_split"].items()},
                         "zai_top3_by_surface": {k: ci(x) for k, x in rec["zai_by_surface"].items()},
                         "coverage_failures": rec["failed"]}
        out["internal"][idx] = {"inputs": inputs, "variants": res}

    # --- overlap (KIEP-05)
    users = {}
    for per in mapping["index_profiles"].values():
        for i, ws in per.items():
            for f in ws:
                users.setdefault(f, set()).add(i)
    out["shared_features"] = {f: sorted(u) for f, u in sorted(users.items()) if len(u) > 1}
    corr = {}
    for a_i, a in enumerate(B.BASE):
        for b in B.BASE[a_i + 1:]:
            xs = []
            for rid, d8, req, top3, base, surf in per_race:
                ks = list(base[a])
                if len(ks) < 4:
                    continue
                r = spearman([base[a][k] for k in ks], [base[b][k] for k in ks])
                if r is not None:
                    xs.append(r)
            corr[f"{a}~{b}"] = round(sum(xs) / len(xs), 3) if xs else None
    out["mean_within_race_spearman"] = corr
    out["top_correlated_pairs"] = sorted(([k, v] for k, v in corr.items() if v is not None), key=lambda kv: -abs(kv[1]))[:10]
    inc = {}
    for i in B.BASE:
        if not w.get(i):
            continue
        ww = {k: v / (1 - w[i]) for k, v in w.items() if k != i}
        d3, da = [], []
        for rid, d8, req, top3, base, surf in per_race:
            t3, _, a = metrics(zai(base, ww), top3)
            d3.append(t3 - zbase[rid][0]); da.append(a - zbase[rid][2])
        inc[i] = {"remove_top3_mean_rank": ci(d3), "remove_auc": ci(da)}
    out["incremental_given_others"] = inc
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"internal_since_{since}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    return out


# ---------------------------------------------------------------- KIEP candidates (S3 Challenger slot)
# Each entry is fixed once registered: weights are derived from the parent Production version only
# (no fitted coefficient), and the parent is named with its formula SHA. Never edit an entry after
# registration; a new idea gets a new entry and a new candidate_id.
KIEP_CANDIDATES = (
    {"kiep_name": "PRI_ABLATE", "version_name": "JRA-ZAI-WIN-v1.2-KIEP-PRI0", "parent_version": "v1.2",
     "parent_formula_sha256": "e025ac268f08145abcdfef9e6e1c37e24ac88ad6c1fa6110f965b6af9c3d724a",
     "removed": "PRI", "forward_from_race_date": "20261205",
     "prereg": "profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_KIEP_PRI_ABLATE.json",
     "hypothesis": "PRI (位置取り・展開) is the weak index: standalone AUC 0.580 (2nd lowest), and removing it from "
                   "ZAI-WIN v1.2 lowered the top-3 mean rank in every fixed time split (train 10/11-11/08 -0.036, "
                   "validation 11/14-11/23 -0.085, holdout 11/28-11/30 -0.090; known-result context)"},
)


def kiep_weights(spec):
    w = B.ZAI_WIN_WEIGHTS[spec["parent_version"]]
    keep = {k: v for k, v in w.items() if k != spec["removed"]}
    s = sum(keep.values())
    return {k: round(v / s, 6) for k, v in keep.items()}


def kiep_candidate(spec):
    import jra_index_research as R
    c = {"hypothesis": spec["hypothesis"],
         "change": {"type": "KIEP_INDEX_ABLATE", "removed": spec["removed"], "kiep_name": spec["kiep_name"]},
         "weights": kiep_weights(spec),
         "version_name": spec["version_name"],
         "parent_formula": f"JRA-ZAI-WIN-{spec['parent_version']}",
         "parent_formula_sha256": spec["parent_formula_sha256"],
         "train_window": [SPLIT[0][1], SPLIT[-1][2]], "split": [list(s) for s in SPLIT],
         "expected_effect": "lower paired top3_mean_rank vs Champion (Production ZAI-WIN of each race)",
         "rejection": R.PRE_REGISTERED["degradation"], "prereg_profile": spec["prereg"]}
    c["formula_sha256"] = R.sha({"ZAI_WIN": c["weights"], "name": spec["version_name"]})
    c["candidate_id"] = "CAND-ZAIW-" + R.sha(c)[:10]
    c["pre_registered"] = R.PRE_REGISTERED
    return c


def register(root=ROOT):
    """Append KIEP candidates to the S3 registry once (idempotent; existing entries never touched)."""
    import jra_index_research as R
    p = R.registry_path(root)
    reg = json.loads(p.read_text())
    have = {c["candidate_id"] for c in reg["candidates"]}
    added = []
    for spec in KIEP_CANDIDATES:
        c = kiep_candidate(spec)
        if c["candidate_id"] in have:
            continue
        c.update(status="SHADOW", registered_at=datetime.now(timezone.utc).isoformat(),
                 forward_from_race_date=spec["forward_from_race_date"])
        reg["candidates"].append(c)
        added.append(c["candidate_id"])
    if added:
        p.write_text(json.dumps(reg, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return added


# ---------------------------------------------------------------- KIEP candidates (S2 index-formula slot)
# An index-internal change cannot be scored from the frozen base values of the S3 slot, so it goes
# to jra_index_evolution's S2 slot, which re-computes every base index from the frozen pre-race
# bands. Fixed once registered (never edited; a new idea is a new entry).
KIEP_S2_CANDIDATES = (
    {"kiep_name": "PRI_POS", "version_name": "JRA-PRI-KIEP-POS1 (ZAI-WIN v1.2 weights)", "index": "PRI",
     "drop": ("gate_quality", "dash_quality"), "zai_version": "v1.2", "forward_from_race_date": "20261212",
     "prereg": "profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_KIEP_PRI_POS.json",
     "hypothesis": "PRI as positioning only: gate_quality and dash_quality are also inputs of HPI and SSI "
                   "(HPI~SSI within-race Spearman 0.78), so inside PRI they double-count; dropping both from PRI "
                   "(every profile, remaining PRI weights re-normalised by the Production consumer) lowered the "
                   "ZAI-WIN v1.2 top-3 mean rank in every fixed split (train -0.072, validation -0.063, "
                   "holdout -0.045, 12/05-06 -0.050; known-result context) and PRI alone -0.186"},
    # 2026-12-30 weekly: pedigree_surface is an input of BVI, CFI and GCI (KIEP-05 triple count). Inside
    # GCI (LOW_CAREER / NEWCOMER profiles only) dropping it lowered the ZAI-WIN v1.2 top-3 mean rank on
    # train (-0.020) and validation (-0.034); the 11/28-30 holdout reversed (+0.039, 52R, CI crosses 0),
    # so it was not registered on 12/23. The later split 12/05-12/27 (165R, -0.040) and the data first
    # looked at for it after that decision, 12/26-27 (42R, -0.048), kept the sign. No fitted coefficient.
    {"kiep_name": "GCI_PEDSURF", "version_name": "JRA-GCI-KIEP-PEDSURF1 (ZAI-WIN v1.2 weights)", "index": "GCI",
     "drop": ("pedigree_surface",), "zai_version": "v1.2", "forward_from_race_date": "20270104",
     "prereg": "profiles/KM_JRA_FORWARD_OOS_PREREG_20270104_KIEP_GCI_PEDSURF.json",
     "hypothesis": "GCI as track/going fit only: pedigree_surface is already an input of BVI and CFI, so inside "
                   "GCI it triple-counts; dropping it from GCI (LOW_CAREER and NEWCOMER profiles, remaining GCI "
                   "weights re-normalised by the Production consumer) lowered the ZAI-WIN v1.2 top-3 mean rank "
                   "(train -0.020, validation -0.034, holdout +0.039 reversed, later 12/05-12/27 -0.040, "
                   "12/26-27 unseen -0.048; all 570R -0.023 [-0.039, -0.008]; known-result context)"},
)


def kiep_s2_candidate(spec, root=ROOT):
    import jra_index_research as R
    import jra_index_evolution as E
    mp = root / "mapping/jra_base_index_evidence_mapping_v1.0_20260921.json"
    c = {"stage": "S2_INDEX_FORMULA", "type": f"KIEP_INDEX_FEATURE_DROP:{spec['index']}", "index": spec["index"],
         "profile": "ALL", "kiep_manual": True, "kiep_name": spec["kiep_name"], "version_name": spec["version_name"],
         "index_feature_drop": {"index": spec["index"], "features": list(spec["drop"])},
         "zai_version": spec["zai_version"], "hypothesis": spec["hypothesis"], "generation": 1,
         "parent_candidate_id": None, "train_window": [SPLIT[0][1], SPLIT[-1][2]],
         "split": [list(s) for s in SPLIT], "rule": E.RULE,
         "parent_formula": f"JRA-MAPPING-v1.0_20260921 + ZAI-WIN-{spec['zai_version']}",
         "parent_formula_sha256": R.file_sha(mp), "prereg_profile": spec["prereg"]}
    c["formula_sha256"] = E._sha({"index_feature_drop": c["index_feature_drop"], "zai_version": c["zai_version"],
                                  "mapping_sha256": c["parent_formula_sha256"], "name": spec["version_name"]})
    c["candidate_id"] = "CAND-EVO-" + E._sha({k: v for k, v in c.items() if k != "rule"})[:10]
    return c


def register_s2(root=ROOT):
    import jra_index_evolution as E
    p = E._reg_path(root)
    reg = json.loads(p.read_text())
    have = {c["candidate_id"] for c in reg["candidates"]}
    added = []
    for spec in KIEP_S2_CANDIDATES:
        c = kiep_s2_candidate(spec, root)
        if c["candidate_id"] in have:
            continue
        c.update(status="SHADOW", registered_at=datetime.now(timezone.utc).isoformat(),
                 forward_from_race_date=spec["forward_from_race_date"])
        reg["candidates"].append(c)
        added.append(c["candidate_id"])
    if added:
        p.write_text(json.dumps(reg, ensure_ascii=False, indent=1) + "\n")
    return added


def update_ledger(week, internal_since="20261011", ablation_since="20261115", root=ROOT):
    """Write this week's measured diagnostics into formula_ledger.json under 'kiep_diagnostics'
    (Production 'stage' is changed only for ZAI_WIN by the adoption ledger, never here)."""
    lp = root / "runtime/jra_index_research/formula_ledger.json"
    led = json.loads(lp.read_text())
    inn = json.loads((OUT / f"internal_since_{internal_since}.json").read_text())
    ab = json.loads((OUT / f"ablation_since_{ablation_since}.json").read_text())
    for idx, info in led.get("indices", {}).items():
        if idx not in inn["index_alone"]:
            continue
        d = {"week": week, "kind": "KNOWN_RESULT_CONTEXT_ONLY",
             f"alone_{inn['races']}R": inn["index_alone"][idx],
             f"remove_from_zai_win_{ZAI_VERSION}_{inn['races']}R": inn["incremental_given_others"].get(idx, {}).get("remove_top3_mean_rank"),
             f"ablation_since_{ablation_since}_{ab['races']}R": (ab.get("INDEX", {}).get(idx) or {}).get("top3_mean_rank"),
             "sign": "remove_*: negative = removing helps (index hurts ZAI-WIN)"}
        info["kiep_diagnostics"] = d
    lp.write_text(json.dumps(led, ensure_ascii=False, indent=1) + "\n")
    return len(led.get("indices", {}))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run"); r.add_argument("--since", default="20261011"); r.add_argument("--targets", default="PRI,BVI,GCI")
    sub.add_parser("register")
    lg = sub.add_parser("ledger"); lg.add_argument("--week", required=True)
    x = ap.parse_args()
    if x.cmd == "register":
        print(json.dumps({"added": register(), "added_s2": register_s2()}))
        return
    if x.cmd == "ledger":
        print(json.dumps({"indices": update_ledger(x.week)}))
        return
    o = run(x.since, tuple(t for t in x.targets.split(",") if t))
    print(json.dumps({"races": o["races"], "by_split": o["races_by_split"], "targets": list(o["internal"])}))


if __name__ == "__main__":
    main()
