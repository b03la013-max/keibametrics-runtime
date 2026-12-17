"""Offline diagnostics for a subset of the JRA workflow's evidence fields.

The public workflow is read as text, never executed. No workflow receipt or
real signing material is fetched, written or required.
"""

import ast
from copy import deepcopy
from functools import lru_cache
from datetime import datetime
from textwrap import dedent
from collections import defaultdict
from jra_aki_capital_preflight import sha
from formal_request_validator import validate_pre_krs_request
from jra_delivery import signed_payload, verify_signed_final
from test_boundary import synthetic_final
import chain
import final_audit


@lru_cache
def inventory():
    """List call sites. Mutually exclusive and optional sites are not a required set."""
    lines = chain.WORKFLOW.read_text().splitlines()
    calls = defaultdict(list)
    for i, line in enumerate(lines):
        if not line.lstrip().startswith('stage("'):
            continue
        for n in range(1, 25):
            try:
                op = ast.parse(dedent("\n".join(lines[i : i + n]))).body[0].value
            except SyntaxError:
                continue
            if not isinstance(op, ast.Call) or op.func.id != "stage":
                raise ValueError("NOT_STAGE")
            calls[ast.literal_eval(op.args[0])].append((i + 1, tuple(x.arg for x in op.keywords)))
            break
        else:
            raise ValueError("INCOMPLETE_STAGE_CALL")
    return dict(calls)


