"""BVI研究所3：初ダート馬で、収録済みの兄姉のダート成績が予測力を上乗せするか（記録のみ）。

事前登録：docs/reviews/JRA_BVI_LAB3_PREREG_20261228.md。定義・特徴・k・期間の境界・判定は
その文書に固定されている。この研究は本番・指数・券面に一切つながらない（production_effect NONE）。

研究用の読み取り：runtime/pedigree_corpus/*.json を直接読む（本番の build_corpus の OIDC 検証は
行わない）。結果は「収録済みの兄姉」に限った比較。

使い方：python runtime/analysis/jra_bvi_lab3_damline.py [--corpus DIR] [--out FILE] [--eval-end YYYY-MM-DD]
"""
from __future__ import annotations

import argparse
import collections
import glob
import json
import os
import random
import re
from pathlib import Path

import numpy as np

PROFILE = "KM-JRA-BVI-LAB3-DAMLINE-v1-20261228"
PREREG = "docs/reviews/JRA_BVI_LAB3_PREREG_20261228.md"
JRA_VENUES = {"札幌", "函館", "福島", "新潟", "東京", "中山", "中京", "京都", "阪神", "小倉"}
TRAIN_END = "2025-07-01"          # 学習：日付 < TRAIN_END
EVAL_END_DEFAULT = "2026-12-27"   # 評価：TRAIN_END <= 日付 <= EVAL_END
K_SIRE = 20
K_DAMSIRE = 20
K_OWN = 3
K_SIB = 5
MIN_PRIMARY = 150
REL_MIN = 0.01
BOOT = 2000
SEED = 20261228


def yrate(r: dict) -> float | None:
    for value in (r.get("finish"), r.get("field_size")):
        if isinstance(value, bool) or (isinstance(value, float) and not value.is_integer()):
            return None
    try:
        f = int(r.get("finish"))
        n = int(r.get("field_size"))
    except (TypeError, ValueError, OverflowError):
        return None
    if n < 2 or f < 1 or f > n:
        return None
    return (f - 1) / (n - 1)


def load_corpus(corpus_dir: str) -> dict:
    horses: dict[tuple, dict] = {}
    for f in sorted(glob.glob(os.path.join(corpus_dir, "*.json"))):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        for h in d.get("horses") or []:
            key = (h.get("horse_name"), h.get("sire"), h.get("dam"))
            if not all(key):
                continue
            cur = horses.setdefault(key, {"sire": h["sire"], "dam": h["dam"],
                                          "damsire": h.get("damsire"), "runs": {}})
            for r in h.get("runs") or []:
                if not r.get("date"):
                    continue
                cur["runs"][(r.get("date"), r.get("venue"), r.get("race_name"))] = r
    for v in horses.values():
        v["runs"] = sorted(v["runs"].values(), key=lambda r: r["date"])
    return horses


def first_dirt_targets(horses: dict) -> tuple[list[dict], int]:
    out, unknown = [], 0
    for key, v in horses.items():
        rs = v["runs"]
        for i, r in enumerate(rs):
            if r.get("surface") != "ダ":
                continue
            prev = rs[:i]
            if r.get("venue") not in JRA_VENUES or any(p.get("venue") not in JRA_VENUES for p in prev):
                unknown += 1
            elif yrate(r) is not None:
                out.append({"key": key, "date": r["date"], "run": r, "prev": prev})
            break
    return out, unknown


class _Index:
    """(group -> sorted list of (date, y, horse_key)) for point-in-time means."""

    def __init__(self):
        self.d = collections.defaultdict(list)

    def add(self, g, date, y, hk):
        self.d[g].append((date, y, hk))

    def stat(self, g, before, exclude, *, other_name=None):
        s = n = 0
        for dt, y, hk in self.d.get(g, ()):
            if dt < before and hk not in exclude and (other_name is None or hk[0] != other_name):
                s += y
                n += 1
        return s, n


def build_indexes(horses: dict):
    sire_d, dams_d, dam_d, dam_all = _Index(), _Index(), _Index(), _Index()
    for key, v in horses.items():
        for r in v["runs"]:
            y = yrate(r)
            if y is None:
                continue
            dam_all.add(v["dam"], r["date"], y, key)
            if r.get("surface") == "ダ":
                sire_d.add(v["sire"], r["date"], y, key)
                if v.get("damsire"):
                    dams_d.add(v["damsire"], r["date"], y, key)
                dam_d.add(v["dam"], r["date"], y, key)
    return sire_d, dams_d, dam_d, dam_all


def _shrink(s, n, k, mu):
    return (s + k * mu) / (n + k)


