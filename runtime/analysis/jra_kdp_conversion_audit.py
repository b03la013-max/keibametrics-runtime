"""KDP-05 / KDP-01・02 (中央版) - conversion funnel and pre-fixed race-structure groups. Record only.

Owner 2026-11-26 22:03 (ChatGPT KDP/KSP/KAP v1.0, 中央版, 「永続的に実施してください」). NON-PRODUCTION:
reads the signed FINAL (runtime/final_artifacts/) and the official result (runtime/results/); never writes a
ticket, a role, an index or a capital rule. Recommendation PFS is virtual (frozen tickets at official payouts).

funnel (KDP-05): for every settled race with tickets, where did the actual 1st / 2nd / 3rd first leave the path
  Static rank -> role (W / P2 / P3) -> ordered pair (pair_dispositions PURCHASE|PROTECT) -> third
  (third_dispositions PURCHASE|PROTECT) -> MEC coverage unit -> selected ticket.
  Two paths are judged from the real arrays: EXACTA path (1st>2nd) and TRIFECTA path (1st>2nd>3rd); the TRIO
  path (set of the top 3) is reported separately. A later stage that still covers a combination the earlier
  stage lost is recorded as `recovered_after` (e.g. MEC tail sets), never hidden.
  Hit-but-loss races also list where the stake sat (by bet type and by ordered head>second).

structure (KDP-01・02): races are split by conditions fixed in
  profiles/KM_JRA_KDP_STRUCTURE_GROUPS_20261203.json BEFORE any outcome was grouped (cut points are terciles of
  the PRE-RACE values of FINALs frozen before 2026-12-03; outcomes were not read to choose them). Races dated
  < first_forward_date are KNOWN-RESULT REFERENCE ONLY; only races on/after it count as forward.
  KRS frequencies and AKI scores are uncalibrated support values, never probabilities.

  python3 runtime/analysis/jra_kdp_conversion_audit.py funnel [--since 20261011]
  python3 runtime/analysis/jra_kdp_conversion_audit.py thresholds          # pre-race cut points (no results read)
  python3 runtime/analysis/jra_kdp_conversion_audit.py structure [--since 20261011]
"""
from __future__ import annotations

import argparse
import glob
import json
import re
import statistics
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "runtime/jra_kdp"
PROFILE = "KM-JRA-KDP-CONVERSION-AUDIT-v1"
GROUPS = ROOT / "profiles/KM_JRA_KDP_STRUCTURE_GROUPS_20261203.json"
LIVE_ROLE = ("CORE", "PROTECTED")
LIVE_DISP = ("PURCHASE", "PROTECT")
STAGES = ("ROLE_W", "ROLE_P2", "PAIR", "ROLE_P3", "THIRD", "MEC_UNIT", "TICKET")


def _s(x):
    return [str(v) for v in x]


def live(f, col):
    return {str(x["runner_id"]) for x in f.get("role_registry") or [] if x["column"] == col and x["status"] in LIVE_ROLE}


def static_order(f):
    return _s((f.get("static_prediction") or {}).get("ranking") or [])


def tickets(f):
    return (f.get("final_ticket") or {}).get("tickets") or []


def mec_units(f):
    return (f.get("minimum_efficient_coverage") or {}).get("coverage_units") or []


def _ticket_hits(t, top3):
    sel = _s(t.get("selection") or [])
    bt = t.get("bet_type")
    if bt == "EXACTA":
        return sel == top3[:2]
    if bt == "TRIFECTA":
        return sel == top3
    if bt == "TRIO":
        return set(sel) == set(top3)
    if bt == "QUINELLA":
        return set(sel) == set(top3[:2])
    if bt == "WIN":
        return sel[:1] == top3[:1]
    if bt == "PLACE":
        return bool(sel) and sel[0] in top3
    if bt == "WIDE":
        return set(sel) <= set(top3)
    return False


