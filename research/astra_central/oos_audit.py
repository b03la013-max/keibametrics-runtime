"""Exclusion diagnostics only. An empty list of reasons does NOT confer Forward eligibility."""

from collections import defaultdict
from datetime import datetime
from analysis.jra_krs_calibration import REGISTERED_ENGINE
from formal_oos_policy import request_oos_policy
from jra_aki_capital_preflight import sha


def reasons(
    final,
    result,
    *,
    signed_final_verified=False,
    result_verified=False,
    registered_at=None,
    archived_at=None,
    observed_at=None,
):
    errors = []
    if not (signed_final_verified is True and result_verified is True):
        errors.append("VERIFICATION_UNCONFIRMED")
    if not registered_at:
        errors.append("PREREGISTRATION_UNCONFIRMED")
    if not request_oos_policy(result)["oos_allowed"] or not request_oos_policy(final)["oos_allowed"]:
        errors.append("OPT_OUT_OR_ACCEPTANCE")
    package = final.get("final_prediction_package") or {}
    proof = (package.get("bvi_consumption_ledger") or {}).get("static_execution_proof") or {}
    execution_class = proof.get("execution_class")
    if execution_class == "ACCEPTANCE_REPLAY":
        errors.append("PACKAGED_ACCEPTANCE_REPLAY")
    elif execution_class != "FORMAL_PRE_RACE_ACTUAL_COMPUTATION":
        errors.append("STATIC_EXECUTION_CLASS_UNCONFIRMED")
    if final.get("temporal_mode") != "FORMAL-PRE-RACE":
        errors.append("NOT_PRE_RACE")
    rid = final.get("race_id")
    if not isinstance(rid, str) or not rid.startswith("KM-JRA-") or result.get("race_id") != rid:
        errors.append("RACE_ID")
    receipt = (final.get("final_receipt") or {}).get("receipt") or {}
    refs = result.get("frozen_prediction_ref") or {}
    if (
        not receipt
        or receipt.get("race_id") != rid
        or receipt.get("phase") != "FINAL"
        or receipt.get("status") != "PASS"
        or sha(receipt) != final.get("final_receipt_sha256")
        or refs.get("final_receipt_sha256") != sha(receipt)
    ):
        errors.append("RECEIPT_BINDING")
    if sha({k: v for k, v in final.items() if k != "sha256"}) != final.get("sha256") or refs.get(
        "immutable_final_sha256"
    ) != final.get("sha256"):
        errors.append("FINAL_BINDING")
    engine = (final.get("krs_run_receipt") or {}).get("receipt") or {}
    if (
        tuple(engine.get(k) for k in ("engine_version", "engine_sha256", "parameter_map_sha256"))
        != REGISTERED_ENGINE
    ):
        errors.append("ENGINE_NOT_CONFIRMED")
    official = result.get("official_result") or {}
    order = official.get("top3") or []
    if official.get("dead_heat") or len(official.get("top3_orders") or []) > 1:
        errors.append("TIE_NOT_SINGLE_ORDER")
    summary = (final.get("krs_prediction_utility") or {}).get("summary") or []
    ids = [x.get("horse_no") for x in summary]
    if (
        len(order) != 3
        or any(type(n) is not int or not 1 <= n <= 18 for n in order)
        or len(set(order)) != 3
        or not set(order) <= set(ids)
        or len(set(ids)) != len(ids)
    ):
        errors.append("INCOMPLETE_ORDER_OR_SUMMARY")
    try:
        dates = [
            datetime.fromisoformat(v)
            for v in (
                registered_at,
                final["prediction_cutoff"],
                receipt["timestamp"],
                archived_at,
                final["scheduled_post_at"],
                observed_at,
            )
        ]
        if not all(t.utcoffset() is not None for t in dates):
            raise ValueError
        reg, cut, ts, archive, post, observed = dates
        if not (reg <= cut < post and reg <= ts <= archive < post < observed):
            errors.append("TIME_ORDER")
    except (TypeError, KeyError, ValueError):
        errors.append("TIME_MISSING_OR_INVALID")
    return errors


def unique_records(rows):
    """Use one row per race and reject conflicting duplicate measurements."""
    groups = defaultdict(dict)
    for row in rows:
        rid = row.get("race_id")
        if not isinstance(rid, str) or not rid.startswith("KM-JRA-"):
            raise ValueError("INVALID_RACE_ID")
        groups[rid][sha(row)] = row
    if any(len(x) != 1 for x in groups.values()):
        raise ValueError("CONFLICTING_RACE_ROWS")
    return [next(iter(v.values())) for v in groups.values()]


def active_market(source):
    """Diagnose the declared/active difference without filling or renumbering ranks."""
    ids = [r["runner_id"] for r in source["jra_official_runner_universe"]["runners"]]
    entries = [r for r in source["jra_official_race_card_detail"]["runners"] if r["runner_id"] in ids]
    if (
        len(set(ids)) != len(ids)
        or len(entries) != len(ids)
        or set(ids) != {x["runner_id"] for x in entries}
        or not all(type(x["popularity_rank"]) is int and x["status"] == "ACTIVE" for x in entries)
        or sorted(x["popularity_rank"] for x in entries) != list(range(1, len(ids) + 1))
    ):
        raise ValueError("MARKET_INCOMPLETE_OR_AMBIGUOUS")
    return [x["runner_id"] for x in sorted(entries, key=lambda x: x["popularity_rank"])]
