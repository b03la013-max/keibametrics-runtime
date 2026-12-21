"""CAND-ZAIW-c6f0732ede を現行 ZAI_WIN v1.2 と比べ直す（記録のみ、本番不変）。

引き継ぎ docs/reviews/JRA_HANDOFF_ZAIW_C6F0_REBASE_20261207.md（Owner 2026-12-07 第1回採否判断 ③）。
c6f0732ede の 106R の採用候補判定は旧 v1.1 相手だった。本番は 11/30 から v1.2 なので、
同じ凍結済み FINAL の入力（base_final_values、発走前に署名済み）で c6f0732ede と v1.2 の順位を並べ直す。

freeze   : FINAL ごとに 2 つの順位を runtime/jra_zaiw_rebase_v12/<race_id>/pre_result.json に書く（上書きしない）。
           c6f0732ede の式は 2026-11-14 登録（候補台帳の weights_by_surface、変更しない）。
           書いた時点で結果がすでにあれば computed_after_result=true（式と入力は発走前に固定、計算だけが結果後）。
evaluate : 公式の上位3頭が出たら result_evaluation.json（pre_result.json は書き換えない）。
summary  : 事前登録の採用条件（候補台帳 pre_registered.promotion_eligible、条件・係数は変えない）を v1.2 相手に当てはめる。
           primary = v1.2 が本番の 11/30 以降のレース。それより前（v1.1 時代）は reference として分ける。

本番の効果：なし（FINAL を読むだけ。候補は配信しない。採用は KIEP の共通手順で別に扱う）。
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import hashlib
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))
sys.path.insert(0, str(ROOT / "runtime/analysis"))
from jra_index_provenance_builder import ZAI_V12_EFFECTIVE_DATE, zai_win_value  # noqa: E402
import jra_index_research as IR  # noqa: E402
import jra_exact_verdict as X  # noqa: E402  (record-only integer re-check, #811)

OUT = "runtime/jra_zaiw_rebase_v12"
PROFILE = "KM-JRA-ZAIW-C6F0-REBASE-V12-v1"
CANDIDATE_ID = "CAND-ZAIW-c6f0732ede"
HANDOFF = "docs/reviews/JRA_HANDOFF_ZAIW_C6F0_REBASE_20261207.md"


def _sha(obj) -> str:
    return hashlib.sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def _order(scores):
    return sorted(scores, key=lambda k: (-scores[k], int(k)))


def candidate(root: Path) -> dict:
    reg = json.loads(IR.registry_path(root).read_text())
    return next(c for c in reg["candidates"] if c["candidate_id"] == CANDIDATE_ID)


def official(root: Path, rid: str) -> dict | None:
    ev = root / "runtime/jra_static_owner_forward_oos" / rid / "result_evaluation.json"
    if ev.exists():
        o = json.loads(ev.read_text())
        return {"top3": [str(x) for x in o["top3"]], "observed_at": o.get("observed_at"),
                "official_result_sha256": o.get("official_result_sha256")}
    rp = root / "runtime/results" / f"{rid}.json"
    if rp.exists():
        o = json.loads(rp.read_text()).get("official_result") or {}
        fo = o.get("finish_order") or []
        if len(fo) >= 3:
            return {"top3": [str(x) for x in fo[:3]], "observed_at": o.get("captured_at"),
                    "official_result_sha256": o.get("raw_sha256")}
    return None


def freeze_one(final_path: Path, root: Path, cand: dict | None = None) -> dict | None:
    raw = final_path.read_bytes()
    d = json.loads(raw)
    rid = d["race_id"]
    out = root / OUT / rid / "pre_result.json"
    if out.exists():
        return json.loads(out.read_text())
    cand = cand or candidate(root)
    fft = d.get("final_freeze_timestamp")
    if not fft or cand["registered_at"] >= fft:
        return None  # 式がそのレースの凍結より後に決まったものは数えない
    runners = d["final_prediction_package"]["index_provenance_replay"]["runners"]
    vals = {k: r["base_final_values"] for k, r in runners.items()}
    cond = IR._conditions(root, rid)
    if cond.get("surface") not in cand["weights_by_surface"]:
        surface_status = "SURFACE_UNKNOWN_FALLBACK_V1_1"  # 候補の登録どおり v1.1 の重みに戻る
    else:
        surface_status = "SURFACE_SPLIT"
    ch = IR.score_with(cand, vals, cond)
    v12 = {k: zai_win_value(v, "v1.2") for k, v in vals.items()}
    era = "PRIMARY_V12_PRODUCTION" if IR.race_date(rid) >= ZAI_V12_EFFECTIVE_DATE else "REFERENCE_V11_ERA"
    prod = {k: r.get("zai_win") for k, r in runners.items()}
    if era == "PRIMARY_V12_PRODUCTION":
        check = ("PRODUCTION_IS_V1_2" if all(prod[k] is not None and abs(prod[k] - v12[k]) <= 1e-6 for k in prod)
                 else "PRODUCTION_FORMULA_MISMATCH")
    else:
        check = "NOT_APPLICABLE_V11_ERA"
    off = official(root, rid)
    body = {
        "profile": PROFILE, "race_id": rid, "candidate_id": CANDIDATE_ID,
        "candidate_registered_at": cand["registered_at"],
        "candidate_weights_sha256": _sha(cand["weights_by_surface"]),
        "era": era, "production_formula_check": check, "surface": cond.get("surface"),
        "surface_status": surface_status,
        "final_file_sha256": hashlib.sha256(raw).hexdigest(), "final_freeze_timestamp": fft,
        "frozen_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "computed_after_result": off is not None,
        "inputs": "FINAL final_prediction_package.index_provenance_replay.runners[*].base_final_values (pre-race, signed)",
        "challenger_ranking": _order(ch), "champion_v1_2_ranking": _order(v12),
        "ranking_changed": _order(ch) != _order(v12), "production_effect": "NONE",
    }
    body["sha256"] = _sha(body)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(body, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return body


def _metrics(order, top3):
    rank = {h: i + 1 for i, h in enumerate(order)}
    rk = [rank.get(h, len(order) + 1) for h in top3]
    return {"winner_rank": rk[0], "top3_mean_rank": sum(rk) / 3, "winner_in_top3": rk[0] <= 3,
            "top3_in_top5": sum(r <= 5 for r in rk) / 3, "ordered_pair_top2": order[:2] == top3[:2],
            "exact_triple_top3": order[:3] == top3}


def evaluate_one(race_dir: Path, root: Path) -> dict | None:
    pre = json.loads((race_dir / "pre_result.json").read_text())
    off = official(root, pre["race_id"])
    if not off:
        return None
    top3 = off["top3"]
    body = {"profile": PROFILE, "race_id": pre["race_id"], "era": pre["era"], "surface": pre.get("surface"),
            "pre_result_sha256": pre["sha256"], "official_result_sha256": off.get("official_result_sha256"),
            "top3": top3, "result_observed_at": off.get("observed_at"),
            "computed_after_result": pre["computed_after_result"],
            "challenger": _metrics(pre["challenger_ranking"], top3),
            "champion_v1_2": _metrics(pre["champion_v1_2_ranking"], top3), "production_effect": "NONE"}
    body["sha256"] = _sha(body)
    (race_dir / "result_evaluation.json").write_text(json.dumps(body, ensure_ascii=False, indent=1) + "\n",
                                                     encoding="utf-8")
    return body


def judge(rows: list) -> dict:
    """候補台帳 pre_registered.promotion_eligible をそのまま当てはめる（条件は変えない）。"""
    if not rows:
        return {"races": 0, "verdict": "NO_DATA"}
    diff = [r["challenger"]["top3_mean_rank"] - r["champion_v1_2"]["top3_mean_rank"] for r in rows]
    rnd = random.Random(1115)
    bs = sorted(sum(rnd.choice(diff) for _ in diff) / len(diff) for _ in range(2000))
    ci = [bs[50], bs[1949]]
    keys = ["winner_rank", "top3_mean_rank", "winner_in_top3", "top3_in_top5", "ordered_pair_top2",
            "exact_triple_top3"]
    mean = {a: {k: sum(float(r[a][k]) for r in rows) / len(rows) for k in keys} for a in ("challenger", "champion_v1_2")}
    w3 = mean["challenger"]["winner_in_top3"] - mean["champion_v1_2"]["winner_in_top3"]
    strata = {}
    for r in rows:
        strata.setdefault(r.get("surface") or "UNKNOWN", []).append(
            r["challenger"]["top3_mean_rank"] - r["champion_v1_2"]["top3_mean_rank"])
    strata = {k: {"races": len(v), "paired_diff_mean": sum(v) / len(v)} for k, v in strata.items()}
    worse = [k for k, s in strata.items() if s["races"] >= 30 and s["paired_diff_mean"] > 0.3]
    conds = {"races_ge_100": len(rows) >= 100, "ci_upper_lt_0": ci[1] < 0,
             "winner_in_top3_not_worse_2pt": w3 >= -0.02, "no_surface_ge30_worse_0_3": not worse}
    if len(rows) >= 30 and ci[0] > 0:
        verdict = "REJECTED_DEGRADATION"
    elif all(conds.values()):
        verdict = "PROMOTION_ELIGIBLE_VS_V1_2"
    else:
        verdict = "CONTINUE"
    return {"races": len(rows), "paired_top3_mean_rank_diff": sum(diff) / len(diff), "ci95": ci,
            "winner_in_top3_diff": w3, "strata_surface": strata, "conditions": conds, "verdict": verdict,
            **mean, "exact_check": X.zaiw_v12_check(rows, verdict)}


def summary(root: Path) -> dict:
    rows = [json.loads(Path(p).read_text()) for p in
            sorted(glob.glob(str(root / OUT / "*" / "result_evaluation.json")))]
    prim = [r for r in rows if r["era"] == "PRIMARY_V12_PRODUCTION"]
    return {"profile": PROFILE, "candidate_id": CANDIDATE_ID, "handoff": HANDOFF,
            "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
            "primary_v12_production_races": judge(prim),
            "primary_frozen_before_result_only": judge([r for r in prim if not r["computed_after_result"]]),
            "reference_v11_era_races": judge([r for r in rows if r["era"] == "REFERENCE_V11_ERA"]),
            "note": "負＝c6f0732ede が良い。computed_after_result の行は式（11/14 登録）と入力（発走前の FINAL）が"
                    "発走前に固定、計算だけが結果後。採否は primary のみ、reference は参考。production_effect NONE",
            "production_effect": "NONE"}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["freeze", "evaluate", "summary"])
    ap.add_argument("--date", help="YYYY-MM-DD（省略時は 2026-11-15 以降の全 FINAL）")
    ap.add_argument("--root", default=str(ROOT))
    a = ap.parse_args(argv)
    root = Path(a.root)
    if a.cmd == "freeze":
        pat = a.date.replace("-", "") if a.date else "[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]"
        cand = candidate(root)
        res = [freeze_one(Path(p), root, cand) for p in
               sorted(glob.glob(str(root / f"runtime/final_artifacts/KM-JRA-*-{pat}-R*.json")))
               if IR.race_date(Path(p).stem) >= cand["forward_from_race_date"]]
        res = [r for r in res if r]
        print(json.dumps({"frozen": len(res), "ranking_changed": sum(r["ranking_changed"] for r in res),
                          "formula_mismatch": sum(r["production_formula_check"] == "PRODUCTION_FORMULA_MISMATCH"
                                                  for r in res)}))
    elif a.cmd == "evaluate":
        res = [evaluate_one(Path(p).parent, root) for p in
               sorted(glob.glob(str(root / OUT / "*" / "pre_result.json")))]
        print(json.dumps({"evaluated": sum(1 for r in res if r)}))
    else:
        print(json.dumps(summary(root), ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
