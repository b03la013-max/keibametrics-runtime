"""Research-only consistency checks. None grants trust or modifies an artifact."""

from datetime import datetime
from jra_aki_capital_preflight import sha


def source_findings(artifact, report):
    errors = set(artifact.get("errors") or [])
    active = {str(x["runner_id"]) for x in artifact["jra_official_runner_universe"]["runners"]}
    declared = {
        str(x["runner_id"])
        for x in artifact["jra_declared_runner_universe"]["runners"]
        if x["status"] == "ACTIVE"
    }
    if active != declared:
        errors.add("ACTIVE_MISMATCH")
    req = report.get("prepared_numerical_request") or {}
    ids = [str(x["runner_id"]) for x in req.get("runners", [])]
    if set(ids) != active or len(ids) != len(active):
        errors.add("FULL20_UNIVERSE_MISMATCH")
    for runner in req.get("runners", []):
        rid = str(runner["runner_id"])
        if len(runner.get("canonical_components") or {}) != 20:
            errors.add("FULL20_MISSING:" + rid)
    for sid in active:
        row = next(
            (
                x
                for x in artifact["jra_official_race_card_detail"]["runners"]
                if str(x["runner_id"]) == sid
            ),
            {},
        )
        if not all(row.get(k) for k in ("sire", "dam", "damsire")):
            errors.add("PEDIGREE_UNRESOLVED:" + sid)
    return sorted(errors)


def receipt_consistency(payload, run):
    """Additional checks only. The actual signature and /verify remain mandatory."""
    rid = payload["race_id"]
    race = payload["input_data"]["race"]
    if any(k in race and race[k] != rid for k in ("race_id", "prediction_id")):
        raise ValueError("INCONSISTENT_RACE_ID")
    if not isinstance(run.get("receipt"), dict) or run.get("receipt_sha256") != sha(run["receipt"]):
        raise ValueError("INCONSISTENT_RECEIPT_HASH")
    for key in ("seed", "requested_run_count", "actual_run_count"):
        if type(run["receipt"].get(key)) is not int:
            raise ValueError("INCONSISTENT_RECEIPT_TYPE")


def chronology(final, source):
    """Require the signed SOURCE to agree with the outer temporal metadata."""
    post = source["jra_race_context"]["scheduled_post_at"]
    if (
        source["race_id"] != final["race_id"]
        or source["prediction_cutoff"] != final["prediction_cutoff"]
        or datetime.fromisoformat(post) != datetime.fromisoformat(final["scheduled_post_at"])
    ):
        raise ValueError("SOURCE_FINAL_CONTEXT_MISMATCH")
    freeze, cutoff, final_at, signed, post_at = map(
        datetime.fromisoformat,
        (
            source["source_freeze_at"],
            source["prediction_cutoff"],
            final["final_freeze_timestamp"],
            final["final_receipt"]["receipt"]["timestamp"],
            post,
        ),
    )
    if not all(t.utcoffset() is not None for t in (freeze, cutoff, final_at, signed, post_at)):
        raise ValueError("NAIVE_TIME")
    if not (freeze <= cutoff < post_at and freeze <= final_at <= signed < post_at):
        raise ValueError("INCONSISTENT_CHRONOLOGY")


def krs_inputs_consistent(request, response):
    """For rank comparison only. Missing ranks must remain unmeasured."""
    from math import isfinite

    rows = response["output"]["summary"]
    ids = [r["horse_no"] for r in rows]
    expected = [int(r["runner_id"]) for r in request["runners"]]
    if (
        not ids
        or len(set(ids)) != len(ids)
        or any(type(x) is not int for x in ids)
        or sorted(ids) != sorted(expected)
    ):
        raise ValueError("UNIVERSE_MISMATCH")
    for k in ("SSR-W", "SSR-P2", "SSR-P3", "SSR-T3"):
        values = [r.get(k) for r in rows]
        if not all(type(v) in (int, float) and isfinite(v) and v >= 0 for v in values) or not any(
            values
        ):
            raise ValueError("RANK_UNAVAILABLE:" + k)
