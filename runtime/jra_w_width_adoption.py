"""W width: the Static rank-2 runner joins a single-head W at the same number of points.

Owner decision 2026-12-07 (item 1): the pre-registered arm W_PLUS_STATIC2_SAME_BUDGET
(profiles/KM_JRA_FORWARD_OOS_PREREG_20261124_W_WIDTH.json, decision date 12/7) is adopted for
Production. Forward 110R: 71.3% vs Production 53.5%, net +375 yen/race (95% CI +28..+940), with the
largest single payout removed +126 yen/race (0..+288).

The rule is the replay's rule (runtime/analysis/jra_role_candidate_replay.py ``w_plus_static2`` +
``w_plus_static2_same_budget``), applied to the Production request after the registered AKI selection:

1. Only when the live W set (CORE/PROTECTED) has exactly ONE head. The first runner of the frozen
   Static ranking that is not in W is promoted to W as PROTECTED (review_mode REVIEW).
2. The new head gets the formal structure mirrored: a PROTECT pair with every live P2 (not itself) and a
   PROTECT third under each such pair for every live P3 (not in the pair). It joins purchased_heads.
3. MEC is NOT changed. MEC is built on the widened roles; the tickets are then cut back to the number of
   tickets MEC builds on the unwidened (old method) roles: CORE tier first, then MEC order. So the
   number of points, and with 100-yen stakes the investment, never exceed the old method's.
4. If MEC refuses the widened roles, the race keeps the old method unchanged (recorded).

The old method is kept as a shadow (record only): its ticket list is stored in the FINAL package
(``w_width_adoption.baseline_tickets``) and runtime/analysis/jra_auto_adoption_monitor.py compares it
with the adopted tickets after the results. AKI selection rules, thresholds, the three proclamations,
the 60-point limit, capital policy, MEC rules and KRS are unchanged. Newcomer PAPER races are excluded.
"""
from __future__ import annotations

from copy import deepcopy
from datetime import datetime
import hashlib
import json
from pathlib import Path

PROFILE = "KM-JRA-ROLE-FORMATION-W-WIDTH-v1.0-20261207"
ARM = "W_PLUS_STATIC2_SAME_BUDGET"
RECORD_PATH = "profiles/KM_JRA_W_WIDTH_ADOPTION_20261207.json"
REASON = "PRODUCTION_ADOPTED:" + ARM
MIRROR_REASON = "W_WIDTH_MIRRORED_STRUCTURE:" + ARM
LIVE = ("CORE", "PROTECTED")


class WWidthAdoptionError(ValueError):
    pass


def _sha(obj) -> str:
    return hashlib.sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def _time(value):
    try:
        t = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None
    return t if t.tzinfo else None


def load_record(root):
    path = Path(root) / RECORD_PATH
    if not path.is_file():
        return None
    record = json.loads(path.read_text(encoding="utf-8"))
    if record.get("profile") != PROFILE or record.get("arm") != ARM:
        raise WWidthAdoptionError("W_WIDTH_ADOPTION_RECORD_INVALID")
    return record


def in_force(request, root) -> bool:
    """Deterministic for a given request: decided by its prediction_cutoff and the adoption window."""
    record = load_record(root)
    if not record or record.get("status") not in ("PRODUCTION_ADOPTED", "ROLLED_BACK"):
        return False
    if request.get("family_id") != "JRA":
        return False
    selection = request.get("aki_column_selection") or {}
    if selection.get("newcomer_policy") or selection.get("purchase_authority") is False:
        return False  # newcomer PAPER policy is out of scope of the adopted arm
    cutoff = _time(request.get("prediction_cutoff"))
    start = _time(record.get("effective_from"))
    until = _time(record.get("effective_until")) if record.get("effective_until") else None
    if cutoff is None or start is None or cutoff < start:
        return False
    return until is None or cutoff < until


def _live(req, col):
    return [str(x["runner_id"]) for x in req.get("role_registry") or []
            if x.get("column") == col and x.get("status") in LIVE]