def projection(q, src, final):
    """Project already computed quantities into the evidence schema of this synthetic route."""
    p = final["final_prediction_package"]
    cf = validate_pre_krs_request(q)
    pre = chain.pre_payload(q, cf)
    fields = pre["required_indices"]
    assert cf["runner_count"] * 20 == len(fields) == cf["canonical_formal_numeric_count"]
    mec = p["minimum_efficient_coverage"]
    width = p["w_width_adoption"]
    capital = p["capital_policy_decision"]
    ticket = final["final_ticket"]
    utility = final["krs_prediction_utility"]
    krs = final["krs_run_receipt"]
    kr = krs["receipt"]
    verified = {}

    def row(name, **evidence):
        sets = [keys for _, keys in inventory()[name]]
        if not any(None in keys or set(keys) == set(evidence) for keys in sets):
            raise ValueError("WORKFLOW_EVIDENCE_SCHEMA:" + name)
        if name in verified:
            raise ValueError("DUPLICATE_EVIDENCE")
        verified[name] = {"status": "PASS", **deepcopy(evidence)}

    row(
        "OFFICIAL_AKI_V21_PRE_KRS_VERIFIED",
        package_sha256=q["official_aki_package"]["sha256"],
        selection_sha256=q["aki_column_selection"]["sha256"],
    )
    row(
        "TEMPORAL_INPUT_VERIFIED",
        prediction_cutoff=q["prediction_cutoff"],
        source_freeze_at=src["source_freeze_at"],
        signed_source_prediction_cutoff=src["prediction_cutoff"],
        static_freeze_timestamp=q["static_freeze_timestamp"],
        scheduled_post_at=q["scheduled_post_at"],
        external_dispatch_deadline_at=q["external_dispatch_deadline_at"],
        mec_required=True,
    )
    row("SOURCE_SNAPSHOT_VERIFIED", sha256=cf["source_snapshot_sha256"])
    row("RUNNER_UNIVERSE_VERIFIED", runner_count=cf["runner_count"])
    row(
        "INDEX_PROVENANCE_VERIFIED",
        canonical_component_count=cf["canonical_component_count"],
        index_provenance_hash=q["index_provenance_hash"],
    )
    row("STATIC_PREDICTION_VERIFIED", ranking_complete=cf["ranking_complete"])
    row("ROLE_REGISTRY_VERIFIED", role_cell_count=cf["role_cell_count"])
    row("PAIR_DISPOSITIONS_VERIFIED", count=cf["pair_disposition_count"])
    row("THIRD_DISPOSITIONS_VERIFIED", count=cf["third_disposition_count"])
    row(
        "MEC_PRE_KRS_SEMANTIC_UNIVERSE_VERIFIED",
        available_bet_type_count=cf["available_bet_type_count"],
        fixed_ticket_cap=None,
    )
    row(
        "FULL_NUMERICAL_CALCULATION_VERIFIED",
        required_count=len(fields),
        calculated_count=sum(
            x["terminal_status"] == "CALCULATED"
            and x["formal_value"] is not None
            and not x["missing_flag"]
            for x in fields
        ),
        ruled_hold_count=0,
        not_applicable_count=0,
        unresolved_count=0,
    )
    row(
        "KRS_EXECUTION_VERIFIED",
        **{
            k: kr[k]
            for k in (
                "requested_run_count",
                "actual_run_count",
                "engine_sha256",
                "input_sha256",
                "output_sha256",
            )
        },
        receipt_sha256=sha(kr),
    )
    counts = {}
    for prefix in ("", "actionable_"):
        for output, key in (("role", "role"), ("pair", "ordered_pair"), ("third", "pair_third")):
            counts[prefix + output + "_proposal_count"] = len(
                utility.get(prefix + key + "_proposals") or []
            )
    row(
        "KRS_PREDICTION_UTILITY_CAPTURED",
        utility_class=utility["utility_class"],
        material_shadow_delta=utility["material_shadow_delta"],
        utility_sha256=utility["sha256"],
        **counts,
    )
    row("AKI_ACTUAL_TICKET_BINDING_VERIFIED", **p["aki_capital_preflight"])
    if width is not None:
        row(
            "W_WIDTH_SAME_BUDGET_VERIFIED",
            status=width["status"],
            added_head=width.get("added_head"),
            ticket_cap=width.get("ticket_cap"),
            full_mec_ticket_count=mec["ticket_count"],
            final_ticket_count=width["final_ticket_count"],
            baseline_required_capital=width.get("baseline_required_capital"),
            final_required_capital=width["final_required_capital"],
        )
    row(
        "MATERIAL_COVERAGE_UNIVERSE_VERIFIED",
        **{
            k: mec.get(k)
            for k in (
                "coverage_unit_count",
                "semantic_pair_count",
                "semantic_third_count",
                "semantic_tail_floor_count",
                "precompression_semantic_universe",
            )
        },
    )
    row(
        "MINIMUM_EFFICIENT_COVERAGE_VERIFIED",
        mec_sha256=mec["sha256"],
        fixed_ticket_cap=None,
        **{
            k: mec[k]
            for k in (
                "ticket_count",
                "minimum_required_capital",
                "material_coverage_ratio",
                "diagnostic_width_band",
            )
        },
    )
    row(
        "CAPITAL_POLICY_VERIFIED",
        **{
            k: capital[k]
            for k in (
                "profile",
                "mode",
                "compatibility",
                "decision",
                "required_capital",
                "capital_limit",
            )
        },
    )
    row("BET_TYPE_DISPOSITIONS_VERIFIED", verified=True, source="MEC_CAPITAL_POLICY")
    row("TICKET_CANONICAL_VERIFIED", ticket_count=len(ticket["tickets"]), source="MEC_CAPITAL_POLICY")
    row(
        "CAPITAL_COMPATIBILITY_VERIFIED",
        compatibility=capital["compatibility"],
        decision=capital["decision"],
        minimum_required_capital=mec["minimum_required_capital"],
        executable_investment=ticket["total_investment"],
    )
    row("FINAL_TICKET_FREEZE", final_freeze_timestamp=ticket["frozen_at"])
    row(
        "PRE_FINAL_TEMPORAL_VERIFIED",
        checked_at=chain.DAY + "14:56:30+09:00",
        scheduled_post_at=q["scheduled_post_at"],
    )
    return verified


def after_sign(final):
    return dict(
        status="PASS",
        receipt_sha256=final["final_receipt"]["receipt_sha256"],
        receipt_timestamp=final["final_receipt"]["receipt"]["timestamp"],
    )


