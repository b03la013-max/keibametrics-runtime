"""BVI研究所3 A3：初ダート馬で、母自身の JRA 競走成績が予測力を上乗せするか（記録のみ）。

事前登録：docs/reviews/JRA_BVI_LAB3_A3_PREREG_20261230.md（母の値を取り出す前に push）。
対象・y・基準 B・期間・判定は 12/28 の jra_bvi_lab3_damline.py と同じ関数を使う。
母の値（JRA-VAN の UM 由来、有料）は private の JSON を --dam-um で渡す。このコードと公開リポジトリには
母ごとの値を書かない。出力（--out）は集計だけで、既定では private 側のパスに書く。
本番・指数・券面に一切つながらない（production_effect NONE）。

使い方：python runtime/analysis/jra_bvi_lab3_dam_own.py --dam-um <private DAM_UM.json> --out <private result.json>
"""
from __future__ import annotations

import argparse
import collections
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import jra_bvi_lab3_damline as L  # noqa: E402

PROFILE = "KM-JRA-BVI-LAB3-A3-DAMOWN-v1-20261230"
PREREG = "docs/reviews/JRA_BVI_LAB3_A3_PREREG_20261230.md"
K_DAM = 5
SEED = 20261230


def dam_stats(rec: dict | None) -> dict:
    """RESOLVED かつ中央の出走 ≥ 1 のときだけ値を返す。それ以外は raced=False（成績が悪いとは扱わない）。"""
    if not rec or rec.get("status") != "RESOLVED":
        return {"raced": False}
    c, d = rec.get("central"), rec.get("dirt")
    if not isinstance(c, list) or len(c) != 6 or any(not isinstance(x, int) or isinstance(x, bool) or x < 0 for x in c):
        return {"raced": False}
    n = sum(c)
    if n <= 0:
        return {"raced": False}
    ok_d = isinstance(d, list) and len(d) == 6 and all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in d)
    earn = rec.get("earn_100yen")
    earn = earn if isinstance(earn, int) and not isinstance(earn, bool) and earn >= 0 else 0
    return {"raced": True, "n": n, "top3": sum(c[:3]),
            "dn": sum(d) if ok_d else 0, "dtop3": sum(d[:3]) if ok_d else 0, "earn": earn}


def priors(train_dams: list[dict]) -> tuple[float, float]:
    """学習期間の対象の母（母ごとに 1 回）をまとめた3着内率・ダート3着内率。"""
    n = sum(s["n"] for s in train_dams)
    t = sum(s["top3"] for s in train_dams)
    dn = sum(s["dn"] for s in train_dams)
    dt = sum(s["dtop3"] for s in train_dams)
    if n <= 0:
        raise ValueError("no raced dam in training")
    return t / n, (dt / dn if dn > 0 else t / n)


def a3_extra(s: dict, p: float, pd: float, *, dirt: bool = True) -> list[float]:
    if not s["raced"]:
        return [0.0, p] + ([pd] if dirt else []) + [0.0]
    out = [1.0, (s["top3"] + K_DAM * p) / (s["n"] + K_DAM)]
    if dirt:
        out.append((s["dtop3"] + K_DAM * pd) / (s["dn"] + K_DAM))
    out.append(math.log1p(s["earn"]) / 10.0)
    return out