def cap_tickets(tickets, cap):
    """Same order rule as the replay's _post_mec_cap: CORE tier first, then MEC order."""
    if cap is None or len(tickets) <= cap:
        return list(tickets)
    order = sorted(range(len(tickets)), key=lambda i: (tickets[i].get("mec_tier") != "CORE", i))
    return [tickets[i] for i in sorted(order[:cap])]


def _mec(req):
    from minimum_efficient_coverage import build_mec_plan
    return build_mec_plan(req, None, strict_head_closure=True, min_stake=100)


def _widen_roles(req):
    """Pure role transform of the replay rule. Returns (widened, details) or (None, reason)."""
    W = _live(req, "W")
    rank = [str(r) for r in (req.get("static_prediction") or {}).get("ranking") or []]
    if len(W) != 1:
        return None, "NOT_APPLICABLE_W_NOT_SINGLE_HEAD"
    nxt = next((r for r in rank if r not in W), None)
    if nxt is None:
        return None, "NOT_APPLICABLE_NO_STATIC_NEXT_RUNNER"
    out = deepcopy(req)
    row = next((x for x in out.get("role_registry") or []
                if x.get("column") == "W" and str(x.get("runner_id")) == nxt), None)
    if row is None or row.get("status") in LIVE:
        return None, "NOT_APPLICABLE_NO_W_LEDGER_ROW"
    original_row = deepcopy(row)
    row.update(status="PROTECTED", review_mode="REVIEW", reason=REASON, authority=PROFILE,
               production_authority=True)
    P2, P3 = _live(out, "P2"), _live(out, "P3")
    pairs = out.setdefault("pair_dispositions", [])
    thirds = out.setdefault("third_dispositions", [])
    have = {(str(x["head"]), str(x["second"])) for x in pairs}
    added = []
    for s in P2:
        if s == nxt or (nxt, s) in have:
            continue
        pairs.append({"head": nxt, "second": s, "status": "PROTECT", "reason": MIRROR_REASON,
                      "rule_matches": [], "authority": PROFILE, "production_authority": True})
        added.append((nxt, s))
    added_thirds = 0
    for h, s in added:
        for t in P3:
            if t not in {h, s}:
                thirds.append({"head": h, "second": s, "third": t, "status": "PROTECT",
                               "reason": MIRROR_REASON, "rule_matches": [], "authority": PROFILE,
                               "production_authority": True})
                added_thirds += 1
    heads = [str(x) for x in out.get("purchased_heads") or []]
    if nxt not in heads:
        out["purchased_heads"] = list(out.get("purchased_heads") or []) + [nxt]
    return out, {"added_head": nxt, "added_head_static_rank": rank.index(nxt) + 1,
                 "original_w_row": original_row, "added_pair_count": len(added),
                 "added_third_count": added_thirds}


def apply(request, *, root):
    """Adopted Production rule. Returns the request (widened or not) with ``w_width_adoption``.

    A request outside the adoption window is returned unchanged and without the record.
    """
    if not in_force(request, root):
        out = deepcopy(request)
        out.pop("w_width_adoption", None)  # never carry a record the window does not grant
        return out
    record = load_record(root)
    base = deepcopy(request)
    base.pop("w_width_adoption", None)
    meta = {"profile": PROFILE, "arm": ARM, "adoption_record": RECORD_PATH,
            "adoption_record_sha256": _sha(record), "owner_decision": record.get("owner_decision"),
            "shadow": "OLD_METHOD_RECORD_ONLY"}
    widened, details = _widen_roles(base)
    if widened is None:
        base["w_width_adoption"] = {**meta, "status": details}
        return base
    try:
        baseline_mec = _mec(base)
    except ValueError as exc:
        base["w_width_adoption"] = {**meta, "status": "NOT_APPLIED_BASELINE_MEC_REFUSED",
                                    "error": str(exc)[:300]}
        return base
    try:
        wide_mec = _mec(widened)
    except ValueError as exc:  # MEC refusal keeps the old method (replay: mec_refused -> baseline)
        base["w_width_adoption"] = {**meta, "status": "NOT_APPLIED_MEC_REFUSED", "error": str(exc)[:300],
                                    "added_head": details["added_head"]}
        return base
    cap = int(baseline_mec["ticket_count"])
    final = cap_tickets(wide_mec["tickets"], cap)
    widened["w_width_adoption"] = {
        **meta, "status": "APPLIED", **details,
        "ticket_cap": cap,
        "baseline_ticket_count": cap,
        "baseline_required_capital": int(baseline_mec["minimum_required_capital"]),
        "baseline_mec_sha256": baseline_mec["sha256"],
        "baseline_tickets": deepcopy(baseline_mec["tickets"]),
        "widened_mec_ticket_count": int(wide_mec["ticket_count"]),
        "widened_mec_sha256": wide_mec["sha256"],
        "final_ticket_count": len(final),
        "final_required_capital": sum(int(t.get("stake", 0)) for t in final),
    }
    return widened


