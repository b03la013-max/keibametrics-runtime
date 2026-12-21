"""Cross-check mirrored evidence on artificial current JRA FINAL structures.

Call only after signature verification. This never confers trust or publishes anything.
"""

from datetime import datetime
from jra_aki_capital_preflight import sha
from checks import chronology


def digest(obj):
    return sha({k: v for k, v in obj.items() if k != "sha256"})


def flags(final, source):
    package = final["final_prediction_package"]
    result = []
    try:
        chronology(final, source)
    except (KeyError, TypeError, ValueError):
        result.append("SOURCE_CLOCK_MISMATCH")
    for key in (
        "temporal_audit",
        "minimum_efficient_coverage",
        "capital_policy_decision",
        "index_provenance_hash",
        "source_snapshot_sha256",
    ):
        if package.get(key) is None or sha(package[key]) != sha(final.get(key)):
            result.append("MIRROR:" + key)
    if not source.get("source_snapshot_sha256") or package.get("source_snapshot_sha256") != source.get(
        "source_snapshot_sha256"
    ):
        result.append("SOURCE_LINK")
    clocks = package.get("temporal_audit") or {}
    for key, ref in (
        ("scheduled_post_at", final.get("scheduled_post_at")),
        ("prediction_cutoff", final.get("prediction_cutoff")),
        ("final_freeze_at", final.get("final_freeze_timestamp")),
        ("source_freeze_at", source.get("source_freeze_at")),
        ("static_computed_at", final.get("static_computed_at")),
    ):
        if not clocks.get(key) or clocks.get(key) != ref:
            result.append("CLOCK:" + key)
    # A deadline failure is a diagnostic for the preregistered C2 criterion.
    # The workflow itself also uses a distinct pre-post guard.
    try:
        signed = datetime.fromisoformat(final["final_receipt"]["receipt"]["timestamp"])
        cut = datetime.fromisoformat(clocks["prediction_cutoff"])
        if signed.utcoffset() is None or cut.utcoffset() is None:
            raise ValueError
        if signed > cut:
            result.append("C2_SIGNED_AFTER_CUTOFF")
    except (ValueError, KeyError, TypeError):
        result.append("C2_UNKNOWN")
    if clocks.get("clock_consistency") != "PASS":
        result.append("TEMPORAL_AUDIT_NOT_PASS")
    stages = {
        k: v for k, v in (package.get("execution_stage_manifest") or {}).items() if k != "FINAL_VERIFIED"
    }
    if not stages or sha(stages) != package.get("execution_stage_manifest_sha256"):
        result.append("STAGE_BINDING")
    if (stages.get("PRE_FINAL_TEMPORAL_VERIFIED") or {}).get("scheduled_post_at") != clocks.get(
        "scheduled_post_at"
    ):
        result.append("STAGE_POST_TIME")
    utility = final.get("krs_prediction_utility") or {}
    if utility.get("sha256") != digest(utility) or utility.get("sha256") != (
        package.get("krs_prediction_utility_shadow") or {}
    ).get("utility_sha256"):
        result.append("UTILITY_LINK")
    ledger = package.get("bvi_consumption_ledger") or {}
    tickets = final["final_ticket"]["tickets"]
    actual = dict(
        krs_run_receipt=sha(final["krs_run_receipt"]),
        mec=sha(package.get("minimum_efficient_coverage")),
        capital=sha(package.get("capital_policy_decision")),
        ticket_transport=sha(tickets),
    )
    if ledger.get("sha256") != digest(ledger) or actual != ledger.get("final_downstream_hashes"):
        result.append("DOWNSTREAM_LINK")
    return sorted(result)
