"""KDP-03・04 (market / conditional finish order) and KAP-01・03 (one-step counterfactuals / drift), 中央版.

Owner 2026-11-26 22:03 (ChatGPT KDP/KSP/KAP v1.0, 中央版, 「永続的に実施してください」). RECORD ONLY / NON-PRODUCTION:
reads frozen artifacts and official results; never writes a ticket, a role, an index, a weight or a capital rule.
Nothing here is a probability, an EV or a Kelly input.

  market          KDP-03: frozen pre-result rankings of runtime/jra_conversion_challenger/forward (PROD, MARKET_BLIND,
                  MARKET_VMI, CV1, CV2) + the official pre-cutoff popularity order (POPULARITY), on the SAME settled
                  races. Primary = prereg KM_JRA_FORWARD_OOS_PREREG_20261128_MARKET_BLIND (paired top-3 mean rank).
  overlap         KDP-03: where market information enters. Structural (effective VMI weight in every derived index,
                  from the production formulas) and empirical (mean within-race Spearman of every base index with the
                  official popularity order parsed from the frozen VMI trace).
  conditional     KDP-04: Head-local P2 / Pair-local P3 arms of runtime/jra_role_candidate_forward versus their
                  same-count controls on the same races: added candidates, conditional capture
                  (2nd in P2 | winner in W; 3rd in P3 | winner in W and 2nd in P2) and paired net vs Production.
  counterfactual  KAP-01: one stage changed at a time on ONE common race set (index only / KRS only / role only /
                  ticket only). Mixed sources, so REFERENCE ONLY and never counted as forward evidence.
  drift           KAP-03: per ISO week, within-race AUC of each base index (winner; top 3), missing rate
                  (coverage_weight == 0 or an information-insufficient status), venue mix and Static winner rank.
                  Persistent decline rule fixed in DRIFT_RULE before the first run.

  python3 runtime/analysis/jra_kdp_market_counterfactual.py {market|overlap|conditional|counterfactual|drift|all}
"""
from __future__ import annotations

import argparse
import copy
import glob
import json
import random
import re
import statistics
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "runtime/jra_kdp"
PROFILE = "KM-JRA-KDP-MARKET-COUNTERFACTUAL-v1"
BASE = ["HPI", "SSI", "CFI", "RFI", "BVI", "JTI", "CSI", "TRI", "BWI", "GCI", "PRI", "KGI", "VMI"]
LIVE = ("CORE", "PROTECTED")
CONV_ARMS = ("PROD", "MARKET_BLIND", "MARKET_VMI", "CV1_SIGN_FIX", "CV2_ISO_SCALE", "POPULARITY")
# Same-count pairs registered with the role candidates (candidate, its control).
P2_PAIRS = (("P2_KRS_HEAD_LOCAL", "P2_STATIC_NEXT_CONTROL"), ("P2_MARKET_TOP3", "P2_STATIC_SAME_COUNT_CONTROL"),
            ("P2_CONDITION_RETURN", "P2_CONDITION_RETURN_STATIC_CONTROL"))
P3_PAIRS = (("P3_MARKET_TOP5", "P3_STATIC_SAME_COUNT_CONTROL"),
            ("P3_SHORTEN_SPRINT_FRONT", "P3_SHORTEN_SAME_COUNT_CONTROL"),
            ("P3_FIRST_DIRT_BIG_OUTER_FRONT", "P3_FIRST_DIRT_SAME_COUNT_CONTROL"))
