"""JRA 欠損指数（Art.3 DCR 情報不足）の扱い — 記録のみの候補 Missing-A/B/C の前向き OOS.

引き継ぎ docs/reviews/JRA_HANDOFF_KMI_MISSING_20261207.md（国際版 KMI INT-C v1.1 §5、Owner 2026-12-07 12:19）。
事前登録 profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_MISSING.json。Production effect: NONE.

本番（Production）は情報不足の基礎指数を value = 50 + (raw-50) x DCR で 50 へ縮め、その 50 付近の値が
TPI の弱点ペナルティ weak = 0.40 max(0,60-l1) + 0.20 max(0,65-l2)（主要指数の低い2つ）にも入る。

  Production : 50 へ縮小                     / 弱点ペナルティ現行
  MISSING_A  : 出走馬の平均へ縮小             / 現行
  MISSING_B  : 50 へ縮小                     / 情報不足の指数を l1・l2 の候補から除外
  MISSING_C  : 出走馬の平均へ縮小             / 情報不足の指数を除外

すべて FINAL の final_prediction_package.index_provenance_replay（発走前に凍結・署名済み）だけから
決定的に再計算する（ネットワーク・結果は読まない）。raw は value と dcr から逆算する
（raw = 50 + (value-50)/dcr、dcr = 0 なら raw は不明で候補値は平均そのもの）。
「出走馬の平均」= 同じレースでその指数が情報不足でない馬の値の平均（2頭未満なら 50 = 本番どおり）。
再計算した Production の ZAI_WIN・T3I・TPI が FINAL の記録と一致しないレースは PARITY_FAILED で除外。

freeze   : 開催日の FINAL ごとに4つの順位（ZAI_WIN=W・ZAI_PLACE=P2・T3I=P3）を
           runtime/jra_missing_index_forward_oos/<race_id>/pre_result.json に書く（上書きしない）。
evaluate : 公式着順が出たレースに result_evaluation.json（pre_result は変えない）。
summary  : 本番との対の差（ZAI_WIN の上位3着平均順位、T3I の上位3着平均順位、勝ち馬の対数損失、
           同予算の券の回収率）と bootstrap 95% 区間。
reference: 結果既知の参考（登録前のレース）。レース内の A/E と条件付きロジット。判定には使わない。
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import hashlib
import json
import math
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
for _p in ("runtime", "runtime/analysis"):
    if str(ROOT / _p) not in sys.path:
        sys.path.insert(0, str(ROOT / _p))
from jra_index_provenance_builder import zai_formula_version, zai_place_value, zai_win_value  # noqa: E402

OUT = "runtime/jra_missing_index_forward_oos"
PROFILE = "KM-JRA-MISSING-INDEX-FORWARD-OOS-v1"
PREREG = "profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_MISSING.json"
FIRST_ELIGIBLE_DATE = "20261212"
INSUFFICIENT = "INFORMATION_INSUFFICIENT_DCR_ART3"
MAJOR = ("HPI", "SSI", "CFI", "RFI", "TRI", "PRI")  # mapping v1.0 weak_penalty_major_indices
ARMS = ("PRODUCTION", "MISSING_A", "MISSING_B", "MISSING_C")
CANDIDATES = ARMS[1:]
# 勝ち馬の対数損失に使う softmax の温度（ZAI_WIN 1点あたり）。登録日（2026-12-07）より前の精算済みレースで
# Production の ZAI_WIN だけから決めた固定値（reference --fit-temperature）。登録後は変えない。
SOFTMAX_BETA = 0.15
PARITY_TOL = 1e-3


def _sha(obj) -> str:
    return hashlib.sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def _order(scores):
    return sorted(scores, key=lambda k: (-scores[k], int(k) if str(k).isdigit() else k))


def _clamp(x):
    return min(100.0, max(0.0, x))


def insufficient_map(runners):
    """runner -> {index: dcr} for indices recorded as INFORMATION_INSUFFICIENT_DCR_ART3."""
    out = {}
    for rid, r in runners.items():
        m = {}
        for idx, t in (r.get("base_index_trace") or {}).items():
            if (t or {}).get("information_status") == INSUFFICIENT:
                m[idx] = float(t.get("dcr") or 0.0)
        out[rid] = m
    return out


def arm_values(runners, arm):
    """Base values per runner for the arm (A/C move the shrink target from 50 to the informed field mean)."""
    base = {rid: {k: float(v) for k, v in r["base_final_values"].items()} for rid, r in runners.items()}
    if arm in ("PRODUCTION", "MISSING_B"):
        return base
    ins = insufficient_map(runners)
    out = {rid: dict(v) for rid, v in base.items()}
    indices = sorted({i for m in ins.values() for i in m})
    for idx in indices:
        informed = [base[rid][idx] for rid in base if idx not in ins[rid] and idx in base[rid]]
        if len(informed) < 2:
            continue  # 平均が作れない → 本番どおり 50
        mean = sum(informed) / len(informed)
        for rid, m in ins.items():
            if idx not in m:
                continue
            dcr = m[idx]
            if dcr > 1e-9:
                raw = 50.0 + (base[rid][idx] - 50.0) / dcr
                out[rid][idx] = _clamp(mean + (raw - mean) * dcr)
            else:
                out[rid][idx] = _clamp(mean)
    return out


def weak_penalty(vals, excluded=()):
    pool = sorted(vals[x] for x in MAJOR if x in vals and x not in excluded)
    if not pool:
        return 0.0
    w = 0.40 * max(0.0, 60.0 - pool[0])
    if len(pool) >= 2:
        w += 0.20 * max(0.0, 65.0 - pool[1])
    return w


def derived(race_id, runners, arm):
    """ZAI_WIN / ZAI_PLACE / TPI / T3I per runner, same formulas as jra_index_provenance_builder."""
    vals = arm_values(runners, arm)
    ins = insufficient_map(runners)
    ver = zai_formula_version(race_id)
    out = {}
    for rid, r in runners.items():
        v = vals[rid]
        excl = tuple(ins[rid]) if arm in ("MISSING_B", "MISSING_C") else ()
        weak = weak_penalty(v, excl)
        tpi_base = (v["HPI"]*.15 + v["SSI"]*.14 + v["CFI"]*.10 + v["RFI"]*.10 + v["BVI"]*.05 + v["JTI"]*.06 +
                    v["CSI"]*.05 + v["TRI"]*.07 + v["BWI"]*.06 + v["GCI"]*.08 + v["PRI"]*.08 + v["KGI"]*.06)
        tpi = 50.0 + (tpi_base - weak - 50.0) * float(r["dcr_factor"])
        zw, zp = zai_win_value(v, ver), zai_place_value(v, ver)
        t3i = zp*.35 + tpi*.20 + v["RFI"]*.15 + v["PRI"]*.10 + v["GCI"]*.08 + v["CFI"]*.07 + v["VMI"]*.05
        out[rid] = {"ZAI_WIN": zw, "ZAI_PLACE": zp, "TPI": tpi, "T3I": t3i, "weak": weak}
    return out


def parity(runners, prod):
    bad = []
    for rid, r in runners.items():
        for k, stored in (("ZAI_WIN", "zai_win"), ("T3I", "t3i"), ("TPI", "tpi_final")):
            if r.get(stored) is None or abs(prod[rid][k] - float(r[stored])) > PARITY_TOL:
                bad.append(f"{rid}:{k}")
    return bad


def rankings(race_id, runners):
    res = {}
    for arm in ARMS:
        d = derived(race_id, runners, arm)
        res[arm] = {"W": _order({k: x["ZAI_WIN"] for k, x in d.items()}),
                    "P2": _order({k: x["ZAI_PLACE"] for k, x in d.items()}),
                    "P3": _order({k: x["T3I"] for k, x in d.items()}),
                    "zai_win": {k: round(x["ZAI_WIN"], 6) for k, x in d.items()}}
    return res


def freeze_one(final_path: Path, root: Path) -> dict | None:
    raw = final_path.read_bytes()
    d = json.loads(raw)
    rid = d["race_id"]
    out = root / OUT / rid / "pre_result.json"
    if out.exists():
        return json.loads(out.read_text())
    runners = ((d.get("final_prediction_package") or {}).get("index_provenance_replay") or {}).get("runners")
    if not runners:
        return None
    prod = derived(rid, runners, "PRODUCTION")
    bad = parity(runners, prod)
    ins = insufficient_map(runners)
    body = {
        "profile": PROFILE, "race_id": rid, "prereg": PREREG,
        "final_file_sha256": hashlib.sha256(raw).hexdigest(),
        "final_freeze_timestamp": d.get("final_freeze_timestamp"),
        "scheduled_post_at": d.get("scheduled_post_at"),
        "frozen_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "inputs": "FINAL final_prediction_package.index_provenance_replay.runners[*] (base_final_values, base_index_trace.information_status/dcr, dcr_factor); pre-race, signed",
        "status": "PARITY_FAILED" if bad else "OK", "parity_mismatch": bad[:20],
        "static_ranking": [str(x) for x in (d.get("static_prediction") or {}).get("ranking") or []],
        "no_bet": bool((d.get("final_ticket") or {}).get("no_bet")),
        "uncertainty": {"runners_with_insufficient_index": sum(1 for m in ins.values() if m),
                        "insufficient_index_count": {k: len(m) for k, m in ins.items()},
                        "insufficient_major_count": {k: sum(1 for i in m if i in MAJOR) for k, m in ins.items()},
                        "dcr_factor": {k: r.get("dcr_factor") for k, r in runners.items()}},
        "production_effect": "NONE",
    }
    if not bad:
        body["rankings"] = rankings(rid, runners)
        body["changed"] = {a: {c: body["rankings"][a][c] != body["rankings"]["PRODUCTION"][c] for c in ("W", "P2", "P3")}
                           for a in CANDIDATES}
    body["sha256"] = _sha(body)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(body, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return body


def _softmax_logloss(scores, winner, beta=SOFTMAX_BETA):
    m = max(scores.values())
    z = sum(math.exp(beta * (s - m)) for s in scores.values())
    return -(beta * (scores[winner] - m) - math.log(z))


def tickets(r):
    """同予算の券（各案 200円）：馬単 W1→P2最上位(W1以外) 100円 + 3連複 {W1, P2最上位, P3最上位(前2頭以外)} 100円."""
    w1 = r["W"][0]
    p2 = next(x for x in r["P2"] if x != w1)
    p3 = next(x for x in r["P3"] if x not in (w1, p2))
    return {"EXACTA": [w1, p2], "TRIO": sorted([w1, p2, p3], key=int)}


def _metrics(r, top3, payouts):
    def mean_rank(order):
        pos = {h: i + 1 for i, h in enumerate(order)}
        return sum(pos.get(h, len(order) + 1) for h in top3) / 3
    pos_w = {h: i + 1 for i, h in enumerate(r["W"])}
    tk = tickets(r)
    pay = 0

    def entries(bet):
        e = payouts.get(bet) or []
        return [x for x in (e if isinstance(e, list) else [e]) if isinstance(x, dict)]
    for ex in entries("EXACTA"):  # 同着は複数行
        if [str(x) for x in ex.get("selection") or []] == tk["EXACTA"]:
            pay += int(ex.get("per_100_yen") or 0)
    for tr in entries("TRIO"):
        if sorted(str(x) for x in tr.get("selection") or []) == sorted(tk["TRIO"]):
            pay += int(tr.get("per_100_yen") or 0)
    return {"w_top3_mean_rank": mean_rank(r["W"]), "p3_top3_mean_rank": mean_rank(r["P3"]),
            "winner_rank": pos_w.get(top3[0], len(r["W"]) + 1), "winner_in_top3": pos_w.get(top3[0], 99) <= 3,
            "winner_logloss": _softmax_logloss(r["zai_win"], top3[0]) if top3[0] in r["zai_win"] else None,
            "tickets": tk, "investment": 200, "payout": pay}


def evaluate_one(race_dir: Path, root: Path) -> dict | None:
    pre = json.loads((race_dir / "pre_result.json").read_text())
    if pre.get("status") != "OK":
        return None
    res = root / "runtime/results" / f"{pre['race_id']}.json"
    if not res.exists():
        return None
    o = json.loads(res.read_text())["official_result"]
    order = [str(x) for x in o.get("finish_order") or []]
    if len(order) < 3:
        return None
    top3 = order[:3]
    observed = o.get("captured_at")
    body = {"profile": PROFILE, "race_id": pre["race_id"], "pre_result_sha256": pre["sha256"],
            "official_result_sha256": o.get("raw_sha256"), "top3": top3, "result_observed_at": observed,
            "freeze_before_result": bool(observed) and str(pre.get("final_freeze_timestamp") or "9") < str(observed),
            "arms": {a: _metrics(pre["rankings"][a], top3, o.get("payouts") or {}) for a in ARMS},
            "production_effect": "NONE"}
    body["sha256"] = _sha(body)
    (race_dir / "result_evaluation.json").write_text(json.dumps(body, ensure_ascii=False, indent=1) + "\n",
                                                     encoding="utf-8")
    return body


def _ci(diff, seed=1212):
    rnd = random.Random(seed)
    bs = sorted(sum(rnd.choice(diff) for _ in diff) / len(diff) for _ in range(4000))
    return [bs[100], bs[3899]]


def summary(root: Path, first_date: str = FIRST_ELIGIBLE_DATE) -> dict:
    rows = []
    for p in sorted(glob.glob(str(root / OUT / "*" / "result_evaluation.json"))):
        r = json.loads(Path(p).read_text())
        d8 = r["race_id"].split("-")[3]
        if r.get("freeze_before_result") and d8 >= first_date:
            rows.append(r)
    out = {"profile": PROFILE, "prereg": PREREG, "races": len(rows), "first_eligible_date": first_date,
           "checkpoint": next((c for c in (300, 100, 30) if len(rows) >= c), "PRE_30"), "arms": {}}
    if not rows:
        return out
    for arm in ARMS:
        m = [r["arms"][arm] for r in rows]
        inv, pay = sum(x["investment"] for x in m), sum(x["payout"] for x in m)
        out["arms"][arm] = {"w_top3_mean_rank": sum(x["w_top3_mean_rank"] for x in m) / len(m),
                            "p3_top3_mean_rank": sum(x["p3_top3_mean_rank"] for x in m) / len(m),
                            "winner_in_top3": sum(x["winner_in_top3"] for x in m) / len(m),
                            "winner_logloss": sum(x["winner_logloss"] for x in m) / len(m),
                            "investment": inv, "payout": pay, "roi": pay / inv if inv else None}
    for arm in CANDIDATES:
        blk = {}
        for k in ("w_top3_mean_rank", "p3_top3_mean_rank", "winner_logloss"):
            diff = [r["arms"][arm][k] - r["arms"]["PRODUCTION"][k] for r in rows]
            blk[k] = {"mean": sum(diff) / len(diff), "ci95": _ci(diff)}
        payd = [(r["arms"][arm]["payout"] - r["arms"]["PRODUCTION"]["payout"]) / 200 for r in rows]
        blk["roi_diff"] = {"mean": sum(payd) / len(payd), "ci95": _ci(payd)}
        out["arms"][arm]["paired_vs_production"] = blk
    out["note"] = "負の差 = 候補が良い（順位・対数損失）。roi_diff は正が良い。100R 未満で有意を主張しない"
    return out


# ---------------------------------------------------------------- 結果既知の参考（判定に使わない）
def reference(root: Path, before: str = "20261207") -> dict:
    """登録前の精算済みレース：レース内の A/E（1/N 基準と Production ZAI_WIN の softmax 基準）、
    条件付きロジット（ZAI_WIN と主要指数の情報不足数）、候補の対の差。"""
    import numpy as np
    races = []
    for fp in sorted(glob.glob(str(root / "runtime/final_artifacts/KM-JRA-*.json"))):
        rid = Path(fp).stem
        parts = rid.split("-")
        if len(parts) < 5 or parts[3] >= before:
            continue
        res = root / "runtime/results" / f"{rid}.json"
        if not res.exists():
            continue
        d = json.loads(Path(fp).read_text())
        runners = ((d.get("final_prediction_package") or {}).get("index_provenance_replay") or {}).get("runners")
        o = json.loads(res.read_text()).get("official_result") or {}
        order = [str(x) for x in o.get("finish_order") or []]
        if not runners or len(order) < 3 or order[0] not in runners:
            continue
        prod = derived(rid, runners, "PRODUCTION")
        if parity(runners, prod):
            continue
        races.append((rid, runners, order, o.get("payouts") or {}))
    # temperature fit on Production only
    def nll(beta):
        t = 0.0
        for rid, runners, order, _ in races:
            sc = {k: float(r["zai_win"]) for k, r in runners.items()}
            t += _softmax_logloss(sc, order[0], beta)
        return t / max(1, len(races))
    grid = [round(0.05 * i, 2) for i in range(1, 21)]
    fit = min(grid, key=nll)
    # A/E by insufficient-major count
    groups = {}
    X, Y, G = [], [], []
    for gi, (rid, runners, order, _) in enumerate(races):
        sc = {k: float(r["zai_win"]) for k, r in runners.items()}
        m = max(sc.values())
        z = sum(math.exp(SOFTMAX_BETA * (s - m)) for s in sc.values())
        ins = insufficient_map(runners)
        mean = sum(sc.values()) / len(sc)
        sd = (sum((s - mean) ** 2 for s in sc.values()) / len(sc)) ** 0.5 or 1.0
        for k in runners:
            nm = sum(1 for i in ins[k] if i in MAJOR)
            key = "0" if nm == 0 else "1" if nm == 1 else "2+"
            g = groups.setdefault(key, {"runners": 0, "wins": 0, "exp_1n": 0.0, "exp_model": 0.0})
            g["runners"] += 1
            g["wins"] += int(k == order[0])
            g["exp_1n"] += 1 / len(runners)
            g["exp_model"] += math.exp(SOFTMAX_BETA * (sc[k] - m)) / z
            X.append([(sc[k] - mean) / sd, nm])
            Y.append(int(k == order[0]))
            G.append(gi)
    for g in groups.values():
        g["ae_1n"] = round(g["wins"] / g["exp_1n"], 3) if g["exp_1n"] else None
        g["ae_model"] = round(g["wins"] / g["exp_model"], 3) if g["exp_model"] else None
        g["exp_1n"], g["exp_model"] = round(g["exp_1n"], 2), round(g["exp_model"], 2)
    X, Y, G = np.array(X, float), np.array(Y, float), np.array(G)
    b = np.zeros(X.shape[1])
    for _ in range(50):
        eta = X @ b
        grad = np.zeros_like(b)
        H = np.zeros((len(b), len(b)))
        for gi in np.unique(G):
            idx = G == gi
            e = np.exp(eta[idx] - eta[idx].max())
            p = e / e.sum()
            xs = X[idx]
            xbar = p @ xs
            grad += Y[idx] @ xs - Y[idx].sum() * xbar
            H -= (xs * p[:, None]).T @ xs - np.outer(xbar, xbar) * 1.0
        step = np.linalg.solve(-H, grad)
        b += step
        if np.abs(step).max() < 1e-8:
            break
    se = np.sqrt(np.diag(np.linalg.inv(-H)))
    clogit = {"features": ["ZAI_WIN（レース内標準化）", "情報不足の主要指数の数"],
              "coef": [round(float(x), 4) for x in b],
              "ci95": [[round(float(b[i] - 1.96 * se[i]), 4), round(float(b[i] + 1.96 * se[i]), 4)] for i in range(len(b))]}
    # paired candidate deltas (known result)
    deltas = {a: {"w_top3_mean_rank": [], "p3_top3_mean_rank": [], "winner_logloss": [], "roi": []} for a in CANDIDATES}
    changed = {a: {"W": 0, "P3": 0} for a in CANDIDATES}
    inv = {a: 0 for a in ARMS}
    pay = {a: 0 for a in ARMS}
    for rid, runners, order, payouts in races:
        rk = rankings(rid, runners)
        met = {a: _metrics(rk[a], order[:3], payouts) for a in ARMS}
        for a in ARMS:
            inv[a] += 200
            pay[a] += met[a]["payout"]
        for a in CANDIDATES:
            for k in ("w_top3_mean_rank", "p3_top3_mean_rank", "winner_logloss"):
                deltas[a][k].append(met[a][k] - met["PRODUCTION"][k])
            deltas[a]["roi"].append((met[a]["payout"] - met["PRODUCTION"]["payout"]) / 200)
            changed[a]["W"] += rk[a]["W"][:3] != rk["PRODUCTION"]["W"][:3]
            changed[a]["P3"] += rk[a]["P3"][:3] != rk["PRODUCTION"]["P3"][:3]
    cand = {a: {k: {"mean": round(sum(v) / len(v), 4), "ci95": [round(x, 4) for x in _ci(v)]}
                for k, v in deltas[a].items()} for a in CANDIDATES} if races else {}
    for a in CANDIDATES:
        if races:
            cand[a]["top3_changed_races"] = changed[a]
    return {"profile": PROFILE + "-REFERENCE", "known_result": True, "decision_use": "NONE（結果既知の参考）",
            "races": len(races), "before": before, "softmax_beta_fit_on_production": fit,
            "softmax_beta_registered": SOFTMAX_BETA,
            "ae_by_insufficient_major_count": groups, "conditional_logit": clogit,
            "candidates_vs_production": cand,
            "same_budget_roi": {a: round(pay[a] / inv[a], 4) if inv[a] else None for a in ARMS}}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["freeze", "evaluate", "summary", "reference"])
    ap.add_argument("--date", help="YYYY-MM-DD")
    ap.add_argument("--root", default=str(ROOT))
    a = ap.parse_args(argv)
    root = Path(a.root)
    if a.cmd == "freeze":
        d8 = a.date.replace("-", "")
        if d8 < FIRST_ELIGIBLE_DATE:
            print(json.dumps({"frozen": 0, "note": "before first eligible date"}))
            return 0
        res = [freeze_one(Path(p), root) for p in
               sorted(glob.glob(str(root / f"runtime/final_artifacts/KM-JRA-*-{d8}-R*.json")))]
        res = [r for r in res if r]
        print(json.dumps({"frozen": len(res), "parity_failed": sum(r["status"] != "OK" for r in res)}))
    elif a.cmd == "evaluate":
        res = [evaluate_one(Path(p).parent, root) for p in
               sorted(glob.glob(str(root / OUT / "*" / "pre_result.json")))]
        print(json.dumps({"evaluated": sum(1 for r in res if r)}))
    elif a.cmd == "summary":
        print(json.dumps(summary(root), ensure_ascii=False))
    else:
        print(json.dumps(reference(root), ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
