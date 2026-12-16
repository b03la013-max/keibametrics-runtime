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