# One stage changed at a time (KAP-01). Index-only arms have no tickets: rank metrics only.
STAGE_ARMS = {
    "INDEX_ONLY": ("MARKET_BLIND", "CV1_SIGN_FIX", "CV2_ISO_SCALE"),
    "KRS_ONLY": ("P2_KRS_HEAD_LOCAL", "W_PLUS_KRS_SSRW_TOP"),
    "ROLE_ONLY": ("W_PLUS_STATIC2_SAME_BUDGET", "W_PLUS_MARKET1", "P2_STATIC_NEXT_CONTROL", "P3_MARKET_TOP5"),
    "TICKET_ONLY": ("DROP_TRIFECTA", "EXACTA_ONLY", "CAP30", "MP-A", "MP-B", "MP-C"),
}
# KAP-03 rule, fixed before the first run (2026-12-10): a base index is flagged PERSISTENT_DECLINE when each of the
# last 3 weeks with >= 15 races has winner-AUC below (mean of all earlier weeks with >= 15 races) - 0.03, with at
# least 3 earlier weeks. Missing rate is flagged when each of the last 2 such weeks exceeds the earlier mean + 0.10.
DRIFT_RULE = {"min_week_races": 15, "decline_weeks": 3, "auc_drop": 0.03, "min_earlier_weeks": 3,
              "missing_weeks": 2, "missing_rise": 0.10}


