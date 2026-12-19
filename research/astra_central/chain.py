"""Fictional in-process integration test. No workflow execution or trust assertions.

Only local call boundaries are exercised. External PRE_KRS, engine, storage,
publication, purchase, result submission and promotion do not take place.
"""

from copy import deepcopy
from itertools import permutations
from contextlib import chdir
from datetime import datetime, timezone
from unittest.mock import patch
from textwrap import dedent
import ast
import json
import lab as L
import bridge
import flow
import checks
from test_boundary import synthetic_final
from jra_delivery import verify_signed_final, build_publication
from jra_ticket_tree_renderer import render_ticket_tree
from jra_aki_capital_preflight import verify_aki_ticket_binding, sha
from jra_production_postresult import build_result_request
from jra_production_krs_contract import production_krs_payload, assert_production_krs_receipt
from jra_krs_measurement import build_krs_prediction_utility
from jra_bvi_consumption import build_bvi_consumption
from formal_temporal_audit import build_temporal_audit
from formal_request_validator import validate_pre_krs_request, ticket_capital_metrics
from prekrs_terminal_compat import adapt_calculator_output
from final_audit import flags
from post_result_learning import build_post_result_review, build_learning_state
from krs_oos_promotion_gate import build_oos_measurement
from formal_oos_policy import request_oos_policy
import settlement_audit
import oos_audit

DAY = "2099-01-01T"
FREEZE = DAY + "14:56:00+09:00"
SIGNED = DAY + "14:57:00+09:00"
WORKFLOW = L.ROOT / ".github/workflows/km-formal-request-runner.yml"


def keys(variable):
    """Read the literal field names from the public workflow. Never run workflow code."""
    text = WORKFLOW.read_text()
    start = text.index("          " + variable + "={\n")
    end = text.index("\n          }\n", start)
    tree = ast.parse(dedent(text[start:end] + "\n          }"))
    expr = tree.body[0].value
    if not isinstance(expr, ast.Dict):
        raise ValueError("NOT_A_LITERAL")
    return [ast.literal_eval(k) for k in expr.keys]


def pre_payload(q, conformance):
    inventory = []
    for r in q["runners"]:
        items = [
            dict(
                index_name=k,
                terminal_status="CALCULATED",
                transport_value=c["value"],
                formal_value=c["value"],
                missing_flag=False,
                calculation_rule_id=c["rule_id"],
                mapping_version=c["mapping_version"],
            )
            for k, c in r["canonical_components"].items()
        ]
        inventory.append(dict(runner_id=r["runner_id"], items=items))
    required = adapt_calculator_output(dict(runners=inventory))
    assert all(t["terminal_status"] == "CALCULATED" and not t["missing_flag"] for t in required)
    expected = {
        (r["runner_id"], k): r["canonical_components"][k]["value"] for r in q["runners"] for k in L.KEYS
    }
    assert len(expected) == len(required) and expected == {
        (t["runner_id"], t["name"]): t["formal_value"] for t in required
    }
    pre = dict(
        race_id=q["race_id"],
        runner_universe=[dict(horse_no=int(r["runner_id"]), name=r["name"]) for r in q["runners"]],
        required_indices=required,
        static_prediction=q["static_prediction"],
        prediction_cutoff=q["prediction_cutoff"],
        source_snapshot_sha256=conformance["source_snapshot_sha256"],
        index_provenance_hash=q["index_provenance_hash"],
        orchestration_ref=q["orchestration_ref"],
        krs_required=True,
        krs_executable=True,
    )
    assert set(pre) == set(keys("pre"))
    return pre