def _unwiden(request):
    rec = request["w_width_adoption"]
    base = deepcopy(request)
    base.pop("w_width_adoption", None)
    head = str(rec["added_head"])
    base["role_registry"] = [deepcopy(rec["original_w_row"])
                             if x.get("column") == "W" and str(x.get("runner_id")) == head else x
                             for x in base["role_registry"]]
    base["pair_dispositions"] = [x for x in base.get("pair_dispositions") or [] if x.get("reason") != MIRROR_REASON]
    base["third_dispositions"] = [x for x in base.get("third_dispositions") or [] if x.get("reason") != MIRROR_REASON]
    base["purchased_heads"] = [x for x in base.get("purchased_heads") or [] if str(x) != head]
    return base


def same_budget_plan(request, mec):
    """(plan used for capital and tickets, record or None). ``mec`` stays the full widened MEC.

    The baseline is rebuilt from the request itself (never trusted from the record) and must match.
    """
    rec = request.get("w_width_adoption")
    if not isinstance(rec, dict) or rec.get("status") != "APPLIED":
        return mec, rec if isinstance(rec, dict) else None
    # The record's widened MEC was built pre-KRS (no KRS utility). The live MEC carries the KRS utility only as
    # the non-capitalized audit field krs_shadow_noncapitalized, which changes its sha256 but not its tickets.
    # Rebuild the widened MEC from the request itself and require both the recorded sha and identical tickets.
    rebuilt = _mec({k: v for k, v in request.items() if k != "w_width_adoption"})
    if (rebuilt.get("sha256") != rec.get("widened_mec_sha256")
            or rebuilt.get("tickets") != mec.get("tickets")
            or mec.get("krs_shadow_capital_authority") not in (False, None)):
        raise WWidthAdoptionError("W_WIDTH_WIDENED_MEC_MISMATCH")
    baseline = _mec(_unwiden(request))
    if (baseline["sha256"] != rec.get("baseline_mec_sha256")
            or int(baseline["ticket_count"]) != int(rec.get("ticket_cap"))
            or baseline["tickets"] != rec.get("baseline_tickets")):
        raise WWidthAdoptionError("W_WIDTH_BASELINE_MISMATCH")
    tickets = cap_tickets(mec["tickets"], int(rec["ticket_cap"]))
    total = sum(int(t.get("stake", 0)) for t in tickets)
    if len(tickets) > int(rec["baseline_ticket_count"]) or total > int(rec["baseline_required_capital"]):
        raise WWidthAdoptionError("W_WIDTH_SAME_BUDGET_EXCEEDED")
    kept = {str(t.get("bet_type")).upper() for t in tickets}
    dispositions = [row if row.get("status") != "PURCHASED" or str(row.get("bet_type")).upper() in kept
                    else {"bet_type": row.get("bet_type"), "status": "EVIDENCE-RANKED-LOWER",
                          "reason": "W_WIDTH_SAME_BUDGET_CAP"}
                    for row in mec.get("bet_type_dispositions") or []]
    plan = {**mec, "tickets": tickets, "ticket_count": len(tickets), "minimum_required_capital": total,
            "bet_type_dispositions": dispositions,
            "w_width_same_budget_cap": int(rec["ticket_cap"]),
            "w_width_full_mec_ticket_count": int(mec["ticket_count"])}
    out = {**deepcopy(rec), "final_tickets_sha256": _sha(tickets), "dropped_ticket_count": len(mec["tickets"]) - len(tickets)}
    return plan, out
