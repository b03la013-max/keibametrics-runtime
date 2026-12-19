"""Offline cross-check of synthetic C2 counts. No authority to classify a real meeting."""

from collections import Counter
from datetime import datetime, timedelta, timezone
from math import isfinite


JST = timezone(timedelta(hours=9))


def _race_id(row):
    value = row.get("id")
    if (
        type(value) not in (str, int)
        or (isinstance(value, str) and value.strip() != value)
        or value == ""
    ):
        raise ValueError("UNRESOLVED_SCHEDULE_ID")
    return value


def _moment(value):
    t = datetime.fromisoformat(value)
    if t.utcoffset() is None:
        raise ValueError("NAIVE_CLOCK")
    return t.astimezone(JST)


def _day(rows):
    dates = set()
    unknown = False
    for row in rows:
        if row.get("kind") not in ("FLAT", "JUMP"):
            raise ValueError("UNKNOWN_SCOPE")
        try:
            dates.add(_moment(row["post"]).date())
        except (ValueError, TypeError, KeyError, OverflowError):
            unknown = True
    if len(dates) > 1:
        raise ValueError("MULTIPLE_EVALUATION_DAYS")
    return next(iter(dates)).isoformat() if dates and not unknown else None


def classify(rows):
    day = _day(rows)
    if len({_race_id(r) for r in rows}) != len(rows):
        raise ValueError("DUPLICATE_SCHEDULE_ENTRY")
    failures = Counter()
    unconfirmed_day = day is None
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
            at, cut, post = [_moment(row[k]) for k in ("at", "cutoff", "post")]
            if not cut < post or (at <= cut and at.date() != post.date()):
                raise ValueError
        except (KeyError, ValueError, TypeError, OverflowError):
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
        else ("UNKNOWN" if not flat or unknown or unconfirmed_day else "WITHIN_LIMITS")
    )
    return dict(
        synthetic_only=True,
        evaluation_day_jst=day,
        flat=flat,
        jumps=jumps,
        failed=failed,
        unknown=unknown,
        repeated=repeated,
        c2=result,
        technical_rollback_exceeded=(
            10 * failed > flat if flat and not unknown and not unconfirmed_day else None
        ),
        adoption_authority=False,
    )


def reconcile_schedule(schedule, observations, independent, settled):
    """Artificial identifiers only. C3/4 flags describe scope, never quality or adoption."""
    ids = {_race_id(row) for row in schedule}
    for r in schedule:
        if set(r) - {"id", "kind", "cutoff", "post"}:
            raise ValueError("OBSERVATION_IN_SCHEDULE")
    if len(ids) != len(schedule):
        raise ValueError("DUPLICATE_SCHEDULE_ENTRY")
    seen = {}
    for row in observations:
        k = _race_id(row)
        if k not in ids or k in seen:
            raise ValueError("UNEXPECTED_OR_DUPLICATE_OBSERVATION")
        if any(f in row for f in ("kind", "cutoff", "post")):
            raise ValueError("SCHEDULE_OVERRIDE")
        seen[k] = row
    all_rows = [dict(r, **seen.get(r["id"], {"terminal": "NOT_RUN"})) for r in schedule]
    counts = classify(all_rows)
    signed = {
        r["id"]
        for r in all_rows
        if r.get("terminal") == "FULL_FORMAL_E2E_PASS"
        or r.get("signed_final_reached") is True
        or r.get("signed_saved_readback") is True
    }

    uncertain = sum(
        1
        for r in all_rows
        if r["id"] not in signed
        and r.get("signed_final_reached") is not False
        and r.get("terminal") != "NOT_RUN"
    )
    contradictory = sum(
        1
        for r in all_rows
        if r["id"] in signed
        and (r.get("signed_final_reached") is False or r.get("terminal") == "NOT_RUN")
    )

    def coverage(required, provided):
        provided = [_race_id({"id": i}) for i in provided]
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
        c3_scope_uncertain=uncertain,
        c3_scope_contradictions=contradictory,
        # Registered C4 says all races on the evaluation day. The C2
        # clarification on jump races is not a C3 or C4 exemption.
        c4_membership=coverage(ids, settled),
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

    if (
        not isinstance(left.get("race_id"), str)
        or not left["race_id"].strip()
        or left["race_id"] != right.get("race_id")
    ):
        raise ValueError("C1_RACE_UNRESOLVED")
    lhs, rhs = by_number(left), by_number(right)
    counters = Counter()
    faults = Counter()

    def fixed_value(x):
        if type(x) in (float, int):
            return isfinite(x)
        if isinstance(x, str):
            return bool(x.strip())
        if isinstance(x, (list, tuple)):
            return bool(x) and all(fixed_value(item) for item in x)
        return False

    def unresolved(key):
        counters["unknown"] += 1
        faults[key] += 1

    def check(a, b, fields):
        for k in fields:
            x, y = a.get(k), b.get(k)
            if not fixed_value(x) or not fixed_value(y):
                unresolved(k)
            elif type(x) is type(y) and x == y:
                counters["equal"] += 1
            else:
                counters["different"] += 1
                faults[k] += 1

    # Fixed fields may still be compared descriptively at different
    # instants. Do not label the resulting counts a same-time comparison.
    for key in ("source_freeze_at", "prediction_cutoff"):
        try:
            if _moment(left[key]) != _moment(right[key]):
                unresolved(key)
        except (KeyError, TypeError, ValueError, OverflowError):
            unresolved(key)
    for item in (left, right):
        try:
            if _moment(item["source_freeze_at"]) > _moment(item["prediction_cutoff"]):
                unresolved("post_cutoff_source")
                break
        except (KeyError, TypeError, ValueError, OverflowError):
            pass
    for i in set(lhs) | set(rhs):
        if i not in lhs or i not in rhs:
            counters["different"] += 1
            faults["runner_universe"] += 1
            continue
        a, b = lhs[i], rhs[i]
        check(a, b, ("horse_name", "frame_no", "assigned_weight", "jockey", "trainer", "status"))
        r, s = a.get("recent_runs"), b.get("recent_runs")
        if not all(isinstance(h, list) and all(isinstance(row, dict) for row in h) for h in (r, s)):
            unresolved("history_unavailable")
            continue
        # The adapter emits up to four recent rows. Counts are consistency
        # evidence only: a feed can be missing both rows AND starts.
        starts = [
            (item.get("career_record") or {}).get("starts")
            if isinstance(item.get("career_record"), dict)
            else None
            for item in (a, b)
        ]
        if any(type(n) is not int or n < 0 or len(h) != min(n, 4) for h, n in zip((r, s), starts)):
            unresolved("history_scope")
        if not r and not s and starts == [0, 0]:
            unresolved("empty_history_not_independently_confirmed")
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