def response(payload):
    """Hand-specified artificial counts, no KRS or endorsement. Fixture never leaves this process."""
    orders = list(permutations([1, 2, 3]))
    counts = [7000, 3000, 4500, 1500, 2500, 1500]
    n = sum(counts)
    assert n == payload["input_data"]["simulation"]["run_count"]
    summary = []
    for no in range(1, 4):
        rates = [sum(count for seq, count in zip(orders, counts) if seq[k] == no) / n for k in range(3)]
        summary.append(
            {
                "horse_no": no,
                "SSR-W": rates[0],
                "SSR-P2": rates[1],
                "SSR-P3": rates[2],
                "SSR-T3": 1.0,
                "Robustness": "A",
            }
        )
    triples = [
        dict(W=a, P2=b, P3=c, count=m, frequency=m / n)
        for (a, b, c), m in sorted(zip(orders, counts), key=lambda z: -z[1])
    ]
    out = dict(
        summary=summary,
        synthetic_only=True,
        top_trifecta_occurrence=triples,
        top_exacta_occurrence=[{k: v for k, v in row.items() if k != "P3"} for row in triples],
        snapshot=dict(role_zones=dict(w_max_rank=1, p2_max_rank=2, p3_max_rank=3)),
    )
    receipt = dict(
        synthetic_only=True,
        status="EXECUTED",
        race_id=L.RACE,
        mode=payload["mode"],
        seed=payload["seed"],
        requested_run_count=n,
        actual_run_count=n,
        engine_sha256="a" * 64,
        input_class=payload["input_class"],
        input_sha256=sha(payload["input_data"]),
        output_sha256=sha(out),
    )
    result = dict(
        status="EXECUTED", output=out, run_receipt=dict(receipt=receipt, receipt_sha256=sha(receipt))
    )
    assert_production_krs_receipt(payload, result, expected_engine_sha256="a" * 64)
    checks.receipt_consistency(payload, result["run_receipt"])
    return result


def assemble(*, market=True):
    class Clock(datetime):
        @classmethod
        def now(cls, tz=timezone.utc):
            return datetime.fromisoformat(DAY + "14:51:00+09:00").astimezone(tz)

    b = flow.sample()
    if not market:
        del b["records"]["O1"]
    with patch("jra_execution_maturity_bridge.datetime", Clock):
        i, e, r = bridge.prepare(b)
    with chdir(L.ROOT):
        q = bridge.compile_production_auto_handoff(
            i, e, r, current_authority=L.AUTH, frozen_at=DAY + "14:52:00+09:00", root=L.ROOT
        )
    assert not request_oos_policy(q)["oos_allowed"]
    src = e["artifact"]
    cf = validate_pre_krs_request(q)
    pre = pre_payload(q, cf)
    assert len(pre["required_indices"]) == cf["canonical_formal_numeric_count"] == 60
    assert pre["static_prediction"]["ranking"] == q["static_prediction"]["ranking"]
    k = production_krs_payload(q)
    reply = response(k)
    checks.krs_inputs_consistent(q, reply)
    util = build_krs_prediction_utility(q, reply)
    run = reply["run_receipt"]
    mec = L.mec.build_mec_plan(q, util, strict_head_closure=True, min_stake=100)
    L.mec.validate_mec_plan(mec)
    binding = verify_aki_ticket_binding(q, mec, source=src, current_authority=L.AUTH, root=L.ROOT)
    assert binding["status"] == "PASS"
    plan, record = L.width.same_budget_plan(q, mec)
    capital = L.resolve_capital_policy(q, plan)
    tickets = [] if capital["no_bet"] else plan["tickets"]
    total = ticket_capital_metrics(tickets)["total_investment"]
    assert total == (0 if capital["no_bet"] else capital["required_capital"])
    proof = build_bvi_consumption(q, L.M, source_artifact=src)
    proof["final_downstream_hashes"] = dict(
        krs_run_receipt=sha(run), mec=sha(mec), capital=sha(capital), ticket_transport=sha(tickets)
    )
    proof["sha256"] = sha({k: v for k, v in proof.items() if k != "sha256"})
    clocks = build_temporal_audit(q, src, FREEZE)
    assert clocks["clock_consistency"] == "PASS"
    stage = {
        "PRE_FINAL_TEMPORAL_VERIFIED": {"synthetic": True, "scheduled_post_at": q["scheduled_post_at"]}
    }
    pkg = deepcopy(q["final_prediction_package"])
    pkg.update(
        synthetic_only=True,
        aki_capital_preflight=binding,
        temporal_audit=clocks,
        minimum_efficient_coverage=mec,
        capital_policy_decision=capital,
        execution_stage_manifest=stage,
        execution_stage_manifest_sha256=sha(stage),
        krs_prediction_utility_shadow=dict(utility_sha256=util["sha256"]),
        bvi_consumption_ledger=proof,
        w_width_adoption=record,
    )
    for k0 in (
        "aki_information_gate",
        "aki_column_selection",
        "index_provenance_hash",
        "source_snapshot_sha256",
        "official_aki_package",
        "official_aki_verification",
        "aki_compiler_receipt",
    ):
        pkg[k0] = deepcopy(q[k0])
    disposition = (
        plan["bet_type_dispositions"]
        if not capital["no_bet"]
        else [
            dict(bet_type=k1, status="NO-BET", reason=capital["reason"])
            for k1 in q["available_bet_types"]
        ]
    )
    ticket = dict(
        finalized=True,
        no_bet=capital["no_bet"],
        tickets=tickets,
        total_investment=total,
        frozen_at=FREEZE,
        available_bet_types=q["available_bet_types"],
        bet_type_dispositions=disposition,
        source_snapshot_sha256=q["source_snapshot_sha256"],
        orchestration_ref=q["orchestration_ref"],
    )
    outer = set(keys("immutable_final_artifact"))

    def prepare(final):
        # Only materialise fields needed by these pure functions from the public layout.
        final.update({key: deepcopy(q[key]) for key in outer if key in q})
        final.update(
            temporal_audit=clocks,
            final_freeze_timestamp=FREEZE,
            final_prediction_package=pkg,
            krs_run_receipt=run,
            final_ticket=ticket,
            minimum_efficient_coverage=mec,
            krs_prediction_utility=util,
            capital_policy_decision=capital,
            execution_stage_manifest=stage,
        )

    final, health, contract = synthetic_final(prepare, signed_at=SIGNED)
    final["sha256"] = sha(final)
    assert set(final) <= outer | {"sha256"}, set(final) - outer
    assert verify_signed_final(final, health, contract)
    assert not flags(final, src)
    return q, src, final, health, contract


