"""KAG-JRA post-result three-team review (Blue / Red / Purple), research only.

Owner request 2026-11-27 22:49 (ChatGPT KAG v1.0, 中央版 part, 「永続的に実施してください」), restoring the
2026-09 Adversarial Governance BLUE / RED / PURPLE v1.0-CANDIDATE (Candidate, not Current Authority).
Production effect NONE: post-result only, nothing here edits a FINAL, a ticket or a rule, and a
disposition is never an Owner decision. Independence: every challenge below is LEVEL-1 (deterministic
machine check on frozen originals). LEVEL-3 (another AI, e.g. the ChatGPT audit relayed by the Owner)
is recorded only when it actually took place.

Inputs per race: signed FINAL (Blue's frozen prediction: ranking, roles, tickets, KRS shadow), the
stored official result and settlement, and the pre-race frozen bands (jra_index_research
reflection_features). Hindsight is never credited to a pre-race challenge.

RED layers (pre-defined, severity fixed here, never tuned after results):
  RED-1 Evidence     FREEZE_AFTER_POST (P0), WINNER_NOT_IN_FROZEN_FIELD (P0), LOW_BAND_COVERAGE (P2)
  RED-2 Prediction   INDEPENDENT_WINNER_MISSING (winner Static rank >= 7, P1)
  RED-3 Role         TOP3_WINNER_NOT_W (P1), KRS_SIGNAL_NOT_IN_ROLE (KRS SSR-W rank <= 2 but not W, P1),
                     SECOND_NOT_P2 / THIRD_NOT_P3 (P1)
  RED-4 Decision     W_CORRECT_NO_WINNING_TICKET (P1), HIT_BUT_LOSS (P2), NO_BET_WITH_WINNER_IN_W (P2)
  RED-5 Meta         OPEN_CANDIDATES_ABOVE_CAP, RESEARCH_WITHOUT_DECISIONS (weekly, from the registries)
BLUE response (machine default, refined by the daily review session): EXISTING when a registered
candidate addresses the layer, else UNKNOWN.
PURPLE disposition (rule): P0 -> REGRESSION-ONLY; a P1 code recurring on >= 3 races of the card with
an existing candidate -> EXISTING-RULE-ABSORBED, without one -> SHADOW (propose a candidate);
otherwise NO-CHANGE. ADOPT-BEFORE-FREEZE is not available post-result.

  python runtime/analysis/jra_governance_review.py day 2026-11-28
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import jra_pack_timing as PT  # noqa: E402
OUT = ROOT / "runtime/jra_governance"
PROFILE = "KM-JRA-KAG-POSTRESULT-v1"
SEVERITY = {"FREEZE_AFTER_POST": "P0", "WINNER_NOT_IN_FROZEN_FIELD": "P0", "LOW_BAND_COVERAGE": "P2",
            "PAID_SOURCE_MISSING_IN_PACK": "P0", "TSL_NOT_YET_CAPTURED_AT_FREEZE": "P2",
            "INDEPENDENT_WINNER_MISSING": "P1", "TOP3_WINNER_NOT_W": "P1", "KRS_SIGNAL_NOT_IN_ROLE": "P1",
            "SECOND_NOT_P2": "P1", "THIRD_NOT_P3": "P1", "W_CORRECT_NO_WINNING_TICKET": "P1",
            "HIT_BUT_LOSS": "P2", "NO_BET_WITH_WINNER_IN_W": "P2"}
LAYER = {"FREEZE_AFTER_POST": "RED-1", "WINNER_NOT_IN_FROZEN_FIELD": "RED-1", "LOW_BAND_COVERAGE": "RED-1",
         "PAID_SOURCE_MISSING_IN_PACK": "RED-1", "TSL_NOT_YET_CAPTURED_AT_FREEZE": "RED-1",
         "INDEPENDENT_WINNER_MISSING": "RED-2", "TOP3_WINNER_NOT_W": "RED-3", "KRS_SIGNAL_NOT_IN_ROLE": "RED-3",
         "SECOND_NOT_P2": "RED-3", "THIRD_NOT_P3": "RED-3", "W_CORRECT_NO_WINNING_TICKET": "RED-4",
         "HIT_BUT_LOSS": "RED-4", "NO_BET_WITH_WINNER_IN_W": "RED-4"}
# Paid sources every JRA FINAL must carry in its supplemental pack (review 2026-11-29 P0: 11/28 ran with
# none of them and the daily review did not notice; 11/29 R1-R2 ran without TSL). Checked from 11/28 on.
PAID_SOURCES = ("BLOODB", "KEIBABOOK", "TSL")
PAID_SOURCES_FROM = "20261128"
# which research stage would absorb a recurring challenge (KIEP S1/S2/S3, KCP, KDP S4/S5)
ABSORB = {"RED-1": ("S1_CONVERSION",), "RED-2": ("S2_INDEX_FORMULA", "S3_COMPOSITE"),
          "RED-3": ("S4_ROLE",), "RED-4": ("S5_TICKET",)}


def _j(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def _ts(s):
    return dt.datetime.fromisoformat(str(s).replace("Z", "+00:00")) if s else None


def _won(t, top3):
    sel = [str(x) for x in t.get("selection") or []]
    bt = t.get("bet_type")
    if bt == "EXACTA":
        return sel == top3[:2]
    if bt == "QUINELLA":
        return set(sel) == set(top3[:2])
    if bt == "TRIFECTA":
        return sel == top3[:3]
    if bt == "TRIO":
        return set(sel) == set(top3[:3])
    if bt == "WIN":
        return sel == top3[:1]
    return False


def challenges(root, rid):
    final = _j(root / f"runtime/final_artifacts/{rid}.json")
    res = _j(root / f"runtime/results/{rid}.json")
    if not final or not res or not (res.get("official_result") or {}).get("top3"):
        return None
    top3 = [str(x) for x in res["official_result"]["top3"]]
    fp = final.get("final_prediction_package") or {}
    ranking = [str(x) for x in fp.get("ranking") or []]
    roles = {str(k): v for k, v in (fp.get("roles") or {}).items()}
    tickets = (final.get("final_ticket") or {}).get("tickets") or []
    no_bet = bool((final.get("final_ticket") or {}).get("no_bet"))
    st = res.get("settlement") or {}
    out = []

    def add(code, evidence):
        out.append({"code": code, "layer": LAYER[code], "severity": SEVERITY[code], "evidence": evidence,
                    "independence": "LEVEL-1"})

    post, fz = _ts(final.get("scheduled_post_at")), _ts(final.get("final_freeze_timestamp"))
    if post and fz and fz >= post:
        add("FREEZE_AFTER_POST", {"freeze": fz.isoformat(), "post": post.isoformat()})
    if ranking and top3[0] not in ranking:
        add("WINNER_NOT_IN_FROZEN_FIELD", {"winner": top3[0]})
    side = _j(root / f"runtime/jra_index_research/reflection_features/{rid}.json")
    if side and side.get("runners"):
        n = [len(r.get("features") or {}) for r in side["runners"].values()]
        mx = max(n) or 1
        low = sum(1 for x in n if x < 0.5 * mx)
        if low >= max(2, len(n) // 4):
            add("LOW_BAND_COVERAGE", {"runners_below_half_of_max_bands": low, "runners": len(n)})
    m = re.search(r"-(\d{8})-R\d{2}", rid)
    binding = None
    if m and m.group(1) >= PAID_SOURCES_FROM:
        # the pack the FINAL consumed (recorded sha), not whatever is on disk now
        pack = PT.pack_for_final(root, rid, final)
        binding = "MATCHED"
        if pack is None:
            pack = PT.legacy_disk_only(root, rid, final)
            binding = "LEGACY_DISK_ONLY" if pack is not None else "UNVERIFIED"
        ids = [str(x.get("source_id") if isinstance(x, dict) else x) for x in ((pack or {}).get("sources") or [])]
        missing = [k for k in PAID_SOURCES if not any(i.startswith(k + "-") for i in ids)]
        timing = PT.tsl_timing(rid, final, root) if binding == "MATCHED" and missing == ["TSL"] else None
        if timing == PT.TSL_UNPUBLISHED:
            # structural: the intent was built before the day's first TSL pack reached main (TSL publishes
            # ~09:00-09:25, R01 opens at post - 55). Not a collection defect; kept visible as RED-1 P2.
            add("TSL_NOT_YET_CAPTURED_AT_FREEZE", {"pack_read_at": PT.pack_attach_time(final).isoformat(),
                                                   "day_first_tsl": PT.day_first_tsl(root, m.group(1)).isoformat()})
        elif missing:
            ev = {"missing": missing, "pack_present": pack is not None, "freeze": final.get("final_freeze_timestamp")}
            if binding != "MATCHED":
                ev["pack_binding"] = binding
                ev["unverified"] = list(PAID_SOURCES)
                if binding == "UNVERIFIED":
                    ev["missing"] = []  # No evidence that any particular source was absent.
            if timing == PT.TSL_SKIPPED:
                ev["tsl_timing"] = timing
            add("PAID_SOURCE_MISSING_IN_PACK", ev)
    rank = {h: i + 1 for i, h in enumerate(ranking)}
    w = top3[0]
    if rank.get(w, 99) >= 7:
        add("INDEPENDENT_WINNER_MISSING", {"winner": w, "static_rank": rank.get(w)})
    if rank.get(w, 99) <= 3 and "W" not in roles.get(w, []):
        add("TOP3_WINNER_NOT_W", {"winner": w, "static_rank": rank[w], "roles": roles.get(w)})
    krs = {str(x["horse_no"]): (x.get("ranks") or {}).get("SSR-W") for x in
           ((final.get("krs_prediction_utility") or {}).get("summary") or [])}
    if krs.get(w) and krs[w] <= 2 and "W" not in roles.get(w, []):
        add("KRS_SIGNAL_NOT_IN_ROLE", {"winner": w, "krs_ssr_w_rank": krs[w], "static_rank": rank.get(w),
                                       "roles": roles.get(w)})
    if len(top3) > 1 and "P2" not in roles.get(top3[1], []):
        add("SECOND_NOT_P2", {"second": top3[1], "roles": roles.get(top3[1])})
    if len(top3) > 2 and "P3" not in roles.get(top3[2], []):
        add("THIRD_NOT_P3", {"third": top3[2], "roles": roles.get(top3[2])})
    in_w = "W" in roles.get(w, [])
    if no_bet:
        if in_w:
            add("NO_BET_WITH_WINNER_IN_W", {"winner": w})
    else:
        if in_w and not any(_won(t, top3) for t in tickets):
            add("W_CORRECT_NO_WINNING_TICKET", {"winner": w, "tickets": len(tickets),
                                                "bet_types": sorted({t.get("bet_type") for t in tickets})})
        inv, pay = int(st.get("effective_investment") or 0), int(st.get("total_payout") or 0)
        if 0 < pay < inv:
            add("HIT_BUT_LOSS", {"investment": inv, "payout": pay,
                                 "winning_tickets": [t.get("orientation") or t.get("selection") for t in tickets if _won(t, top3)]})
    return {"race_id": rid, "final_sha256": final.get("sha256"), "top3": top3, "challenges": out,
            **({"pack_binding": binding} if binding else {})}


def _existing_stages(root):
    s = _j(root / "runtime/jra_index_research/stages_status.json") or {}
    have = set()
    for stg, items in (s.get("stages") or {}).items():
        if any(i.get("status") in ("SHADOW", "OOS_EVALUATING", "PROMOTION_ELIGIBLE") for i in items):
            have.add(stg)
    if any(i.get("status") in ("OOS_EVALUATING", "PROMOTION_ELIGIBLE") for i in s.get("S3_COMPOSITE") or []):
        have.add("S3_COMPOSITE")
    for p in s.get("downstream_prereg") or []:
        have.add(p.get("stage"))
    return have


def day(root, date):
    d8 = date.replace("-", "")
    races = [r for r in (challenges(root, Path(p).stem)
                         for p in sorted(glob.glob(str(root / f"runtime/final_artifacts/KM-JRA-*-{d8}-R*.json")))) if r]
    have = _existing_stages(root)
    counts = {}
    for r in races:
        for c in r["challenges"]:
            counts[c["code"]] = counts.get(c["code"], 0) + 1
    for r in races:
        for c in r["challenges"]:
            absorbed = [] if c["code"] in ("PAID_SOURCE_MISSING_IN_PACK", "TSL_NOT_YET_CAPTURED_AT_FREEZE") else \
                [s for s in ABSORB.get(c["layer"], ()) if s in have]
            c["blue_response"] = {"response": "EXISTING" if absorbed else "UNKNOWN",
                                  "basis": absorbed or "no registered candidate for this layer",
                                  "by": "machine default; the daily review session refines it with evidence"}
            if c["severity"] == "P0":
                disp = "REGRESSION-ONLY"
            elif c["severity"] == "P1" and counts[c["code"]] >= 3:
                disp = "EXISTING-RULE-ABSORBED" if absorbed else "SHADOW"
            else:
                disp = "NO-CHANGE"
            c["purple"] = {"disposition": disp, "card_count": counts[c["code"]],
                           "authority": "research disposition only; any Production change needs the Owner"}
    summary = {"races": len(races), "challenges": sum(counts.values()), "by_code": counts,
               "by_layer": {}, "p0": sum(v for k, v in counts.items() if SEVERITY[k] == "P0"),
               "shadow_proposals": sorted({c["code"] for r in races for c in r["challenges"]
                                           if c["purple"]["disposition"] == "SHADOW"})}
    # keep the daily review session's evidence-based Blue/Purple when the machine pass re-runs
    # Read and write the same history. A caller's scratch root must never
    # send its synthetic daily review to the checkout containing this module.
    directory = OUT if root == ROOT else root / "runtime/jra_governance"
    path = directory / f"{date}.json"
    prev = _j(path)
    kept = {}
    for r in (prev or {}).get("races") or []:
        for c in r.get("challenges") or []:
            if str((c.get("blue_response") or {}).get("by", "")).startswith("session"):
                kept[(r["race_id"], c["code"])] = (c["blue_response"], c.get("purple"))
    for r in races:
        for c in r["challenges"]:
            if (r["race_id"], c["code"]) in kept:
                c["blue_response"], c["purple"] = kept[(r["race_id"], c["code"])]
    # never shrink: a re-run that cannot rebuild a race (missing FINAL/RESULT in that checkout) keeps the
    # previously recorded race instead of dropping it (2026-11-28 file fell from 20 to 3 races on 11/29).
    rebuilt = {r["race_id"] for r in races}
    for r in (prev or {}).get("races") or []:
        if r.get("race_id") not in rebuilt:
            r["kept_from_previous_run"] = True
            races.append(r)
            for c in r.get("challenges") or []:
                counts[c["code"]] = counts.get(c["code"], 0) + 1
    races.sort(key=lambda r: r["race_id"])
    # Count the issues that will actually be written. An adjudicated severity
    # can differ from the default, including when an entire row is carried over.
    identifiers = [r["race_id"] for r in races]
    if len(set(identifiers)) != len(identifiers):
        raise ValueError("duplicate race_id in governance review")
    entries = [(r["race_id"], c) for r in races for c in r.get("challenges") or []]
    levels, layers, proposals, overrides = [], {}, set(), []
    for rid, c in entries:
        key = c["code"]
        level = c.get("severity")
        layer = c.get("layer")
        if (key not in SEVERITY or level not in ("P0", "P1", "P2")
                or layer != LAYER[key]):
            raise ValueError("unresolved governance classification")
        levels.append(level)
        layers[layer] = layers.get(layer, 0) + 1
        if level != SEVERITY[key]:
            overrides.append({"race_id": rid, "code": key, "recorded": level,
                              "default": SEVERITY[key]})
        if (c.get("purple") or {}).get("disposition") == "SHADOW":
            proposals.add(key)
    summary.update(races=len(races), challenges=len(entries), by_code=counts,
                   by_layer=layers, p0=levels.count("P0"),
                   shadow_proposals=sorted(proposals))
    # Differences from prior P0 findings require review even if the machine
    # rebuilt the row or no longer emitted the code. Never reinstate a removed bet.
    def critical(rows):
        return {(r["race_id"], c["code"]) for r in rows
                for c in r.get("challenges") or [] if c.get("severity") == "P0"}

    prior_rows = (prev or {}).get("races") or []
    missing_p0 = critical(prior_rows) - critical(races)
    if overrides or missing_p0 or (prev or {}).get("review_reconciliation"):
        prior_open = ((prev or {}).get("review_reconciliation") or {}).get("previous_p0_unresolved", [])
        missing_p0.update((r["race_id"], r["code"]) for r in prior_open)
        missing_p0.difference_update(critical(races))
        reconciliation = {"recorded_differences": overrides,
                          "previous_p0_unresolved": [{"race_id": rid, "code": code}
                                                     for rid, code in sorted(missing_p0)]}
    else:
        reconciliation = None
    out = {"profile": PROFILE, "race_date": date, "production_effect": "NONE", "independence": "LEVEL-1",
           "inherits": "Adversarial Governance BLUE / RED / PURPLE v1.0-CANDIDATE (2026-09, Candidate)",
           "summary": summary, "races": races}
    if reconciliation is not None:
        out["review_reconciliation"] = reconciliation
    if (prev or {}).get("session_review"):
        out["session_review"] = prev["session_review"]
    directory.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    return out


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("day"); a.add_argument("date")
    x = ap.parse_args()
    print(json.dumps(day(ROOT, x.date)["summary"], ensure_ascii=False))


if __name__ == "__main__":
    main()
