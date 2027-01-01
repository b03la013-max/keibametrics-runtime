#!/usr/bin/env python3
"""KAP-05 研究管理：中央版の事前登録（profiles/KM_JRA_FORWARD_OOS_PREREG_*.json）と
ZAI の候補登録（runtime/jra_index_research/candidate_registry.json）の全候補を、
状態（開始前・未発火・評価中・判断可能・棄却/終了・採用・対照）と次の判断に必要なレース数で一覧にする。

記録のみ（production_effect NONE）。採否の判定はしない：各登録の promote_if/reject_if の文面から
「発火 N R」の最小値を機械で拾い、前向き凍結（runtime/jra_role_candidate_forward/*/pre_result.json）の
発火数と比べるだけ。文面に R 数が無い腕は decision_n=None（各トラッカーの規則に従う）。

  python3 runtime/analysis/jra_kap_research_inventory.py [--today 20261217]
出力：runtime/jra_kdp/research_inventory.json
"""
import argparse
import glob
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "runtime/jra_kdp/research_inventory.json"
PROFILE = "KM-JRA-KAP05-RESEARCH-INVENTORY-v1"

# 採用・終了の既知の対応（ledger と各週報で確定済みのもの。ここで新たに判定はしない）
ADOPTED = {}
# 本番に入った後、ledger の共通手順で戻したもの（profiles/KM_JRA_AUTO_ADOPTION_LEDGER.json の rolled_back）
ROLLED_BACK = {"W_PLUS_STATIC2_SAME_BUDGET": "ADOPT-20261207-WWIDTH-01 を 2026-12-26 に戻し（適用 31R：1本除外 PFS 10.39% 対 旧方式 52.93%、"
                                             "never_readopt_as_is）"}
ENDED = {"MARKET_BLIND": "reject 規則（92R・+0.217 [+0.120,+0.315]、KDP 週報 2026-12-10）"}


# 100R の棄却規則（各登録の reject_if の文面を、登録時の意味のまま機械化したもの。条件は変えない）
#   vs_control：「at 100R not better than <対照>」→ 純損益が対照以下なら棄却
#   net_change_negative：「at 100R net profit change < 0 (and PFS excl. max lower)」→ 純損益が本番を下回れば棄却候補
#   skip：SKIP_HEAVY_GOING「at 100R the skipped races' Production PFS >= Production overall」
REJECT_AT_100 = {
    "P2_KRS_HEAD_LOCAL": ("vs_control", "P2_STATIC_NEXT_CONTROL", "KM_JRA_FORWARD_OOS_PREREG_20261120.json"),
    "W_PLUS_STATIC2": ("net_change_negative", None, "KM_JRA_FORWARD_OOS_PREREG_20261120.json"),
    "W_PLUS_MARKET1": ("net_change_negative", None, "KM_JRA_FORWARD_OOS_PREREG_20261121_MARKET.json"),
    "W_PLUS_MARKET_TOP3": ("vs_control", "W_PLUS_STATIC_SAME_COUNT_CONTROL", "KM_JRA_FORWARD_OOS_PREREG_20261121_MARKET.json"),
    "P3_MARKET_TOP5": ("vs_control", "P3_STATIC_SAME_COUNT_CONTROL", "KM_JRA_FORWARD_OOS_PREREG_20261122_REVIEW1121.json"),
    "P2_MARKET_TOP3": ("vs_control", "P2_STATIC_SAME_COUNT_CONTROL", "KM_JRA_FORWARD_OOS_PREREG_20261122_REVIEW1121_P2.json"),
    "DROP_TRIFECTA": ("net_change_negative", None, "KM_JRA_FORWARD_OOS_PREREG_20261128_REVIEW1122.json"),
    "EXACTA_ONLY": ("vs_control", "DROP_TRIFECTA", "KM_JRA_FORWARD_OOS_PREREG_20261128_REVIEW1122.json"),
    "SKIP_HEAVY_GOING": ("skip", None, "KM_JRA_FORWARD_OOS_PREREG_20261122_REVIEW1121.json"),
}