def render_checked(final, health, contract):
    """Read verified, packaged AKI metadata in a temporary presentation view."""
    verify_signed_final(final, health, contract)
    gate = checked_gate(final)
    view = deepcopy(final)
    view["aki_information_gate"] = deepcopy(gate)
    return render_ticket_tree(view)


def checked_gate(final):
    """Consistency only, for the R56 fixture, after signature verification."""
    package = final["final_prediction_package"]
    gate = package.get("aki_information_gate")
    if not isinstance(gate, dict) or gate.get("status") not in ("LIMITED", "KNOWN"):
        raise ValueError("AKI_GATE_UNAVAILABLE")
    if "aki_information_gate" in final and final["aki_information_gate"] != gate:
        raise ValueError("AKI_GATE_COPY_DIVERGENCE")
    expected = package["official_aki_verification"]["calculation"]
    if expected != final["static_prediction"]["aki_jra_v21"]:
        raise ValueError("AKI_CALCULATION_COPY_DIVERGENCE")
    if (package.get("aki_compiler_receipt") or {}).get("information_gate") != gate:
        raise ValueError("AKI_COMPILER_GATE_DIVERGENCE")
    if (gate["status"], gate.get("action"), gate.get("reason")) not in {
        ("LIMITED", "PAPER", "EXTERNAL_VARIATION_UNOBSERVABLE"),
        ("KNOWN", "PAPER", "SOURCE_CONFLICT"),
        ("KNOWN", "ALLOW", "OBSERVED_EXTERNAL_SERIES"),
    }:
        raise ValueError("AKI_GATE_ACTION_DIVERGENCE")
    if (
        not gate.get("source_snapshot_sha256")
        or gate["source_snapshot_sha256"] != package.get("source_snapshot_sha256")
        or gate["source_snapshot_sha256"] != final.get("source_snapshot_sha256")
    ):
        raise ValueError("AKI_GATE_SOURCE_DIVERGENCE")
    if gate.get("action") == "PAPER" and (
        not final["final_ticket"]["no_bet"] or final["final_ticket"]["tickets"]
    ):
        raise ValueError("AKI_PAPER_WITH_TICKETS")
    return gate


