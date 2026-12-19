"""Visibility of explicit OOS exclusions, not eligibility certification.

Synthetic dictionary controls only. No stored measurements, archive, signup or
result submission. The YAML is treated as source text and never executed.
"""

from collections import Counter
from copy import deepcopy
from itertools import permutations
from datetime import datetime
import re

import lab as L
import chain
import readback_audit as rb
from formal_oos_policy import request_oos_policy
from krs_oos_promotion_gate import build_oos_measurement, evaluate_r30
from jra_production_postresult import build_result_request
from post_result_learning import build_post_result_review
from jra_aki_capital_preflight import sha
import settlement_audit
import oos_audit

RESULT_WF = L.ROOT / ".github/workflows/km-formal-result-runner.yml"


def trace():
    assert rb.check_workflow()
    text = RESULT_WF.read_text()
    expected = [
        'if len((p.get("official_result") or {}).get("top3_orders") or [])>1:',
        "oos=build_oos_measurement(review,final_artifact,p)",
        "if os.path.exists(canonical_result_path):",
        'historical_orders=(canonical_result.get("official_result") or {}).get("top3_orders") or []',
        "if len(historical_orders)>1:",
        "measurements.append(json.load(fh))",
        "r30=evaluate_r30(measurements)",
    ]
    loc = [text.index(x) for x in expected]
    assert loc == sorted(loc)
    return [text[:i].count("\n") + 1 for i in loc]


def diagnostic(origin, final, result, *, verified_origin_sha=None):
    """A verified source for the original request must supply its digest separately."""
    problems = set()
    if not isinstance(origin, dict) or not origin:
        problems.add("ORIGIN_UNAVAILABLE")
    else:
        if not verified_origin_sha or sha(origin) != verified_origin_sha:
            problems.add("ORIGIN_WITNESS_UNCONFIRMED")
        for key in (
            "race_id",
            "prediction_cutoff",
            "source_snapshot_sha256",
            "scheduled_post_at",
            "family_id",
        ):
            if not origin.get(key) or origin.get(key) != final.get(key):
                problems.add("ORIGIN_MISMATCH:" + key)
        if origin.get("temporal_mode", "FORMAL-PRE-RACE") != "FORMAL-PRE-RACE":
            problems.add("ORIGIN_REPLAY")
        proof = (final.get("final_prediction_package") or {}).get("bvi_consumption_ledger") or {}
        if (proof.get("static_execution_proof") or {}).get("execution_class") == "ACCEPTANCE_REPLAY":
            problems.add("PACKAGED_ACCEPTANCE_REPLAY")
    for label, r in (("ORIGIN", origin), ("FINAL", final), ("RESULT", result)):
        if not r:
            continue
        for key in ("oos_eligible", "acceptance_only"):
            if key in r and type(r[key]) is not bool:
                problems.add(label + "_UNTYPED:" + key)
        policy = request_oos_policy(r)
        if not policy["oos_allowed"]:
            problems.add(label + "_" + policy["oos_exclusion_reason"])
    official = (result or {}).get("official_result") or {}
    order = official.get("top3")
    orders = official.get("top3_orders")
    if official.get("dead_heat") or orders is not None and orders != [order]:
        problems.add("NOT_SINGLE_ORDER")
    if (
        not isinstance(order, list)
        or len(order) != 3
        or not all(type(n) is int and 1 <= n <= 18 for n in order)
        or len(set(order)) != 3
    ):
        problems.add("INVALID_OUTCOME")
    if final.get("race_id") != result.get("race_id"):
        problems.add("RESULT_MISMATCH")
    ref = result.get("frozen_prediction_ref") or {}
    for target, key in (
        ("immutable_final_sha256", "sha256"),
        ("final_receipt_sha256", "final_receipt_sha256"),
    ):
        if not final.get(key) or ref.get(target) != final[key]:
            problems.add("UNBOUND:" + target)
    return sorted(problems)


def join(final, order, *, tie=False):
    evidence = dict(
        sha256=sha(list(order)),
        captured_at=chain.DAY + "15:43:00+09:00",
        parsed={
            "runners": [
                dict(horse_no=no, finish=1 if tie and rank <= 2 else rank)
                for rank, no in enumerate(order, 1)
            ]
        },
    )
    result = build_result_request(final, settlement_audit.official(order, tie=tie), evidence)
    review = build_post_result_review(result, final, review_semantics="DECISION_AWARE_V3")
    row = build_oos_measurement(review, final, result)
    return result, review, row