def funnel_race(f, top3):
    """First stage where the actual EXACTA / TRIFECTA path is lost, from the FINAL's own arrays."""
    a, b, c = top3
    W, P2, P3 = live(f, "W"), live(f, "P2"), live(f, "P3")
    pairs = {(str(x["head"]), str(x["second"])) for x in f.get("pair_dispositions") or [] if x["status"] in LIVE_DISP}
    thirds = {(str(x["head"]), str(x["second"]), str(x["third"])) for x in f.get("third_dispositions") or []
              if x["status"] in LIVE_DISP}
    units = mec_units(f)
    u_pair = any(u["kind"] == "ORDERED_PAIR" and _s(u["parts"]) == [a, b] for u in units)
    u_exact = any(u["kind"] == "EXACT_THIRD" and _s(u["parts"]) == [a, b, c] for u in units)
    u_set = any(u["kind"] in ("TAIL_SET", "EXACT_THIRD") and set(_s(u["parts"])) == {a, b, c} for u in units)
    tk = tickets(f)
    t_ex = any(t["bet_type"] == "EXACTA" and _ticket_hits(t, top3) for t in tk)
    t_tri = any(t["bet_type"] == "TRIFECTA" and _ticket_hits(t, top3) for t in tk)
    t_trio = any(t["bet_type"] == "TRIO" and _ticket_hits(t, top3) for t in tk)
    order = static_order(f)
    rank = {r: order.index(r) + 1 if r in order else None for r in top3}

    ex_checks = [("ROLE_W", a in W), ("ROLE_P2", b in P2), ("PAIR", (a, b) in pairs), ("MEC_UNIT", u_pair),
                 ("TICKET", t_ex)]
    tri_checks = [("ROLE_W", a in W), ("ROLE_P2", b in P2), ("PAIR", (a, b) in pairs), ("ROLE_P3", c in P3),
                  ("THIRD", (a, b, c) in thirds), ("MEC_UNIT", u_exact), ("TICKET", t_tri)]

    def first_loss(checks):
        lost = next((n for n, ok in checks if not ok), None)
        if lost is None:
            return "HIT", []
        i = [n for n, _ in checks].index(lost)
        # only a combination-level stage can "recover" the lost path (a role check of another runner cannot)
        return lost, [n for n, ok in checks[i + 1:] if ok and n in ("PAIR", "THIRD", "MEC_UNIT", "TICKET")]

    ex_loss, ex_rec = first_loss(ex_checks)
    tri_loss, tri_rec = first_loss(tri_checks)
    return {"top3": top3, "static_rank": rank, "W": sorted(W), "P2": sorted(P2), "P3": sorted(P3),
            "exacta_first_loss": ex_loss, "exacta_recovered_after": ex_rec,
            "trifecta_first_loss": tri_loss, "trifecta_recovered_after": tri_rec,
            "trio_set_in_roles": {a, b, c} <= (W | P2 | P3), "trio_mec_set": u_set, "trio_ticket": t_trio}


def stake_profile(f, top3):
    """Where the stake sat: by bet type and by ordered head>second (TRIO by its two best-Static members)."""
    order = static_order(f)
    by_type, by_pair, hit_type = Counter(), Counter(), Counter()
    for t in tickets(f):
        st = int(t.get("stake") or 100)
        sel = _s(t.get("selection") or [])
        by_type[t["bet_type"]] += st
        if t["bet_type"] == "TRIO":
            s2 = sorted(sel, key=lambda r: order.index(r) if r in order else 99)[:2]
            by_pair["{" + ",".join(s2) + "}"] += st
        else:
            by_pair[">".join(sel[:2])] += st
        if _ticket_hits(t, top3):
            hit_type[t["bet_type"]] += st
    inv = sum(by_type.values())
    top_pair, top_amt = by_pair.most_common(1)[0] if by_pair else (None, 0)
    return {"investment": inv, "by_type": dict(by_type), "hit_stake_by_type": dict(hit_type),
            "top_pair": top_pair, "top_pair_share": round(top_amt / inv, 3) if inv else None,
            "tickets": len(tickets(f))}


def _settled(since):
    for p in sorted(glob.glob(str(ROOT / "runtime/results/KM-JRA-*.json"))):
        rid = Path(p).stem
        m = re.search(r"-([A-Z]{3})-(\d{8})-R(\d+)$", rid)
        if not m or m.group(2) < since:
            continue
        fp = ROOT / "runtime/final_artifacts" / f"{rid}.json"
        if not fp.exists():
            continue
        try:
            res = json.loads(Path(p).read_text())
            f = json.loads(fp.read_text())
        except ValueError:
            continue
        s = res.get("settlement") or {}
        inv = int(s.get("effective_investment") or 0)
        if s.get("pfs_authority") != "FROZEN-RECOMMENDATION-PFS" or not tickets(f) or s.get("no_bet") or inv <= 0:
            continue  # same paid denominator as jra_ksp_risk (NO_BET / PAPER never get a PFS)
        fo = _s((res.get("official_result") or {}).get("finish_order") or [])
        if len(fo) < 3:
            continue
        yield rid, m.group(1), m.group(2), f, fo[:3], inv, int(s.get("total_payout") or 0)


FORWARD_SPLIT = "20261205"  # structure groups fixed 12/03; forward from the first race day after (not result-tuned)