def result_diagnostic(final, order, origin):
    evidence = dict(
        sha256=sha(list(order)),
        captured_at=DAY + "15:43:00+09:00",
        parsed=dict(runners=[dict(horse_no=no, finish=rank) for rank, no in enumerate(order, 1)]),
    )
    official = settlement_audit.official(order)
    request = build_result_request(final, official, evidence)
    ref = request["frozen_prediction_ref"]
    assert ref["immutable_final_sha256"] == final["sha256"]
    assert ref["final_receipt_sha256"] == final["final_receipt_sha256"]
    assert request["official_result"]["finish_order"] == list(order)
    expected = settlement_audit.check(final, official)
    assert request["settlement"] == expected
    review = build_post_result_review(request, final, review_semantics="DECISION_AWARE_V3")
    learned = build_learning_state(review, effective_time=DAY + "16:00:00+09:00")
    assert not learned["production_change_authorized"]
    assert learned["source_review_sha256"] == review["sha256"]
    assert expected["actual_purchase_pfs"] is None
    # Isolate the serializer and legacy evaluator. Never submit, write or enrol a row.
    raw = build_oos_measurement(review, final, request)
    marked = build_oos_measurement(review, final, dict(request, acceptance_only=True))
    assert not marked["eligible"] and not request_oos_policy(origin)["oos_allowed"]
    exclusions = oos_audit.reasons(final, request)
    assert "PACKAGED_ACCEPTANCE_REPLAY" in exclusions
    return dict(
        independent_exclusions=exclusions,
        payout=expected["total_payout"],
        pfs=expected["pfs"],
        actual_pfs=expected["actual_purchase_pfs"],
        raw_unit_eligible=raw["eligible"],
        explicitly_marked_eligible=marked["eligible"],
        result_request_flags=sorted(k for k in ("oos_eligible", "acceptance_only") if k in request),
        learning_bound=True,
        admitted_to_oos=False,
    )


def examine(market):
    q, src, final, health, contract = assemble(market=market)
    original = deepcopy(final)
    rendered, plain = build_publication(
        final, health=health, contract=contract, published_at=DAY + "14:58:00+09:00", run_url="synthetic"
    )
    checked = render_checked(final, health, contract)
    assert final == original
    assert checked["ticket_count"] == rendered["ticket_count"] == len(final["final_ticket"]["tickets"])
    assert (
        checked["total_investment"]
        == rendered["total_investment"]
        == final["final_ticket"]["total_investment"]
    )
    assert not rendered["user_delivery_verified"] and rendered["published_at"] is None
    cases = [result_diagnostic(final, order, q) for order in permutations([1, 2, 3])]
    assert final == original
    return dict(
        synthetic_only=True,
        source_local_signature_checked=True,
        pre_krs_cells=60,
        external_receipts_verified=False,
        external_krs_executed=False,
        clock_consistency=final["temporal_audit"]["clock_consistency"],
        gate=q["aki_information_gate"]["status"],
        action=q["aki_information_gate"]["action"],
        capital=final["capital_policy_decision"]["decision"],
        tickets=checked["ticket_count"],
        total_investment=checked["total_investment"],
        outer_gate="aki_information_gate" in final,
        outer_flags=sorted(k for k in ("oos_eligible", "acceptance_only") if k in final),
        plain_displays_100="外部変動 100.000" in plain,
        plain_displays_missing="比較観測不足" in plain,
        diagnostic_displays_missing="比較観測不足" in checked["text"],
        same_render=plain == checked["text"],
        published=False,
        signed_result=False,
        result_controls=cases,
    )


def run():
    return {k: examine(flag) for k, flag in (("observed", True), ("unavailable", False))}


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2, ensure_ascii=False))