def fixture(market=True):
    """Ephemeral test signature over a partial fixture, then the after-sign addition."""
    q, src, old, _, _ = chain.assemble(market=market)
    measured = projection(q, src, old)

    def before(final):
        final.update(
            deepcopy(
                {
                    k: v
                    for k, v in old.items()
                    if k not in ("sha256", "final_receipt", "final_receipt_sha256")
                }
            )
        )
        pkg = final["final_prediction_package"]
        pkg["execution_stage_manifest"] = final["execution_stage_manifest"] = deepcopy(measured)
        pkg["execution_stage_manifest_sha256"] = sha(measured)

    final, h, c = synthetic_final(before, signed_at=chain.SIGNED)
    expected = signed_payload(final)
    # In the workflow the two dictionary locations reference one object.
    final["execution_stage_manifest"]["FINAL_VERIFIED"] = after_sign(final)
    assert final["final_prediction_package"]["execution_stage_manifest"]["FINAL_VERIFIED"] == after_sign(
        final
    )
    assert expected == signed_payload(final)
    final["sha256"] = sha(final)
    assert verify_signed_final(final, h, c)
    assert not final_audit.flags(final, src)
    return measured, final, h, c


def inspect(measured, final):
    """Only compare the fields of the projection, without granting completion."""
    flags = []
    package = final["final_prediction_package"]
    stages = package.get("execution_stage_manifest") or {}
    if sha(stages) != sha(final.get("execution_stage_manifest")):
        flags.append("OUTER_COPY")
    before = {k: v for k, v in stages.items() if k != "FINAL_VERIFIED"}
    if sha(before) != package.get("execution_stage_manifest_sha256"):
        flags.append("PRE_DIGEST")
    for name, record in measured.items():
        if name not in before:
            flags.append("MISSING:" + name)
        elif sha(record) != sha(before[name]):
            flags.append("MISMATCH:" + name)
    if sha(stages.get("FINAL_VERIFIED")) != sha(after_sign(final)):
        flags.append("POST_RECEIPT")
    try:
        times = [
            datetime.fromisoformat(x)
            for x in (
                final["final_ticket"]["frozen_at"],
                before["PRE_FINAL_TEMPORAL_VERIFIED"]["checked_at"],
                final["final_receipt"]["receipt"]["timestamp"],
                final["scheduled_post_at"],
            )
        ]
        if (
            not all(t.utcoffset() is not None for t in times)
            or not times[0] <= times[1] <= times[2] < times[3]
        ):
            flags.append("TIME_ORDER")
    except (TypeError, KeyError, ValueError):
        flags.append("CLOCK_UNCHECKABLE")
    return dict(
        flags=sorted(flags),
        measured_pre_sign=len(measured),
        unassessed_pre_sign=sorted(set(inventory()) - set(measured) - {"FINAL_VERIFIED"}),
        external_verified=False,
        completion_granted=False,
    )


def exercise(market):
    m, final, h, c = fixture(market)
    status = inspect(m, final)
    assert not status["flags"]
    removed = 0
    for name in m:
        change = deepcopy(final)
        del change["final_prediction_package"]["execution_stage_manifest"][name]
        assert {"PRE_DIGEST", "MISSING:" + name} <= set(inspect(m, change)["flags"])
        removed += 1
    # These controls assess the display-side projection only. Never sent.
    post = deepcopy(final)
    post["execution_stage_manifest"]["FINAL_VERIFIED"]["receipt_timestamp"] = chain.FREEZE
    post["sha256"] = final_audit.digest(post)
    verify_signed_final(post, h, c)
    assert inspect(m, post)["flags"] == ["POST_RECEIPT"]
    outer = deepcopy(final)
    outer["execution_stage_manifest"] = deepcopy(outer["execution_stage_manifest"])
    outer["execution_stage_manifest"]["TICKET_CANONICAL_VERIFIED"]["ticket_count"] += 1
    outer["sha256"] = final_audit.digest(outer)
    verify_signed_final(outer, h, c)
    assert inspect(m, outer)["flags"] == ["OUTER_COPY"]
    return dict(
        synthetic_only=True,
        diagnostic=status,
        removed_stages_identified=removed,
        actual_tickets=len(final["final_ticket"]["tickets"]),
        expanded_count=m["W_WIDTH_SAME_BUDGET_VERIFIED"]["final_ticket_count"],
        width_status=m["W_WIDTH_SAME_BUDGET_VERIFIED"]["status"],
        computed_at=final["temporal_audit"]["static_computed_at"],
        outer_and_post_controls_detected=2,
    )


def run():
    return dict(
        call_sites=sum(map(len, inventory().values())),
        distinct_labels=len(inventory()),
        observed=exercise(True),
        paper=exercise(False),
    )