def _summarize(rows):
    n = len(rows)
    agg = lambda key: dict(Counter(r[key] for r in rows).most_common())
    hbl = [r for r in rows if "hit_but_loss" in r]
    typ_inv, typ_hit = Counter(), Counter()
    for r in hbl:
        typ_inv.update(r["hit_but_loss"]["by_type"])
        typ_hit.update(r["hit_but_loss"]["hit_stake_by_type"])
    rank_w = [r["static_rank"][r["top3"][0]] for r in rows if r["static_rank"][r["top3"][0]]]
    by_w = {}
    for r in rows:
        k = str(min(len(r["W"]), 3)) + ("+" if len(r["W"]) >= 3 else "")
        d = by_w.setdefault(k, {"races": 0, "winner_in_W": 0, "investment": 0, "payout": 0})
        d["races"] += 1
        d["winner_in_W"] += r["exacta_first_loss"] != "ROLE_W"
        d["investment"] += r["investment"]
        d["payout"] += r["payout"]
    for d in by_w.values():
        d["pfs"] = round(100 * d["payout"] / d["investment"], 1) if d["investment"] else None
    return {
        "races": n, "investment": sum(r["investment"] for r in rows), "payout": sum(r["payout"] for r in rows),
        "exacta_first_loss": agg("exacta_first_loss"), "trifecta_first_loss": agg("trifecta_first_loss"),
        "recovered_after_loss": {"exacta": sum(1 for r in rows if r["exacta_recovered_after"]),
                                 "trifecta": sum(1 for r in rows if r["trifecta_recovered_after"])},
        "trio": {"set_in_roles": sum(r["trio_set_in_roles"] for r in rows), "mec_set": sum(r["trio_mec_set"] for r in rows),
                 "ticket": sum(r["trio_ticket"] for r in rows)},
        "winner_static_rank": {"median": statistics.median(rank_w) if rank_w else None,
                               "top1": sum(1 for x in rank_w if x == 1), "top3": sum(1 for x in rank_w if x <= 3),
                               "rank8_plus": sum(1 for x in rank_w if x >= 8)},
        "winner_static_top3_but_not_W": sum(1 for r in rows if r["static_rank"][r["top3"][0]] and
                                            r["static_rank"][r["top3"][0]] <= 3 and r["exacta_first_loss"] == "ROLE_W"),
        "by_w_size": dict(sorted(by_w.items())),
        "hit_but_loss": {"races": len(hbl), "investment_by_type": dict(typ_inv), "hit_stake_by_type": dict(typ_hit),
                         "median_top_pair_share": statistics.median([r["hit_but_loss"]["top_pair_share"] for r in hbl])
                         if hbl else None,
                         "median_tickets": statistics.median([r["hit_but_loss"]["tickets"] for r in hbl]) if hbl else None},
        "by_venue_exacta_first_loss": {v: dict(Counter(r["exacta_first_loss"] for r in rows if r["venue"] == v))
                                       for v in sorted({r["venue"] for r in rows})},
    }


def cmd_funnel(since, split=FORWARD_SPLIT):
    rows = []
    for rid, venue, date, f, top3, inv, pay in _settled(since):
        r = {"race_id": rid, "venue": venue, "date": date, "investment": inv, "payout": pay}
        r.update(funnel_race(f, top3))
        if 0 < pay < inv:
            r["hit_but_loss"] = stake_profile(f, top3)
        rows.append(r)
    summary = _summarize(rows)
    summary["periods"] = {f"before_{split}": _summarize([r for r in rows if r["date"] < split]),
                          f"from_{split}": _summarize([r for r in rows if r["date"] >= split])}
    out = {"profile": PROFILE, "production_effect": "NONE", "actual_purchase": "UNVERIFIED", "since": since,
           "forward_split": split, "summary": summary, "races": rows}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "funnel.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    return out


# ---------------- KDP-01・02 structure groups (conditions fixed in the profile) ----------------

def features(f):
    """Pre-race values only (all frozen in the FINAL before post)."""
    rr = ((f.get("final_prediction_package") or {}).get("index_provenance_replay") or {}).get("runners") or {}
    order = static_order(f)
    zw = sorted((float(v["zai_win"]) for v in rr.values() if isinstance(v, dict) and v.get("zai_win") is not None),
                reverse=True)
    top = order[0] if order else None
    dcr = (rr.get(top) or {}).get("dcr_score") if top else None
    k = f.get("krs_prediction_utility") or {}
    ssr_w_rank = next(((s.get("ranks") or {}).get("SSR-W") for s in k.get("summary") or []
                       if str(s.get("horse_no")) == top), None)
    tex = k.get("top_exacta_occurrence") or []
    return {"field_size": len(order),
            "zai_win_gap12": round(zw[0] - zw[1], 4) if len(zw) >= 2 else None,
            "aki_axis_failure_risk": ((f.get("static_prediction") or {}).get("aki_jra_v21") or {}).get("axis_failure_risk"),
            "static1_dcr": float(dcr) if dcr is not None else None,
            "static1_krs_ssr_w_rank": ssr_w_rank,
            "krs_top_exacta_freq": tex[0].get("frequency") if tex else None}