def reject_verdicts():
    """jra_role_candidate_replay.evaluate_forward() の前向き集計（発走前凍結のみ）に 100R 棄却規則を当てる。"""
    import sys
    sys.path.insert(0, str(ROOT / "runtime/analysis"))
    import jra_role_candidate_replay as rc
    ev = rc.evaluate_forward()
    sm, by = ev["summary"], ev.get("by_arm") or {}
    base = sm["baseline"]
    net = lambda x: x["payout"] - x["investment"]
    out = {}
    for arm, (rule, ctrl, prereg) in REJECT_AT_100.items():
        if arm not in sm:
            continue
        a = sm[arm]
        v = {"prereg": prereg, "rule": rule, "races": a["races"], "net": net(a), "pfs": a["pfs"],
             "baseline_net": net(base), "baseline_pfs": base["pfs"],
             "venue_rule": ((by.get(arm) or {}).get("venue_rule") or {}).get("verdict")}
        if a["races"] < 100:
            v["verdict"] = "100R 未満"
        elif rule == "vs_control":
            c = sm[ctrl]
            v.update(control=ctrl, control_net=net(c), control_pfs=c["pfs"])
            v["verdict"] = "棄却条件を満たした" if net(a) <= net(c) else "継続"
        elif rule == "net_change_negative":
            v["verdict"] = "棄却条件の一部（純損益）を満たした" if net(a) < net(base) else "継続"
        elif rule == "skip":
            si, sp = base["investment"] - a["investment"], base["payout"] - a["payout"]
            v.update(skipped_investment=si, skipped_payout=sp, skipped_pfs=round(100 * sp / si, 1) if si else None)
            if si and 100 * sp / si >= base["pfs"]:
                v["verdict"] = "棄却条件を満たした"
            else:
                v["verdict"] = ("採用条件の数値は満たすが場の規則が未達（継続）" if v["venue_rule"] != "CONSISTENT_IMPROVEMENT"
                                else "採用条件を満たした（Owner 判断の登録）")
        out[arm] = v
    return out


def stage_of(arm_id):
    a = arm_id or ""
    if a.startswith(("DROP_TRIFECTA", "EXACTA_ONLY", "CAP30", "FLOOR10", "MP-", "LOWPAY_", "STRUCT_BET",
                     "CORE_ONLY_DROP", "PROTECTION_FIRST", "NEP_")):
        return "券種・券面"
    if a.startswith(("SKIP_", "NOBET")):
        return "見送り"
    if a.startswith("TRIO_"):
        return "三連複の組み方"
    if a.startswith(("P2_", "NO_HEAD", "CORE_PAIR", "HEAD_LOCAL_P2", "WP2_")):
        return "P2（2着）・組"
    if a.startswith(("P3_", "XDI_", "CHK_", "CORE_W_THIRD")) or a.endswith("_P3"):
        return "P3（3着）"
    if a.startswith(("W_", "W2_", "SOLO_W", "VENUE_KYO_W1", "ROLE_FORMATION", "KRS_TOP5")):
        return "W（頭）"
    if a.startswith(("CAND-", "ZAI", "CV", "CH_", "MISSING", "KEIBABOOK", "REV2", "C1_", "C2_", "C12",
                     "PRERATING", "primary", "secondary", "controls", "PRODUCTION")):
        return "指数・入力"
    if a.startswith(("KCP", "T3-", "P2-IDENTITY", "ASI_")):
        return "KRS・較正"
    return "その他"


def decision_n(arm):
    txt = " ".join(str(arm.get(k) or "") for k in ("promote_if", "reject_if", "evidence_rule"))
    ns = [int(x) for x in re.findall(r"(\d{2,3})\s*R", txt)]
    ns += [int(x) for x in re.findall(r"(\d{2,3})\s*(?:firing\s+)?races", txt)]
    return min(ns) if ns else None


def load_prereg():
    rows = []
    for p in sorted(glob.glob(str(ROOT / "profiles/KM_JRA_FORWARD_OOS_PREREG_*.json"))):
        d = json.loads(Path(p).read_text())
        arms = d.get("arms") or ([d["arm"]] if "arm" in d else [])
        if isinstance(arms, dict):
            arms = [dict(id=k, **v) if isinstance(v, dict) else {"id": k, "rule": v} for k, v in arms.items()]
        if not arms:  # ZAI の版登録（candidate_id）
            arms = [{"id": d.get("candidate_id") or d.get("version_name"), "kind": "ZAI_VERSION", "tracker": d.get("tracker")}]
        first = str(d.get("first_eligible_card") or d.get("first_eligible_race_date") or "").replace("-", "")[:8]
        for a in arms:
            if not isinstance(a, dict):
                a = {"id": str(a).split("（")[0].split(" ")[0].split("=")[0].strip(), "rule": str(a)}
            fallback = Path(p).stem.split("PREREG_")[-1].split("_", 1)[-1]  # 例 20261128_MARKET_BLIND → MARKET_BLIND
            rows.append({"prereg": Path(p).name, "file_status": next((x for x in (d.get("status"), (d.get("base_rule_status") or {}).get("status"))
                                              if isinstance(x, str)), None),
                         "arm": a.get("id") or fallback, "kind": a.get("kind"), "gap": a.get("gap"),
                         "tracker": a.get("tracker") or d.get("tracker"), "first_eligible": first or None,
                         "decision_n": decision_n(a), "control": "CONTROL" in str(a.get("kind") or "") or
                         "CONTROL" in str(a.get("id") or "")})
    return rows