def experiment(market):
    q, source, final, *_ = rb.origin(market)
    assert q["oos_eligible"] is False and q["acceptance_only"] is False
    assert not request_oos_policy(q)["oos_allowed"]
    assert final["temporal_mode"] == "FORMAL-PRE-RACE"
    assert (
        final["final_prediction_package"]["bvi_consumption_ledger"]["static_execution_proof"][
            "execution_class"
        ]
        == "FORMAL_PRE_RACE_ACTUAL_COMPUTATION"
    )
    counts = Counter()
    for order in permutations([1, 2, 3]):
        result, review, row = join(final, order)
        assert all("oos_eligible" not in item for item in (final, result))
        assert all("acceptance_only" not in item for item in (final, result))
        assert row["production_effect"] == "NONE"
        counts["orders"] += 1
        counts["unit_eligible"] += int(row["eligible"])
        counts["result_flag_only"] += int(
            build_oos_measurement(review, final, dict(result, oos_eligible=False))["eligible"]
        )
        counts["explicit_acceptance_result"] += int(
            build_oos_measurement(review, final, dict(result, acceptance_only=True))["eligible"]
        )
        preexisting = set(oos_audit.reasons(final, result))
        assert (
            "OPT_OUT_OR_ACCEPTANCE" not in preexisting
            and "PACKAGED_ACCEPTANCE_REPLAY" not in preexisting
        )
        assert "VERIFICATION_UNCONFIRMED" in preexisting
        assert diagnostic(q, final, result) == [
            "ORIGIN_REQUEST_OOS_DISABLED",
            "ORIGIN_WITNESS_UNCONFIRMED",
        ]
        counts["origin_disabled_detected"] += int(
            "ORIGIN_REQUEST_OOS_DISABLED" in diagnostic(q, final, result, verified_origin_sha=sha(q))
        )
    tied, _, measurement = join(final, [1, 2, 3], tie=True)
    assert len(tied["official_result"]["top3_orders"]) == 2
    assert "NOT_SINGLE_ORDER" in diagnostic(q, final, tied)
    return dict(
        synthetic_only=True,
        counts=dict(counts),
        tie_would_skip_current_result_branch=True,
        tie_unit_eligible=measurement["eligible"],
        forward_races=0,
        results_submitted=0,
    )


def legacy_loop(records):
    """Mirror only the historical-order filter at lines 374–396, not the workflow."""
    rows = []
    for filename, measurement, canonical in records:
        if not filename.endswith(".json"):
            continue
        if canonical is not None:
            orders = (canonical.get("official_result") or {}).get("top3_orders") or []
            if len(orders) > 1:
                continue
        rows.append(measurement)
    return evaluate_r30(rows)


def audit_index(records):
    """Report count discrepancies, with no authority to admit observations."""
    reasons = Counter()
    counts = Counter(x.get("race_id") for _, x, _ in records)
    for filename, m, canonical in records:
        rid = m.get("race_id")
        match = re.fullmatch(r"KM-JRA-[A-Z]{3}-(\d{8})-R(\d{2})", str(rid))
        if not match or int(match[2]) == 0:
            reasons["ID_FORMAT"] += 1
        else:
            try:
                datetime.strptime(match[1], "%Y%m%d")
            except ValueError:
                reasons["ID_DATE"] += 1
        if filename != str(rid) + ".json":
            reasons["NAME_ID"] += 1
        if counts[rid] > 1:
            reasons["DUPLICATED_RACE_ROWS"] += 1
        if m.get("sha256") != sha({k: v for k, v in m.items() if k != "sha256"}):
            reasons["MEASUREMENT_HASH"] += 1
        if not canonical:
            reasons["RESULT_UNAVAILABLE"] += 1
            continue
        if canonical.get("race_id") != rid:
            reasons["RESULT_ID"] += 1
        if not request_oos_policy(canonical)["oos_allowed"]:
            reasons["RESULT_EXCLUSION"] += 1
        official = canonical.get("official_result") or {}
        top = official.get("top3")
        if (
            not isinstance(top, list)
            or len(top) != 3
            or not all(type(n) is int and 1 <= n <= 18 for n in top)
            or len(set(top)) < 3
        ):
            reasons["TOP3_INVALID"] += 1
        orders = official.get("top3_orders")
        if official.get("dead_heat") or orders is not None and orders != [top]:
            reasons["NOT_SINGLE_ORDER"] += 1
    return dict(
        problems=dict(sorted(reasons.items())),
        raw=len(records),
        distinct=len(counts),
        eligibility_granted=False,
    )


def threshold_controls():
    # 29 distinct fictional labels plus ONE artificial test of the counting rule.
    # These are bookkeeping inputs, never genuinely eligible records.
    rows = []
    for i in range(30):
        rid = f"KM-JRA-NKY-2099010{1 + i // 10}-R{i % 10 + 1:02}"
        row = dict(race_id=rid, eligible=True, synthetic_only=True)
        row["sha256"] = sha(row)
        rows.append((rid + ".json", row, dict(race_id=rid, official_result=dict(top3=[1, 2, 3]))))
    nine = rows[:29]
    variants = {}
    for name in (
        "reference",
        "missing_result",
        "tied",
        "single_flag",
        "excluded",
        "different_id",
        "copied",
        "wrong_hash",
    ):
        file, m, r = deepcopy(rows[-1])
        if name == "missing_result":
            r = None
        elif name == "tied":
            r["official_result"].update(dead_heat=True, top3_orders=[[1, 2, 3], [2, 1, 3]])
        elif name == "single_flag":
            r["official_result"].update(dead_heat=True)
        elif name == "excluded":
            r["oos_eligible"] = False
        elif name == "different_id":
            r["race_id"] = rows[0][1]["race_id"]
        elif name == "copied":
            m = deepcopy(rows[0][1])
        elif name == "wrong_hash":
            m["sha256"] = "f" * 64
        batch = nine + [(file, m, r)]
        observed = legacy_loop(batch)
        assert not observed["automatic_production_promotion"]
        variants[name] = dict(legacy_count=observed["eligible_races"], **audit_index(batch))
    return variants


def run():
    return dict(
        result_workflow_lines=trace(),
        eligible_real_races=0,
        threshold_controls=threshold_controls(),
        market=experiment(True),
        paper=experiment(False),
    )
