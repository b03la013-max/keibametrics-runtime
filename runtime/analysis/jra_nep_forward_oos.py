"""JRA 逆方向予測（来ない馬の識別、NEP）— 記録のみの比較 C / C' / C'' / E(C'') の前向き OOS.

引き継ぎ docs/reviews/JRA_HANDOFF_NEP_20261208.md（Owner 上濵さん 2026-12-08 13:11、ChatGPT 研究指令と
pegion_HOLE 氏の記事）。事前登録 profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_NEP.json。Production effect: NONE.

各レースで頭数 n の下位 k = floor(n/4) 頭を「来ない馬」として除外したとき、凍結済みの本番の券から
その馬を含む券を外す（MEC は作り直さない。役割・指数・券面規則は触らない）。

  NEP_STATIC_Q25        (C)   本番 Static（ZAI_WIN 順位）の下位 k 頭を除外。券は減る（予算は本番以下）
  NEP_MARKET_Q25        (C')  発走前の公式単勝人気の下位 k 頭を除外（比較の基準）
  NEP_STATB_Q25         (C'') 独立統計モデル B（jra_stat_model_shadow の登録版 SM-JRA-20261130、指数＋市場）の
                              勝率の下位 k 頭を除外
  NEP_STATB_Q25_REALLOC (E の比較版) C'' で残った券に、外した券の 100円単位を CORE の券から順に配り直し、
                              本番と同じ予算にする（除外で空いた点数を残った組合せに回す）
  NEP_MARKET_Q25_REALLOC (同上の基準版) C' で残った券に同じ配り直し（同予算の比較の基準）

D（逆方向の独立した情報による規則 NEP-W/P2/P3/ALL）と E(D) は、規則を登録日より前の開催だけで作ってから
別の版で追加する（この版には入れない）。

入力は発走前に署名された FINAL（final_ticket・static_prediction・index_provenance_replay）と、
prediction_cutoff 以前に凍結された request snapshot の公式市場だけ。結果は evaluate まで開かない。

freeze   : 開催日の FINAL ごとに runtime/jra_nep_forward_oos/<race_id>/pre_result.json を発走前に1回だけ書く。
evaluate : 公式着順が出たレースに result_evaluation.json（pre_result は変えない）。
summary  : 本番との比較（投資・払戻・PFS・最高配当除きの PFS・的中・最大ドローダウン）と、着順別の誤除外率、
           上位3頭の保持、券の削減率（数学上の値と実際の券の数を分ける）、正解の組の保持率。
reference: 結果既知の参考（登録前のレース）。判定には使わない。

禁止（引き継ぎ）：ここでの下位除外は比較のための機械的な基準であり、情報不足・人気薄・指数下位を本番の
単独の完全除外理由にするものではない。採用の扱いは OWNER_DECISION のみ（自動採用しない）。
未較正の確率による EV・Kelly は作らない。
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
for _p in ("runtime", "runtime/analysis", "runtime/jra_source_runtime"):
    if str(ROOT / _p) not in sys.path:
        sys.path.insert(0, str(ROOT / _p))

OUT = "runtime/jra_nep_forward_oos"
PROFILE = "KM-JRA-NEP-FORWARD-OOS-v1"
PREREG = "profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_NEP.json"
FIRST_ELIGIBLE_DATE = "20261212"
STATB_VERSION = "SM-JRA-20261130"   # jra_stat_model_shadow の登録版（係数は登録日より前の開催だけで決まっている）
SHARE = 4                            # k = floor(n / SHARE)
ARMS = ("NEP_STATIC_Q25", "NEP_MARKET_Q25", "NEP_STATB_Q25", "NEP_STATB_Q25_REALLOC", "NEP_MARKET_Q25_REALLOC")
BASIS = {"NEP_STATIC_Q25": "STATIC", "NEP_MARKET_Q25": "MARKET", "NEP_STATB_Q25": "STATB",
         "NEP_STATB_Q25_REALLOC": "STATB", "NEP_MARKET_Q25_REALLOC": "MARKET"}
BET_N = {"EXACTA": 2, "TRIFECTA": 3, "TRIO": 3}


def _sha(obj) -> str:
    return hashlib.sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def _ts(s):
    t = dt.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone(dt.timedelta(hours=9)))


def _int(h):
    return int(h) if str(h).isdigit() else 0


# ---------------------------------------------------------------- pre-race orders (never results)

def field(final: dict) -> list:
    rr = ((final.get("final_prediction_package") or {}).get("index_provenance_replay") or {}).get("runners") or {}
    hs = [str(h) for h in rr] or [str(h) for h in (final.get("static_prediction") or {}).get("ranking") or []]
    return sorted(set(hs), key=_int)


def static_order(final: dict) -> list | None:
    rk = [str(x) for x in (final.get("static_prediction") or {}).get("ranking") or []]
    return rk or None


def market_order(final: dict, root: Path) -> list | None:
    """発走前（prediction_cutoff 以前）の公式人気順。無ければ None。"""
    rq = root / "runtime/requests" / f"{final['race_id']}-LIVE-R1-FORMAL.json"
    if not rq.exists():
        return None
    m = (json.loads(rq.read_text()).get("source_snapshot") or {}).get("jra_official_market_observation") or {}
    try:
        if m.get("status") != "PASS" or _ts(m["captured_at"]) > _ts(final["prediction_cutoff"]):
            return None
    except (KeyError, TypeError, ValueError):
        return None
    rs = [r for r in m.get("runners") or [] if isinstance(r.get("popularity_rank"), int)]
    return [str(r["runner_id"]) for r in sorted(rs, key=lambda r: r["popularity_rank"])] or None


def statb_order(final: dict, root: Path, now: dt.datetime) -> tuple[list | None, str]:
    """独立統計モデル B の勝率の高い順（登録版のみ）。使えなければ (None, 理由)。"""
    import jra_stat_model_shadow as S
    race = S.load_prerace(final, root)
    if race.get("status") != "OK":
        return None, race.get("status")
    if race.get("market_status") != "OK":
        return None, race.get("market_status")
    model = S.available_models(root).get(STATB_VERSION)
    d8 = (race.get("date") or "")
    if not S.model_usable(model, d8, now):
        return None, "STATB_MODEL_NOT_USABLE"
    p = S.win_probs(model, race).get("B")
    if not p:
        return None, "STATB_NO_PROBABILITY"
    return [h for h in sorted(p, key=lambda h: (-p[h], _int(h)))], "OK"


def excluded(order: list | None, runners: list) -> list | None:
    """順位の下位 k = floor(n/4) 頭（順位に無い出走馬は対象外＝除外しない）。"""
    if not order:
        return None
    n = len(runners)
    k = n // SHARE
    ranked = [h for h in order if h in set(runners)]
    if k < 1 or len(ranked) < n:
        return None
    return sorted(ranked[-k:], key=_int)


# ---------------------------------------------------------------- tickets

def drop_tickets(tickets: list, out: list) -> list:
    out = {int(x) for x in out}
    return [dict(t) for t in tickets if not (set(int(x) for x in t.get("selection") or []) & out)]


def realloc(kept: list, budget: int) -> list:
    """残った券に本番と同じ予算を 100円単位で配る（CORE の券から順、元の順序で1単位ずつ）。"""
    if not kept or budget <= 0:
        return []
    tk = [dict(t, stake=int(t.get("stake") or 100)) for t in kept]
    units = budget // 100 - sum(t["stake"] for t in tk) // 100
    order = sorted(range(len(tk)), key=lambda i: (tk[i].get("mec_tier") != "CORE", i))
    i = 0
    while units > 0:
        tk[order[i % len(order)]]["stake"] += 100
        units -= 1
        i += 1
    return tk


def _inv(tk):
    return sum(int(t.get("stake") or 100) for t in tk)


def arm_record(final: dict, out: list | None, realloc_to_budget: bool) -> dict | None:
    if out is None:
        return None
    prod = list((final.get("final_ticket") or {}).get("tickets") or [])
    kept = drop_tickets(prod, out)
    if realloc_to_budget:
        kept = realloc(kept, _inv(prod))
    return {"excluded": out, "tickets": kept, "investment": _inv(kept), "tickets_dropped": len(prod) - len(kept),
            "skipped": not kept}


def build(final: dict, root: Path, now: dt.datetime) -> dict:
    runners = field(final)
    prod = list((final.get("final_ticket") or {}).get("tickets") or [])
    so, mo = static_order(final), market_order(final, root)
    bo, bstat = statb_order(final, root, now)
    orders = {"STATIC": so, "MARKET": mo, "STATB": bo}
    ex = {b: excluded(o, runners) for b, o in orders.items()}
    body = {"profile": PROFILE, "prereg": PREREG, "race_id": final["race_id"], "final_sha256": final.get("sha256"),
            "scheduled_post_at": final.get("scheduled_post_at"), "frozen_at": now.isoformat(),
            "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "production_effect": "NONE", "record_only": True,
            "field": runners, "k": len(runners) // SHARE,
            "orders": orders, "statb_status": bstat, "statb_version": STATB_VERSION,
            "production": {"tickets": prod, "investment": _inv(prod), "no_bet": not prod},
            "arms": {}}
    for a in ARMS:
        body["arms"][a] = arm_record(final, ex[BASIS[a]], a.endswith("_REALLOC")) if prod else None
    body["sha256"] = _sha(body)
    return body


def freeze(date: str, root: Path = ROOT, now: dt.datetime | None = None) -> list:
    """発走前の FINAL だけを1回凍結する（既存は上書きしない、結果があるレースは凍結しない）。"""
    now = now or dt.datetime.now(dt.timezone.utc)
    d8 = date.replace("-", "")
    made = []
    for p in sorted(glob.glob(str(root / f"runtime/final_artifacts/KM-JRA-*-{d8}-R*.json"))):
        final = json.loads(Path(p).read_text())
        rid = final.get("race_id") or Path(p).stem
        dst = root / OUT / rid / "pre_result.json"
        if dst.exists() or (root / "runtime/results" / f"{rid}.json").exists():
            continue
        try:
            if now >= _ts(final["scheduled_post_at"]):
                continue
        except (KeyError, TypeError, ValueError):
            continue
        body = build(final, root, now)
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(json.dumps(body, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        made.append(rid)
    return made


# ---------------------------------------------------------------- evaluation (after the result)

def _settle(final: dict, tickets: list, official: dict) -> tuple[int, int]:
    if not tickets:
        return 0, 0
    from jra_production_postresult import settle_final
    f = dict(final)
    f["final_ticket"] = {**(final.get("final_ticket") or {}), "tickets": tickets, "total_investment": _inv(tickets)}
    s = settle_final(f, official)
    return int(s.get("effective_investment", s.get("total_investment", 0)) or 0), int(s.get("total_payout", 0) or 0)


def _math_reduction(n: int, k: int) -> dict:
    perm = lambda m, r: 0 if m < r else __import__("math").perm(m, r)
    comb = lambda m, r: 0 if m < r else __import__("math").comb(m, r)
    return {"EXACTA": round(1 - perm(n - k, 2) / perm(n, 2), 4) if perm(n, 2) else None,
            "TRIFECTA": round(1 - perm(n - k, 3) / perm(n, 3), 4) if perm(n, 3) else None,
            "TRIO": round(1 - comb(n - k, 3) / comb(n, 3), 4) if comb(n, 3) else None}


def evaluate_pre(pre: dict, final: dict, official: dict) -> dict:
    order = [str(x) for x in official.get("finish_order") or []]
    top3 = order[:3]
    pinv, ppay = _settle(final, pre["production"]["tickets"], official)
    rec = {"race_id": pre["race_id"], "top3": top3, "k": pre["k"], "n": len(pre["field"]),
           "production": {"investment": pinv, "payout": ppay, "tickets": len(pre["production"]["tickets"])},
           "math_reduction": _math_reduction(len(pre["field"]), pre["k"]), "arms": {}}
    for a, arm in pre["arms"].items():
        if not arm:
            rec["arms"][a] = None
            continue
        inv, pay = _settle(final, arm["tickets"], official)
        out = set(arm["excluded"])
        rec["arms"][a] = {"investment": inv, "payout": pay, "tickets": len(arm["tickets"]),
                          "misexcluded": [int(h in out) for h in top3], "top3_all_kept": not (set(top3) & out),
                          "winning_combo_kept": (pay > 0) if ppay > 0 else None}
    return rec


def evaluate(root: Path = ROOT) -> int:
    n = 0
    for p in sorted(glob.glob(str(root / OUT / "*" / "pre_result.json"))):
        pre = json.loads(Path(p).read_text())
        dst = Path(p).parent / "result_evaluation.json"
        rp = root / "runtime/results" / f"{pre['race_id']}.json"
        if dst.exists() or not rp.exists() or not pre["production"]["tickets"]:
            continue
        official = json.loads(rp.read_text())["official_result"]
        seen = official.get("captured_at")
        if not seen or _ts(pre["frozen_at"]) >= _ts(seen):
            continue  # 結果より前に凍結したものだけを前向きに数える
        final = json.loads((root / "runtime/final_artifacts" / f"{pre['race_id']}.json").read_text())
        body = {"profile": PROFILE, "pre_result_sha256": pre["sha256"], "result_observed_at": seen,
                **evaluate_pre(pre, final, official), "production_effect": "NONE"}
        body["sha256"] = _sha(body)
        dst.write_text(json.dumps(body, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        n += 1
    return n


def aggregate(recs: list) -> dict:
    """本番と各案の集計（同じレースの対）。recs は evaluate_pre の結果（レースの順）。"""
    def stats(side):
        inv = pay = 0
        pays, cum, peak, mdd, hits = [], 0, 0, 0, 0
        for r in recs:
            x = r["production"] if side == "PRODUCTION" else (r["arms"].get(side) or r["production"])
            inv += x["investment"]; pay += x["payout"]; pays.append(x["payout"]); hits += x["payout"] > 0
            cum += x["payout"] - x["investment"]; peak = max(peak, cum); mdd = max(mdd, peak - cum)
        mx = max(pays) if pays else 0
        return {"races": len(recs), "investment": inv, "payout": pay, "pfs": round(pay / inv * 100, 2) if inv else None,
                "pfs_excl_max_payout": round((pay - mx) / inv * 100, 2) if inv else None,
                "hit_races": hits, "max_drawdown": mdd}
    out = {"PRODUCTION": stats("PRODUCTION")}
    for a in ARMS:
        live = [r for r in recs if r["arms"].get(a)]
        s = stats(a)
        s["fired_races"] = len(live)
        if live:
            mis = [sum(r["arms"][a]["misexcluded"][i] for r in live) / len(live) for i in range(3)]
            s["misexclusion_rate"] = {"1着": round(mis[0], 4), "2着": round(mis[1], 4), "3着": round(mis[2], 4)}
            s["top3_all_kept_rate"] = round(sum(r["arms"][a]["top3_all_kept"] for r in live) / len(live), 4)
            pt = sum(r["production"]["tickets"] for r in live)
            s["ticket_reduction_actual"] = round(1 - sum(r["arms"][a]["tickets"] for r in live) / pt, 4) if pt else None
            ph = [r for r in live if r["arms"][a]["winning_combo_kept"] is not None]
            s["winning_combo_kept_rate"] = round(sum(r["arms"][a]["winning_combo_kept"] for r in ph) / len(ph), 4) if ph else None
            s["production_hit_races_in_fired"] = len(ph)
            mr = [r["math_reduction"] for r in live]
            s["ticket_reduction_math_mean"] = {b: round(sum(m[b] for m in mr if m[b] is not None) / len(mr), 4)
                                               for b in BET_N}
        out[a] = s
    return out


def summary(root: Path = ROOT, first_date: str = FIRST_ELIGIBLE_DATE) -> dict:
    recs = []
    for p in sorted(glob.glob(str(root / OUT / "*" / "result_evaluation.json"))):
        r = json.loads(Path(p).read_text())
        if r["race_id"].split("-")[3] >= first_date:
            recs.append(r)
    return {"profile": PROFILE, "prereg": PREREG, "classification": "FORWARD_OOS (frozen before result)",
            "note": "30R 未満は判定しない。有意差の主張は 100R 以上", "summary": aggregate(recs)}


def reference(root: Path = ROOT, before: str = FIRST_ELIGIBLE_DATE) -> dict:
    """結果既知の参考（登録前の精算済みレース）。統計モデル B は登録版が使える 12/01 以降だけ。判定に使わない。"""
    recs = []
    for p in sorted(glob.glob(str(root / "runtime/final_artifacts/KM-JRA-*-2026????-R*.json"))):
        rid = Path(p).stem
        if rid.split("-")[3] >= before:
            continue
        rp = root / "runtime/results" / f"{rid}.json"
        if not rp.exists():
            continue
        final = json.loads(Path(p).read_text())
        if not (final.get("final_ticket") or {}).get("tickets"):
            continue
        try:
            now = _ts(final["scheduled_post_at"]) - dt.timedelta(minutes=1)
            pre = build(final, root, now)
            rec = evaluate_pre(pre, final, json.loads(rp.read_text())["official_result"])
        except Exception:  # noqa: BLE001 - 精算できないレースは参考から外す
            continue
        recs.append(rec)
    return {"profile": PROFILE + "-REFERENCE", "known_result": True, "decision_use": "NONE（結果既知の参考）",
            "before": before, "races": len(recs), "summary": aggregate(recs)}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["freeze", "evaluate", "summary", "reference"])
    ap.add_argument("--date", help="YYYY-MM-DD")
    ap.add_argument("--root", default=str(ROOT))
    a = ap.parse_args(argv)
    root = Path(a.root)
    if a.cmd == "freeze":
        if a.date.replace("-", "") < FIRST_ELIGIBLE_DATE:
            print(json.dumps({"frozen": 0, "note": "before first eligible date"}))
            return 0
        print(json.dumps({"frozen": freeze(a.date, root)}))
    elif a.cmd == "evaluate":
        print(json.dumps({"evaluated": evaluate(root)}))
    elif a.cmd == "summary":
        print(json.dumps(summary(root), ensure_ascii=False, indent=1))
    else:
        print(json.dumps(reference(root), ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