def forward_counts():
    frozen, fired, dates = Counter(), Counter(), Counter()
    for p in glob.glob(str(ROOT / "runtime/jra_role_candidate_forward/*/pre_result.json")):
        d = json.loads(Path(p).read_text())
        rid = d.get("race_id", "")
        if not (ROOT / "runtime/results" / f"{rid}.json").exists():
            continue  # 精算済みだけ
        dates[rid.split("-")[3] if rid.count("-") >= 3 else "?"] += 1
        for k, v in (d.get("arms") or {}).items():
            frozen[k] += 1
            if isinstance(v, dict) and (v.get("tickets") or v.get("W") or v.get("P2") or v.get("P3")):
                fired[k] += 1
    return frozen, fired, dict(sorted(dates.items()))


def status(r, today):
    if r["arm"] in ADOPTED:
        return "採用", ADOPTED[r["arm"]]
    if r["arm"] in ROLLED_BACK:
        return "戻し（終了）", ROLLED_BACK[r["arm"]]
    if r["arm"] in ENDED:
        return "終了", ENDED[r["arm"]]
    if r.get("file_status") and r["file_status"].startswith(("DORMANT", "REJECT", "ENDED", "CLOSED")):
        return "休止・終了（登録ファイルの status）", r["file_status"]
    if r["control"]:
        return "対照", None
    if r["first_eligible"] and r["first_eligible"] > today:
        return "開始前", None
    if r["tracker"] and "jra_role_candidate_replay" in r["tracker"]:
        if not r["frozen"]:
            return "未凍結（開始日後に FINAL なし）", None
        if r["decision_n"] and r["fired"] >= r["decision_n"]:
            return "判断可能", None
        return "評価中", None
    return "評価中（別トラッカー）", None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--today", default="20261217")
    a = ap.parse_args()
    rows = load_prereg()
    frozen, fired, dates = forward_counts()
    for r in rows:
        r["frozen"] = frozen.get(r["arm"], 0)
        r["fired"] = fired.get(r["arm"], 0)
        r["stage"] = stage_of(r["arm"])
        r["status"], r["status_note"] = status(r, a.today)
        r["remaining_fired_races"] = (max(0, r["decision_n"] - r["fired"]) if r["decision_n"] else None)
    verdicts = reject_verdicts()
    for r in rows:
        v = verdicts.get(r["arm"])
        if v and v["prereg"] == r["prereg"] and v["verdict"] == "棄却条件を満たした":
            r["status"], r["status_note"] = "棄却", f"100R 棄却規則（{v['races']}R、純損益 {v['net']} vs {v.get('control')} {v.get('control_net')}）"
        elif v and v["prereg"] == r["prereg"] and v["verdict"].startswith("採用条件の数値"):
            r["status"], r["status_note"] = "評価中（場の規則待ち）", v["verdict"]
    reg = json.loads((ROOT / "runtime/jra_index_research/candidate_registry.json").read_text())
    reg = reg.get("candidates", reg) if isinstance(reg, dict) else reg
    reg = list(reg.values()) if isinstance(reg, dict) else reg
    zai = [{"candidate_id": c.get("candidate_id"), "status": c.get("status")} for c in reg]

    by_id = defaultdict(list)
    for r in rows:
        by_id[r["arm"]].append(r["prereg"])
    cands = [r for r in rows if not r["control"]]
    dup = {
        "same_arm_in_multiple_preregs": {k: v for k, v in by_id.items() if len(v) > 1 and k},
        "candidates_per_stage": dict(Counter(r["stage"] for r in cands).most_common()),
        "market_add_by_stage": dict(Counter(r["stage"] for r in cands
                                            if re.search(r"MKT|MARKET", r["arm"] or "") and r["stage"] != "その他")),
        "ticket_shape_same_question": sorted({r["arm"] for r in cands if r["stage"] == "券種・券面"}),
    }
    summary = {"prereg_files": len({r["prereg"] for r in rows}), "arms": len(rows), "candidates": len(cands),
               "controls": len(rows) - len(cands), "status": dict(Counter(r["status"] for r in cands).most_common()),
               "forward_settled_race_dates": dates, "zai_registry": dict(Counter(z["status"] for z in zai))}
    out = {"profile": PROFILE, "production_effect": "NONE", "today": a.today, "summary": summary,
           "duplicates": dup, "reject_at_100": verdicts, "zai_registry": zai, "arms": rows}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps({"summary": summary, "duplicates": dup, "reject_at_100": verdicts}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