def cmd_thresholds(before="20261203"):
    """Tercile cut points of the pre-race features over FINALs frozen before `before`. Reads no result."""
    vals = defaultdict(list)
    for p in sorted(glob.glob(str(ROOT / "runtime/final_artifacts/KM-JRA-*.json"))):
        m = re.search(r"-(\d{8})-R\d+$", Path(p).stem)
        if not m or m.group(1) >= before:
            continue
        f = json.loads(Path(p).read_text())
        if not tickets(f):
            continue
        for key, v in features(f).items():
            if v is not None and key in ("zai_win_gap12", "aki_axis_failure_risk", "static1_dcr", "krs_top_exacta_freq"):
                vals[key].append(float(v))
    out = {}
    for key, v in vals.items():
        q = statistics.quantiles(v, n=3)
        out[key] = {"n": len(v), "t1": round(q[0], 4), "t2": round(q[1], 4)}
    return out


def assign(feat, spec):
    g = {}
    for key, rule in spec["features"].items():
        v = feat.get(key)
        if v is None:
            g[key] = "MISSING"
        elif rule["kind"] == "tercile":
            g[key] = "LOW" if v < rule["t1"] else ("MID" if v < rule["t2"] else "HIGH")
        elif rule["kind"] == "bins":
            g[key] = next(lab for lab, hi in rule["bins"] if hi is None or v <= hi)
        elif rule["kind"] == "equals1":
            g[key] = "AGREE" if v == 1 else "DISAGREE"
    return g


def _group_stats(rs):
    inv = sum(r["investment"] for r in rs)
    wr = [r["winner_static_rank"] for r in rs if r["winner_static_rank"]]
    return {"races": len(rs), "pfs": round(100 * sum(r["payout"] for r in rs) / inv, 1) if inv else None,
            "hit_races": sum(1 for r in rs if r["payout"] > 0),
            "winner_static_rank_median": statistics.median(wr) if wr else None,
            "winner_static_top1": sum(1 for x in wr if x == 1),
            "winner_not_W": sum(1 for r in rs if not r["winner_in_W"]),
            "second_not_P2": sum(1 for r in rs if not r["second_in_P2"])}


def cmd_structure(since):
    spec = json.loads(GROUPS.read_text())
    fwd_from = spec["first_forward_date"]
    rows = []
    for rid, venue, date, f, top3, inv, pay in _settled(since):
        ft = features(f)
        order = static_order(f)
        rows.append({"race_id": rid, "date": date, "lane": "FORWARD" if date >= fwd_from else "KNOWN_RESULT_REFERENCE",
                     "investment": inv, "payout": pay, "features": ft, "groups": assign(ft, spec),
                     "winner_static_rank": order.index(top3[0]) + 1 if top3[0] in order else None,
                     "winner_in_W": top3[0] in live(f, "W"), "second_in_P2": top3[1] in live(f, "P2")})
    out = {"profile": PROFILE + "-STRUCTURE", "groups_profile": spec["profile"], "production_effect": "NONE",
           "notice": spec["notice"], "lanes": {}}
    for lane in ("KNOWN_RESULT_REFERENCE", "FORWARD"):
        rl = [r for r in rows if r["lane"] == lane]
        out["lanes"][lane] = {"all": _group_stats(rl) if rl else {"races": 0},
                              "by_feature": {key: {lab: _group_stats([r for r in rl if r["groups"][key] == lab])
                                                   for lab in sorted({r["groups"][key] for r in rl})}
                                             for key in spec["features"]}}
    out["races"] = rows
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "structure.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    return out


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("funnel", "structure"):
        p = sub.add_parser(name)
        p.add_argument("--since", default="20261011")
    t = sub.add_parser("thresholds")
    t.add_argument("--before", default="20261203")
    a = ap.parse_args()
    if a.cmd == "funnel":
        print(json.dumps(cmd_funnel(a.since)["summary"], ensure_ascii=False, indent=1))
    elif a.cmd == "thresholds":
        print(json.dumps(cmd_thresholds(a.before), ensure_ascii=False, indent=1))
    else:
        o = cmd_structure(a.since)
        print(json.dumps(o["lanes"], ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