def features(t: dict, horses: dict, idx, mu_d: float, mu_all: float) -> dict:
    sire_d, dams_d, dam_d, dam_all = idx
    v = horses[t["key"]]
    me = {t["key"]}
    dt = t["date"]
    s, n = sire_d.stat(v["sire"], dt, me)
    f_sire = _shrink(s, n, K_SIRE, mu_d)
    s, n = dams_d.stat(v.get("damsire"), dt, me) if v.get("damsire") else (0, 0)
    f_dams = _shrink(s, n, K_DAMSIRE, mu_d)
    own = [yrate(p) for p in t["prev"] if p["date"] < dt]
    own = [x for x in own if x is not None]
    f_own = _shrink(sum(own), len(own), K_OWN, mu_all)
    r = t["run"]
    name = r.get("race_name") or ""
    sd, nd = dam_d.stat(v["dam"], dt, me, other_name=t["key"][0])
    sa, na = dam_all.stat(v["dam"], dt, me, other_name=t["key"][0])
    return {
        "B": [1.0, f_sire, f_dams, f_own, min(len(own), 10) / 10.0, 1.0 if not own else 0.0,
              float(r.get("distance_m") or 0) / 1000.0, float(r.get("field_size") or 0) / 10.0,
              1.0 if "新馬" in name else 0.0, 1.0 if "未勝利" in name else 0.0],
        "sib_d": _shrink(sd, nd, K_SIB, mu_d), "sib_d_n": nd,
        "sib_a": _shrink(sa, na, K_SIB, mu_all), "sib_a_n": na,
    }


def design(rows, arm):
    X = []
    for r in rows:
        b = list(r["f"]["B"])
        if arm == "A1":
            b += [r["f"]["sib_d"], 1.0 if r["f"]["sib_d_n"] > 0 else 0.0]
        elif arm == "A2":
            b += [r["f"]["sib_a"], 1.0 if r["f"]["sib_a_n"] > 0 else 0.0]
        X.append(b)
    return np.array(X, dtype=float)


def fit(rows, arm):
    X = design(rows, arm)
    y = np.array([r["y"] for r in rows])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    return beta


def _top3_report(y, pred):
    """Linear probability secondary only. Never substitute a clipped primary."""
    y, pred = np.asarray(y, dtype=float), np.asarray(pred, dtype=float)
    if (y.ndim != 1 or not y.size or y.shape != pred.shape or
            not np.isin(y, [0., 1.]).all() or not np.isfinite(pred).all()):
        raise ValueError("invalid top-three evaluation")
    outside = int(np.count_nonzero((pred < 0.) | (pred > 1.)))
    raw = float(np.mean((pred - y) ** 2))
    return {"n": len(y), "raw_mse": raw, "outside": outside,
            "brier": None if outside else raw,
            "bounded_sensitivity": float(np.mean((np.clip(pred, 0., 1.) - y) ** 2))}


def cluster_boot(err_b, err_a, clusters, reps=BOOT, seed=SEED):
    groups = collections.defaultdict(list)
    for i, c in enumerate(clusters):
        groups[c].append(i)
    keys = sorted(groups)
    rng = random.Random(seed)
    ds = []
    for _ in range(reps):
        idx = []
        for _k in keys:
            idx.extend(groups[keys[rng.randrange(len(keys))]])
        eb = sum(err_b[i] for i in idx) / len(idx)
        ea = sum(err_a[i] for i in idx) / len(idx)
        ds.append(eb - ea)
    ds.sort()
    return ds[int(0.025 * reps)], ds[int(0.975 * reps) - 1]


def judge(n, delta, lo, hi, mse_b, drop_dam_delta, drop_day_delta):
    if n < MIN_PRIMARY:
        return "BLOCKED"
    if delta <= 0 or hi < 0:
        return "REJECT"
    if lo > 0 and delta / mse_b >= REL_MIN and drop_dam_delta > 0 and drop_day_delta > 0:
        return "PASS"
    return "HOLD_PENDING_FUTURE_OOS"


def _drop_max(err_b, err_a, labels):
    """Δ after removing the label (dam / date) contributing most to Δ."""
    contrib = collections.defaultdict(float)
    for eb, ea, g in zip(err_b, err_a, labels):
        contrib[g] += eb - ea
    if not contrib:
        return 0.0, None
    top = max(contrib, key=lambda g: contrib[g])
    keep = [i for i, g in enumerate(labels) if g != top]
    if not keep:
        return 0.0, top
    return (sum(err_b[i] for i in keep) - sum(err_a[i] for i in keep)) / len(keep), top