def _j(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def _date(rid):
    m = re.search(r"-(\d{8})-R\d+$", rid)
    return m.group(1) if m else ""


def _venue(rid):
    m = re.search(r"KM-JRA-([A-Z]{3})-", rid)
    return m.group(1) if m else ""


def _official(rid):
    r = _j(ROOT / "runtime/results" / f"{rid}.json")
    if not r:
        return None
    o = r.get("official_result") or {}
    fo = [str(x) for x in o.get("finish_order") or []]
    return (o, fo) if len(fo) >= 3 else None


def _before(frozen_at, off):
    """True when the freeze is strictly before the official result capture (timezone aware)."""
    from datetime import datetime
    try:
        return bool(off and off[0].get("captured_at")) and \
            datetime.fromisoformat(frozen_at) < datetime.fromisoformat(off[0]["captured_at"])
    except (TypeError, ValueError):
        return False


def _boot(xs, n=4000, seed=20261210):
    if len(xs) < 2:
        return None
    rnd = random.Random(seed)
    ms = sorted(statistics.fmean(rnd.choices(xs, k=len(xs))) for _ in range(n))
    return [round(ms[int(0.025 * n)], 3), round(ms[int(0.975 * n) - 1], 3)]


def _rank_metrics(ranking, fo):
    pos = {r: i + 1 for i, r in enumerate(ranking)}
    worst = len(ranking) + 1
    t3 = [pos.get(r, worst) for r in fo[:3]]
    return {"top3_mean_rank": statistics.fmean(t3), "winner_rank": t3[0],
            "winner_top1": int(t3[0] == 1), "winner_top3": int(t3[0] <= 3),
            "top3_in_top5": sum(1 for x in t3 if x <= 5)}


def popularity_from_final(f):
    """Official pre-cutoff popularity order from the frozen VMI trace (source_fact 'popularity rank=k/n')."""
    rr = ((f.get("final_prediction_package") or {}).get("index_provenance_replay") or {}).get("runners") or {}
    pop = {}
    for rid, r in rr.items():
        for c in ((r.get("base_index_trace") or {}).get("VMI") or {}).get("components") or []:
            if c.get("feature") == "market_rank":
                m = re.search(r"popularity rank=(\d+)/", str(c.get("source_fact") or ""))
                if m:
                    pop[str(rid)] = int(m.group(1))
    return [r for r, _ in sorted(pop.items(), key=lambda x: (x[1], int(x[0])))] if len(pop) == len(rr) and pop else None


def prereg_verdict(p):
    """Rule text of KM_JRA_FORWARD_OOS_PREREG_20261123_CONVERSION / _20261128_MARKET_BLIND (read, never changed):
    reject at >= 30 races with CI lower > 0; promotion-eligible at >= 100 races with CI upper < 0 (venue rule and the
    adoption procedure still apply); otherwise evaluating."""
    n, ci = p.get("races") or 0, p.get("ci95")
    if not ci:
        return "EVALUATING"
    if n >= 30 and ci[0] > 0:
        return "REJECT_RULE_MET"
    if n >= 100 and ci[1] < 0:
        return "PROMOTION_RULE_MET_PENDING_VENUE_AND_CHAMPION_CHECK"
    return "EVALUATING"


# ---------------------------------------------------------------- KDP-03 market
def cmd_market():
    rows = []
    for p in sorted(glob.glob(str(ROOT / "runtime/jra_conversion_challenger/forward/*/pre_result.json"))):
        pre = _j(p)
        rid = pre["race_id"]
        off = _official(rid)
        if not _before(pre["frozen_at"], off):
            continue
        rk = dict(pre["rankings"])
        f = _j(ROOT / "runtime/final_artifacts" / f"{rid}.json")
        pop = popularity_from_final(f) if f else None
        if pop:
            rk["POPULARITY"] = pop
        rows.append({"race_id": rid, "date": _date(rid), "venue": _venue(rid),
                     **{a: _rank_metrics(rk[a], off[1]) for a in CONV_ARMS if a in rk}})
    common = [r for r in rows if all(a in r for a in CONV_ARMS)]
    out = {"classification": "FORWARD_OOS (frozen before result); rank metrics only, no probabilities",
           "races": len(rows), "common_races_all_arms": len(common), "arms": {}, "paired": {}}
    for a in CONV_ARMS:
        xs = [r[a] for r in common]
        out["arms"][a] = {k: round(statistics.fmean(x[k] for x in xs), 3) for k in xs[0]} if xs else {}
    for a, b in (("MARKET_BLIND", "PROD"), ("MARKET_VMI", "PROD"), ("POPULARITY", "PROD"),
                 ("MARKET_BLIND", "MARKET_VMI"), ("PROD", "POPULARITY"), ("CV1_SIGN_FIX", "PROD"),
                 ("CV2_ISO_SCALE", "PROD")):
        d = [r[a]["top3_mean_rank"] - r[b]["top3_mean_rank"] for r in common]
        w = [r[a]["winner_top3"] - r[b]["winner_top3"] for r in common]
        out["paired"][f"{a}-{b}"] = {"races": len(d), "top3_mean_rank_diff": round(statistics.fmean(d), 3) if d else None,
                                     "ci95": _boot(d), "winner_top3_diff_pts": round(100 * statistics.fmean(w), 1) if w else None}
    out["prereg_verdict"] = {a: prereg_verdict(out["paired"][f"{a}-PROD"])
                             for a in ("MARKET_BLIND", "CV1_SIGN_FIX", "CV2_ISO_SCALE")}
    out["by_week"] = {}
    for r in common:
        wk = "%d-W%02d" % date(int(r["date"][:4]), int(r["date"][4:6]), int(r["date"][6:])).isocalendar()[:2]
        out["by_week"].setdefault(wk, []).append(r)
    out["by_week"] = {k: {"races": len(v), **{a: round(statistics.fmean(x[a]["top3_mean_rank"] for x in v), 3)
                                               for a in CONV_ARMS}} for k, v in sorted(out["by_week"].items())}
    return out


# ---------------------------------------------------------------- KDP-03 overlap
def _spearman(a, b):
    n = len(a)
    if n < 3:
        return None

    def rk(v):
        o = sorted(range(n), key=lambda i: v[i])
        r = [0.0] * n
        i = 0
        while i < n:
            j = i
            while j + 1 < n and v[o[j + 1]] == v[o[i]]:
                j += 1
            for k in range(i, j + 1):
                r[o[k]] = (i + j) / 2 + 1
            i = j + 1
        return r
    ra, rb = rk(a), rk(b)
    ma, mb = statistics.fmean(ra), statistics.fmean(rb)
    sa = sum((x - ma) ** 2 for x in ra) ** 0.5
    sb = sum((x - mb) ** 2 for x in rb) ** 0.5
    return None if sa == 0 or sb == 0 else sum((x - ma) * (y - mb) for x, y in zip(ra, rb)) / (sa * sb)


def structural_vmi_weights():
    sys.path.insert(0, str(ROOT / "runtime"))
    import jra_index_provenance_builder as B
    out = {}
    for v in ("v1.1", "v1.2"):
        zw = B.ZAI_WIN_WEIGHTS[v].get("VMI", 0.0)
        zp = B.ZAI_PLACE_WEIGHTS[v].get("VMI", 0.0)
        tpi = 0.0  # TPI has no VMI term (production formula)
        sri = 0.45 * zp + 0.25 * tpi
        f3s = 0.30 * zw + 0.25 * zp + 0.25 * tpi + 0.15 * sri
        t3i_direct = 0.05
        t3i = 0.35 * zp + 0.20 * tpi + t3i_direct
        out[v] = {"ZAI_WIN": round(zw, 4), "ZAI_PLACE": round(zp, 4), "TPI": 0.0, "SRI": round(sri, 4),
                  "F3S": round(f3s, 4), "T3I": round(t3i, 4), "T3I_paths": {"direct": t3i_direct, "via_ZAI_PLACE": round(0.35 * zp, 4)},
                  "KRS_static_inputs_carrying_VMI": ["zai_win (=w_aki)", "zai_place (=p2_aki)", "t3i (=p3_aki)", "f3s (=asi)", "sri"],
                  "VMI_market_features": {"market_rank": 0.34, "market_stability": 0.24, "market_mismatch": 0.10,
                                          "expert_support": 0.18, "external_index_support": 0.14}}
    return out


def cmd_overlap(since="20261011"):
    per = defaultdict(list)
    der = defaultdict(list)
    n = 0
    for p in sorted(glob.glob(str(ROOT / "runtime/final_artifacts/KM-JRA-*.json"))):
        rid = Path(p).stem
        if _date(rid) < since:
            continue
        f = _j(p)
        pop = popularity_from_final(f) if f else None
        if not pop:
            continue
        rr = f["final_prediction_package"]["index_provenance_replay"]["runners"]
        ids = list(pop)
        prank = [-(pop.index(r) + 1) for r in ids]  # higher = more popular
        n += 1
        for idx in BASE:
            v = [float((rr[r].get("base_final_values") or {}).get(idx, 50.0)) for r in ids]
            s = _spearman(v, prank)
            if s is not None:
                per[idx].append(s)
        for key in ("zai_win", "zai_place", "t3i", "f3s", "sri", "tpi_final"):
            v = [float(rr[r].get(key) or 0.0) for r in ids]
            s = _spearman(v, prank)
            if s is not None:
                der[key.upper()].append(s)
    return {"races_with_popularity": n,
            "structural_effective_VMI_weight": structural_vmi_weights(),
            "mean_within_race_spearman_with_popularity": {
                "base": {k: round(statistics.fmean(v), 3) for k, v in sorted(per.items(), key=lambda x: -statistics.fmean(x[1]))},
                "derived": {k: round(statistics.fmean(v), 3) for k, v in der.items()}},
            "note": "Spearman of the index value with the official pre-cutoff popularity order (1 = identical order). "
                    "Explicit market features live only in VMI; a high value elsewhere is shared signal, not a formula term."}


# ---------------------------------------------------------------- KDP-04 conditional
def _roles_from_final(f):
    out = {}
    for col in ("W", "P2", "P3"):
        out[col] = {str(x["runner_id"]) for x in f.get("role_registry") or [] if x["column"] == col and x["status"] in LIVE}
    return out


def _settle(final, official, tickets=None, investment=None):
    sys.path[:0] = [str(ROOT / "runtime"), str(ROOT / "runtime/jra_source_runtime"), str(ROOT / "runtime/analysis")]
    from jra_production_postresult import settle_final
    f = final if tickets is None else {**final, "final_ticket": {**final["final_ticket"], "tickets": tickets,
                                                                          "total_investment": investment}}
    s = settle_final(f, official)
    return (s.get("effective_investment", s.get("total_investment", 0)) or 0), (s.get("total_payout", 0) or 0)


def _role_rows():
    rows = []
    for p in sorted(glob.glob(str(ROOT / "runtime/jra_role_candidate_forward/*/pre_result.json"))):
        pre = _j(p)
        rid = pre["race_id"]
        off = _official(rid)
        if not _before(pre["frozen_at"], off):
            continue
        final = _j(ROOT / "runtime/final_artifacts" / f"{rid}.json")
        if not final or not (final.get("final_ticket") or {}).get("tickets"):
            continue
        base_roles = _roles_from_final(final)
        bi, bp = _settle(final, off[0])
        row = {"race_id": rid, "top3": off[1][:3], "baseline": {"roles": base_roles, "inv": bi, "pay": bp}}
        for name, arm in (pre.get("arms") or {}).items():
            if not arm or "tickets" not in arm:
                continue
            if arm.get("skipped"):
                row[name] = {"roles": base_roles, "inv": 0, "pay": 0, "changed": True}
                continue
            roles = {c: {str(x) for x in arm.get(c) or []} for c in ("W", "P2", "P3")}
            inv, pay = _settle(final, off[0], arm["tickets"], arm["investment"])
            row[name] = {"roles": roles, "inv": inv, "pay": pay}
        rows.append(row)
    return rows


def _cond(rows, arm):
    w_ok = p2_ok = p2_n = p3_ok = p3_n = added2 = added3 = 0
    for r in rows:
        a = r.get(arm) or r["baseline"]
        R, b = a["roles"], r["baseline"]["roles"]
        t = r["top3"]
        added2 += len(R["P2"] - b["P2"])
        added3 += len(R["P3"] - b["P3"])
        if t[0] in R["W"]:
            w_ok += 1
            p2_n += 1
            if t[1] in R["P2"]:
                p2_ok += 1
                p3_n += 1
                p3_ok += t[2] in R["P3"]
    net = [((r.get(arm) or r["baseline"])["pay"] - (r.get(arm) or r["baseline"])["inv"])
           - (r["baseline"]["pay"] - r["baseline"]["inv"]) for r in rows]
    inv = sum((r.get(arm) or r["baseline"])["inv"] for r in rows)
    pay = sum((r.get(arm) or r["baseline"])["pay"] for r in rows)
    return {"races": len(rows), "added_P2": added2, "added_P3": added3,
            "winner_in_W": w_ok, "second_in_P2_given_W": f"{p2_ok}/{p2_n}",
            "second_in_P2_given_W_pct": round(100 * p2_ok / p2_n, 1) if p2_n else None,
            "third_in_P3_given_W_P2": f"{p3_ok}/{p3_n}",
            "third_in_P3_given_W_P2_pct": round(100 * p3_ok / p3_n, 1) if p3_n else None,
            "investment": inv, "payout": pay, "pfs": round(100 * pay / inv, 1) if inv else None,
            "net_vs_production_yen_per_race": round(statistics.fmean(net), 1) if net else None,
            "ci95": _boot(net)}


def cmd_conditional(rows=None):
    rows = rows if rows is not None else _role_rows()
    out = {"classification": "FORWARD_OOS (frozen before result); conditional capture is a count, not a probability",
           "races": len(rows), "baseline": _cond(rows, "baseline"), "P2": {}, "P3": {}}
    for key, pairs in (("P2", P2_PAIRS), ("P3", P3_PAIRS)):
        for cand, ctrl in pairs:
            out[key][cand] = {"candidate": _cond(rows, cand), "control": _cond(rows, ctrl), "control_name": ctrl}
    return out


# ---------------------------------------------------------------- KAP-01 counterfactual
def cmd_counterfactual(role_rows=None, market=None):
    role_rows = role_rows if role_rows is not None else _role_rows()
    mp = _j(ROOT / "runtime/jra_multi_primary/summary.json") or {}
    mp_rows = {r["race_id"]: r for r in mp.get("forward_races") or [] if r.get("status") == "EVALUATED"}
    conv = {}
    for p in glob.glob(str(ROOT / "runtime/jra_conversion_challenger/forward/*/pre_result.json")):
        pre = _j(p)
        off = _official(pre["race_id"])
        if _before(pre["frozen_at"], off):
            conv[pre["race_id"]] = {a: _rank_metrics(v, off[1]) for a, v in pre["rankings"].items()}
    ids = sorted({r["race_id"] for r in role_rows} & set(mp_rows) & set(conv))
    rr = {r["race_id"]: r for r in role_rows}
    out = {"classification": "KNOWN-RESULT REFERENCE ONLY (one stage changed at a time on one common race set; "
                             "never counted as forward evidence)", "common_races": len(ids), "stages": {}}
    for stage, arms in STAGE_ARMS.items():
        st = {}
        for arm in arms:
            if stage == "INDEX_ONLY":
                d = [conv[i][arm]["top3_mean_rank"] - conv[i]["PROD"]["top3_mean_rank"] for i in ids if arm in conv[i]]
                w = [conv[i][arm]["winner_top1"] - conv[i]["PROD"]["winner_top1"] for i in ids if arm in conv[i]]
                st[arm] = {"races": len(d), "top3_mean_rank_diff_vs_PROD": round(statistics.fmean(d), 3) if d else None,
                           "ci95": _boot(d), "winner_top1_diff_pts": round(100 * statistics.fmean(w), 1) if w else None,
                           "tickets": "none (ranking only)"}
                continue
            if arm.startswith("MP-"):
                d, inv, pay, pays = [], 0, 0, []
                for i in ids:
                    a, b = mp_rows[i].get(arm) or {}, mp_rows[i].get("production_recomputed") or {}
                    if a.get("status") == "SETTLED" and b.get("status") == "SETTLED":
                        d.append(a["profit_loss"] - b["profit_loss"])
                        inv += a["investment"]; pay += a["payout"]; pays.append(a["payout"])
            else:
                d, inv, pay, pays = [], 0, 0, []
                for i in ids:
                    r = rr[i]
                    a = r.get(arm) or r["baseline"]
                    d.append((a["pay"] - a["inv"]) - (r["baseline"]["pay"] - r["baseline"]["inv"]))
                    inv += a["inv"]; pay += a["pay"]; pays.append(a["pay"])
            pays.sort(reverse=True)
            st[arm] = {"races": len(d), "net_diff_vs_production_yen_per_race": round(statistics.fmean(d), 1) if d else None,
                       "ci95": _boot(d), "pfs": round(100 * pay / inv, 1) if inv else None,
                       "pfs_excl_top1": round(100 * (pay - pays[0]) / inv, 1) if inv and pays else None}
        out["stages"][stage] = st
    bi = sum(rr[i]["baseline"]["inv"] for i in ids)
    bp = sorted((rr[i]["baseline"]["pay"] for i in ids), reverse=True)
    out["production_on_common_races"] = {"investment": bi, "payout": sum(bp),
                                         "pfs": round(100 * sum(bp) / bi, 1) if bi else None,
                                         "pfs_excl_top1": round(100 * (sum(bp) - bp[0]) / bi, 1) if bi and bp else None}
    return out


# ---------------------------------------------------------------- KAP-03 drift
def _auc(pos, neg):
    if not pos or not neg:
        return None
    s = sum(1.0 if p > q else 0.5 if p == q else 0.0 for p in pos for q in neg)
    return s / (len(pos) * len(neg))


def _missing(trace):
    return (trace.get("coverage_weight") in (0, 0.0)) or "INSUFFICIENT" in str(trace.get("information_status") or "")


def cmd_drift(since="20261011"):
    weeks = defaultdict(lambda: {"races": 0, "auc_w": defaultdict(list), "auc_t3": defaultdict(list),
                                 "miss": defaultdict(list), "venues": defaultdict(int), "static_winner_rank": []})
    for p in sorted(glob.glob(str(ROOT / "runtime/final_artifacts/KM-JRA-*.json"))):
        rid = Path(p).stem
        d8 = _date(rid)
        if d8 < since:
            continue
        off = _official(rid)
        f = _j(p) if off else None
        if not f:
            continue
        rr = ((f.get("final_prediction_package") or {}).get("index_provenance_replay") or {}).get("runners") or {}
        if len(rr) < 4:
            continue
        fo = off[1]
        wk = "%d-W%02d" % date(int(d8[:4]), int(d8[4:6]), int(d8[6:])).isocalendar()[:2]
        W = weeks[wk]
        W["races"] += 1
        W["venues"][_venue(rid)] += 1
        order = [str(x) for x in (f.get("static_prediction") or {}).get("ranking") or []]
        if fo[0] in order:
            W["static_winner_rank"].append(order.index(fo[0]) + 1)
        for idx in BASE:
            vals = {r: float((v.get("base_final_values") or {}).get(idx, 50.0)) for r, v in rr.items()}
            a = _auc([vals[r] for r in vals if r == fo[0]], [vals[r] for r in vals if r != fo[0]])
            if a is not None:
                W["auc_w"][idx].append(a)
            a3 = _auc([vals[r] for r in vals if r in fo[:3]], [vals[r] for r in vals if r not in fo[:3]])
            if a3 is not None:
                W["auc_t3"][idx].append(a3)
            W["miss"][idx].append(statistics.fmean(_missing((v.get("base_index_trace") or {}).get(idx) or {}) for v in rr.values()))
    table = {}
    for wk, W in sorted(weeks.items()):
        table[wk] = {"races": W["races"], "venues": dict(W["venues"]),
                     "static_winner_rank_median": statistics.median(W["static_winner_rank"]) if W["static_winner_rank"] else None,
                     "auc_winner": {k: round(statistics.fmean(v), 3) for k, v in W["auc_w"].items()},
                     "auc_top3": {k: round(statistics.fmean(v), 3) for k, v in W["auc_t3"].items()},
                     "missing_rate": {k: round(statistics.fmean(v), 3) for k, v in W["miss"].items()}}
    flags = []
    full = [k for k, v in table.items() if v["races"] >= DRIFT_RULE["min_week_races"]]
    for idx in BASE:
        if len(full) < DRIFT_RULE["decline_weeks"] + DRIFT_RULE["min_earlier_weeks"]:
            break
        last, early = full[-DRIFT_RULE["decline_weeks"]:], full[:-DRIFT_RULE["decline_weeks"]]
        base = statistics.fmean(table[k]["auc_winner"][idx] for k in early)
        if all(table[k]["auc_winner"][idx] < base - DRIFT_RULE["auc_drop"] for k in last):
            flags.append({"index": idx, "kind": "PERSISTENT_AUC_DECLINE", "earlier_mean": round(base, 3),
                          "last": {k: table[k]["auc_winner"][idx] for k in last}})
        lm, em = full[-DRIFT_RULE["missing_weeks"]:], full[:-DRIFT_RULE["missing_weeks"]]
        mb = statistics.fmean(table[k]["missing_rate"][idx] for k in em)
        if all(table[k]["missing_rate"][idx] > mb + DRIFT_RULE["missing_rise"] for k in lm):
            flags.append({"index": idx, "kind": "MISSING_RATE_RISE", "earlier_mean": round(mb, 3),
                          "last": {k: table[k]["missing_rate"][idx] for k in lm}})
    return {"rule": DRIFT_RULE, "weeks": table, "flags": flags,
            "note": "AUC = within-race share of (winner, other) pairs ordered correctly by the index value, averaged "
                    "over races; a discrimination summary, not a calibrated probability."}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["market", "overlap", "conditional", "counterfactual", "drift", "all"])
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    res = {}
    rows = _role_rows() if a.cmd in ("conditional", "counterfactual", "all") else None
    if a.cmd in ("market", "all"):
        res["market"] = cmd_market()
    if a.cmd in ("overlap", "all"):
        res["overlap"] = cmd_overlap()
    if a.cmd in ("conditional", "all"):
        res["conditional"] = cmd_conditional(rows)
    if a.cmd in ("counterfactual", "all"):
        res["counterfactual"] = cmd_counterfactual(rows)
    if a.cmd in ("drift", "all"):
        res["drift"] = cmd_drift()
    for k, v in res.items():
        (OUT / f"{k}.json").write_text(json.dumps({"profile": PROFILE, "production_effect": "NONE", **v},
                                                  ensure_ascii=False, indent=1) + "\n")
    print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk not in ("weeks", "by_week")} for k, v in res.items()},
                     ensure_ascii=False, indent=1)[:20000])


if __name__ == "__main__":
    main()