def run(corpus_dir: str, dam_um: dict, eval_end: str = L.EVAL_END_DEFAULT) -> dict:
    horses = L.load_corpus(corpus_dir)
    targets, unknown = L.first_dirt_targets(horses)
    idx = L.build_indexes(horses)
    tr_d = [L.yrate(r) for v in horses.values() for r in v["runs"]
            if r.get("surface") == "ダ" and r["date"] < L.TRAIN_END and L.yrate(r) is not None]
    tr_a = [L.yrate(r) for v in horses.values() for r in v["runs"]
            if r["date"] < L.TRAIN_END and L.yrate(r) is not None]
    mu_d, mu_all = sum(tr_d) / len(tr_d), sum(tr_a) / len(tr_a)
    dams = dam_um.get("dams") or {}
    rows = []
    for t in targets:
        if t["date"] > eval_end:
            continue
        v = horses[t["key"]]
        rows.append({"key": t["key"], "date": t["date"], "dam": v["dam"], "sire": v["sire"],
                     "y": L.yrate(t["run"]), "top3": 1.0 if int(t["run"]["finish"]) <= 3 else 0.0,
                     "B": L.features(t, horses, idx, mu_d, mu_all)["B"],
                     "status": (dams.get(v["dam"]) or {}).get("status", "NOT_IN_INPUT"),
                     "s": dam_stats(dams.get(v["dam"]))})
    train = [r for r in rows if r["date"] < L.TRAIN_END]
    ev = [r for r in rows if r["date"] >= L.TRAIN_END]
    seen, tdams = set(), []
    for r in train:
        if r["s"]["raced"] and r["dam"] not in seen:
            seen.add(r["dam"])
            tdams.append(r["s"])
    p, pd = priors(tdams)

    def X(rs, arm):
        if arm == "B":
            return np.array([r["B"] for r in rs], dtype=float)
        return np.array([r["B"] + a3_extra(r["s"], p, pd, dirt=(arm == "A3")) for r in rs], dtype=float)

    def fit(rs, arm, target="y"):
        beta, *_ = np.linalg.lstsq(X(rs, arm), np.array([r[target] for r in rs]), rcond=None)
        return beta

    arms = ("B", "A3", "A3g")
    betas = {a: fit(train, a) for a in arms}
    preds = {a: X(ev, a) @ betas[a] for a in arms}
    top3 = {a: X(ev, a) @ fit(train, a, "top3") for a in arms}

    def block(sel, arm):
        ids = [i for i, r in enumerate(ev) if sel(r)]
        if not ids:
            return {"n": 0, "verdict": "BLOCKED"}
        eb = [(preds["B"][i] - ev[i]["y"]) ** 2 for i in ids]
        ea = [(preds[arm][i] - ev[i]["y"]) ** 2 for i in ids]
        mse_b, mse_a = sum(eb) / len(ids), sum(ea) / len(ids)
        lo, hi = L.cluster_boot(eb, ea, [ev[i]["dam"] for i in ids], seed=SEED)
        dd, _ = L._drop_max(eb, ea, [ev[i]["dam"] for i in ids])
        dday, _ = L._drop_max(eb, ea, [ev[i]["date"] for i in ids])
        delta = mse_b - mse_a
        return {"n": len(ids), "dams": len({ev[i]["dam"] for i in ids}),
                "mse_B": round(mse_b, 6), f"mse_{arm}": round(mse_a, 6), "delta": round(delta, 6),
                "rel": round(delta / mse_b, 5) if mse_b else None, "ci95": [round(lo, 6), round(hi, 6)],
                "mae_B": round(sum(abs(preds["B"][i] - ev[i]["y"]) for i in ids) / len(ids), 6),
                f"mae_{arm}": round(sum(abs(preds[arm][i] - ev[i]["y"]) for i in ids) / len(ids), 6),
                "delta_drop_top_dam": round(dd, 6), "delta_drop_top_day": round(dday, 6),
                "secondary_top3": {a: L._top3_report([ev[i]["top3"] for i in ids], top3[a][ids]) for a in ("B", arm)},
                "verdict": L.judge(len(ids), delta, lo, hi, mse_b, dd, dday)}

    raced = lambda r: r["s"]["raced"]  # noqa: E731
    prim = [r for r in ev if raced(r)]
    out = {"profile": PROFILE, "prereg": PREREG, "production_effect": "NONE", "record_only": True,
           "dam_source": "JRA-VAN UM（private、母ごとの値はこの出力に含めない）",
           "corpus": {"horses": len(horses), "first_dirt_targets": len(targets), "unknown_non_jra_history": unknown},
           "periods": {"train_before": L.TRAIN_END, "eval_to": eval_end},
           "identification": {"train": dict(collections.Counter(r["status"] for r in train)),
                              "eval": dict(collections.Counter(r["status"] for r in ev))},
           "raced_share": {"train": round(sum(map(raced, train)) / max(1, len(train)), 4),
                           "eval": round(sum(map(raced, ev)) / max(1, len(ev)), 4)},
           "prior_top3": round(p, 5), "prior_dirt_top3": round(pd, 5), "train_raced_dams": len(tdams),
           "n_train": len(train), "n_eval": len(ev),
           "coef": {a: [round(float(x), 6) for x in b] for a, b in betas.items()},
           "primary_A3_eval_dam_raced": block(raced, "A3"),
           "secondary_A3_all_eval": block(lambda r: True, "A3"),
           "secondary_A3g_eval_dam_raced": block(raced, "A3g"),
           "audit_concentration": {"max_rows_per_dam": max(collections.Counter(r["dam"] for r in prim).values(), default=0),
                                   "top_sires": collections.Counter(r["sire"] for r in prim).most_common(5),
                                   "top_days": collections.Counter(r["date"] for r in prim).most_common(5)}}
    out["verdict"] = out["primary_A3_eval_dam_raced"]["verdict"]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", default="runtime/pedigree_corpus")
    ap.add_argument("--dam-um", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--eval-end", default=L.EVAL_END_DEFAULT)
    a = ap.parse_args(argv)
    res = run(a.corpus, json.load(open(a.dam_um, encoding="utf-8")), a.eval_end)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("verdict", "n_train", "n_eval")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
