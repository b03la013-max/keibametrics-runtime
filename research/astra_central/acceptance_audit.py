"""Offline cross-check of synthetic C2 counts. No authority to classify a real meeting."""

from collections import Counter
from datetime import datetime


def classify(rows):
    if len({r["id"] for r in rows}) != len(rows):
        raise ValueError("DUPLICATE_SCHEDULE_ENTRY")
    failures = Counter()
    unknown = 0
    flat = 0
    jumps = 0
    for row in rows:
        if row.get("kind") == "JUMP":
            jumps += 1
            continue
        if row.get("kind") != "FLAT":
            raise ValueError("UNKNOWN_SCOPE")
        flat += 1
        code = row.get("error_code")
        if code is not None:
            if not isinstance(code, str) or not code.strip():
                raise ValueError("MISSING_ERROR_CODE")
            failures[code.strip()] += 1
            continue
        terminal = row.get("terminal")
        if terminal in (None, "NOT_RUN"):
            failures["NOT_RUN"] += 1
            continue
        try:
            at, cut, post = [datetime.fromisoformat(row[k]) for k in ("at", "cutoff", "post")]
            if not all(t.utcoffset() is not None for t in (at, cut, post)) or not cut < post:
                raise ValueError
        except (KeyError, ValueError, TypeError):
            unknown += 1
            continue
        if at > cut:
            failures["DEADLINE"] += 1
        elif terminal == "FULL_FORMAL_E2E_PASS":
            if row.get("signed_saved_readback") is False:
                failures["READBACK"] += 1
            elif row.get("signed_saved_readback") is not True:
                unknown += 1
        elif terminal in ("PAPER", "NO_BET"):
            if row.get("reason") in {"NEWCOMER", "BUDGET"}:
                continue
            if row.get("reason") == "EXTERNAL_VARIATION_UNOBSERVABLE":
                failures["EXTERNAL_VARIATION_UNOBSERVABLE"] += 1
            else:
                unknown += 1
        elif terminal != "AKI_NO_BET_TERMINAL":
            unknown += 1
    failed = sum(failures.values())
    repeated = sorted(k for k, v in failures.items() if v >= 2)
    # Compare integers to avoid rounding around both strict thresholds.
    result = (
        "FAIL"
        if repeated or 20 * failed > flat
        else ("UNKNOWN" if not flat or unknown else "WITHIN_LIMITS")
    )
    return dict(
        synthetic_only=True,
        flat=flat,
        jumps=jumps,
        failed=failed,
        unknown=unknown,
        repeated=repeated,
        c2=result,
        technical_rollback_exceeded=(10 * failed > flat if flat and not unknown else None),
        adoption_authority=False,
    )


def reconcile_schedule(schedule, observations, independent, settled):
    """Artificial identifiers only. C3/4 flags describe scope, never quality or adoption."""
    ids = {row["id"] for row in schedule}
    if len(ids) != len(schedule):
        raise ValueError("DUPLICATE_SCHEDULE_ENTRY")
    seen = {}
    for row in observations:
        k = row.get("id")
        if k not in ids or k in seen:
            raise ValueError("UNEXPECTED_OR_DUPLICATE_OBSERVATION")
        if any(f in row for f in ("kind", "cutoff", "post")):
            raise ValueError("SCHEDULE_OVERRIDE")
        seen[k] = row
    all_rows = [dict(r, **seen.get(r["id"], {"terminal": "NOT_RUN"})) for r in schedule]
    counts = classify(all_rows)
    flat = {r["id"] for r in all_rows if r["kind"] == "FLAT"}
    signed = {
        r["id"] for r in all_rows if r["kind"] == "FLAT" and r.get("terminal") == "FULL_FORMAL_E2E_PASS"
    }

    def coverage(required, provided):
        if len(set(provided)) != len(provided):
            raise ValueError("DUPLICATE_CHECK")
        return dict(
            required=len(required),
            absent=len(required - set(provided)),
            unexpected=len(set(provided) - required),
        )

    return dict(
        c2=counts,
        c3_membership=coverage(signed, independent),
        c4_membership=coverage(flat, settled),
        adoption_authority=False,
    )


def compare_cards(left, right):
    """Diagnose fixed fields of two fabricated cards. Identity alignment precedes counting."""

    def by_number(card):
        rows = card["jra_official_race_card_detail"]["runners"]
        data = {x["horse_no"]: x for x in rows}
        if not data or len(data) != len(rows) or any(type(k) is not int or k <= 0 for k in data):
            raise ValueError("C1_NUMBER_UNRESOLVED")
        return data

    if not left.get("race_id") or left["race_id"] != right.get("race_id"):
        raise ValueError("C1_RACE_UNRESOLVED")
    lhs, rhs = by_number(left), by_number(right)
    counters = Counter()
    faults = Counter()

    def check(a, b, fields):
        for k in fields:
            x, y = a.get(k), b.get(k)
            if x in (None, "", []) or y in (None, "", []):
                counters["unknown"] += 1
                faults[k] += 1
            elif type(x) == type(y) and x == y:
                counters["equal"] += 1
            else:
                counters["different"] += 1
                faults[k] += 1

    for i in set(lhs) | set(rhs):
        if i not in lhs or i not in rhs:
            counters["different"] += 1
            faults["runner_universe"] += 1
            continue
        a, b = lhs[i], rhs[i]
        check(a, b, ("horse_name", "frame_no", "assigned_weight", "jockey", "trainer", "status"))
        r, s = a.get("recent_runs") or [], b.get("recent_runs") or []
        if len(r) != len(s):
            counters["different"] += 1
            faults["history_length"] += 1
        for u, v in zip(r, s):
            check(
                u,
                v,
                (
                    "date",
                    "venue",
                    "finish",
                    "field_size",
                    "distance_m",
                    "going",
                    "time",
                    "margin",
                    "passing_positions",
                ),
            )
    return dict(counts=dict(counters), fields=dict(faults), eligibility_granted=False)