def run(corpus_dir: str, eval_end: str = EVAL_END_DEFAULT) -> dict:
    horses = load_corpus(corpus_dir)
    targets, unknown = first_dirt_targets(horses)
    idx = build_indexes(horses)
    train_y_d = [yrate(r) for v in horses.values() for r in v["runs"]
                 if r.get("surface") == "ダ" and r["date"] < TRAIN_END and yrate(r) is not None]
    train_y_a = [yrate(r) for v in horses.values() for r in v["runs"]
                 if r["date"] < TRAIN_END and yrate(r) is not None]
    mu_d = sum(train_y_d) / len(train_y_d)
    mu_all = sum(train_y_a) / len(train_y_a)
    rows = []
    for t in targets:
        if t["date"] > eval_end:
            continue
        rows.append({"key": t["key"], "date": t["date"], "dam": horses[t["key"]]["dam"],
                     "sire": horses[t["key"]]["sire"], "y": yrate(t["run"]),
                     "top3": 1.0 if int(t["run"]["finish"]) <= 3 else 0.0,
                     "f": features(t, horses, idx, mu_d, mu_all)})
    train = [r for r in rows if r["date"] < TRAIN_END]
    ev = [r for r in rows if r["date"] >= TRAIN_END]
    out = {"profile": PROFILE, "prereg": PREREG, "production_effect": "NONE", "record_only": True,
           "corpus": {"horses": len(horses), "runs": sum(len(v["runs"]) for v in horses.values()),
                      "dams": len({v["dam"] for v in horses.values()}),
                      "first_dirt_targets": len(targets), "unknown_non_jra_history": unknown},
           "periods": {"train_before": TRAIN_END, "eval_from": TRAIN_END, "eval_to": eval_end},
           "mu_dirt_train": mu_d, "mu_all_train": mu_all,
           "n_train": len(train), "n_train_with_sib_dirt": sum(1 for r in train if r["f"]["sib_d_n"] > 0),
           "n_eval": len(ev)}
    betas = {arm: fit(train, arm) for arm in ("B", "A1", "A2")}
    out["coef"] = {arm: [round(float(x), 6) for x in b] for arm, b in betas.items()}
    preds = {arm: design(ev, arm) @ betas[arm] for arm in betas} if ev else {}

    train_top3 = [dict(r, y=r["top3"]) for r in train]
    top3 = {arm: design(ev, arm) @ fit(train_top3, arm) for arm in betas} if ev else {}

    def block(sel, arm):
        ids = [i for i, r in enumerate(ev) if sel(r)]
        if not ids:
            return {"n": 0}
        eb = [(preds["B"][i] - ev[i]["y"]) ** 2 for i in ids]
        ea = [(preds[arm][i] - ev[i]["y"]) ** 2 for i in ids]
        mse_b, mse_a = sum(eb) / len(ids), sum(ea) / len(ids)
        lo, hi = cluster_boot(eb, ea, [ev[i]["dam"] for i in ids])
        dd, top_dam = _drop_max(eb, ea, [ev[i]["dam"] for i in ids])
        dday, top_day = _drop_max(eb, ea, [ev[i]["date"] for i in ids])
        mae_b = sum(abs(preds["B"][i] - ev[i]["y"]) for i in ids) / len(ids)
        mae_a = sum(abs(preds[arm][i] - ev[i]["y"]) for i in ids) / len(ids)
        delta = mse_b - mse_a
        return {"n": len(ids), "dams": len({ev[i]["dam"] for i in ids}),
                "secondary_top3": {a: _top3_report([ev[i]["top3"] for i in ids], top3[a][ids])
                                   for a in ("B", arm)},
                "mse_B": round(mse_b, 6), f"mse_{arm}": round(mse_a, 6), "delta": round(delta, 6),
                "rel": round(delta / mse_b, 5) if mse_b else None,
                "ci95": [round(lo, 6), round(hi, 6)],
                "mae_B": round(mae_b, 6), f"mae_{arm}": round(mae_a, 6),
                "delta_drop_top_dam": round(dd, 6), "delta_drop_top_day": round(dday, 6),
                "verdict": judge(len(ids), delta, lo, hi, mse_b, dd, dday)}

    if ev:
        out["primary_A1_eval_with_sib_dirt"] = block(lambda r: r["f"]["sib_d_n"] > 0, "A1")
        out["secondary_A1_all_eval"] = block(lambda r: True, "A1")
        out["secondary_A2_eval_with_sib_any"] = block(lambda r: r["f"]["sib_a_n"] > 0, "A2")
        prim = [r for r in ev if r["f"]["sib_d_n"] > 0]
        out["audit_concentration"] = {
            "top_dams": collections.Counter(r["dam"] for r in prim).most_common(5),
            "top_sires": collections.Counter(r["sire"] for r in prim).most_common(5),
            "top_days": collections.Counter(r["date"] for r in prim).most_common(5)}
        out["verdict"] = out["primary_A1_eval_with_sib_dirt"].get("verdict", "BLOCKED")
    else:
        out["verdict"] = "BLOCKED"
    out["note"] = ("収録済みの兄姉に限った比較（兄姉は 2026-09 以降に出走して収録された馬＝生存の偏り）。"
                   "母自身の競走歴はコーパスに無く BLOCKED。本番・指数・券面は不変")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", default="runtime/pedigree_corpus")
    ap.add_argument("--out", default="runtime/jra_bvi_lab3/result.json")
    ap.add_argument("--eval-end", default=EVAL_END_DEFAULT)
    a = ap.parse_args(argv)
    res = run(a.corpus, a.eval_end)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("verdict", "n_train", "n_eval")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
