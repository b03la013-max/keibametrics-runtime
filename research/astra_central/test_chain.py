"""Exercise local contracts together. Never materialize a receipt or run a workflow."""

from copy import deepcopy
import pytest

import chain
from final_audit import digest
from prekrs_terminal_compat import adapt_item
import oos_audit


@pytest.mark.parametrize(
    "market,tickets,amount,gate,action",
    [(True, 2, 200, "KNOWN", "ALLOW"), (False, 0, 0, "LIMITED", "PAPER")],
)
def test_two_flows(market, tickets, amount, gate, action):
    d = chain.examine(market)
    assert (d["gate"], d["action"], d["tickets"], d["total_investment"]) == (
        gate,
        action,
        tickets,
        amount,
    )
    assert d["pre_krs_cells"] == 60 and d["clock_consistency"] == "PASS"
    assert not d["external_krs_executed"] and not d["published"] and not d["signed_result"]
    assert not d["outer_gate"] and d["outer_flags"] == []
    assert d["plain_displays_100"] and not d["plain_displays_missing"]
    assert d["diagnostic_displays_missing"] is (not market)
    assert d["same_render"] is market
    assert len(d["result_controls"]) == 6
    for r in d["result_controls"]:
        assert r["result_request_flags"] == []
        assert r["raw_unit_eligible"] and not r["explicitly_marked_eligible"]
        assert "PACKAGED_ACCEPTANCE_REPLAY" in r["independent_exclusions"]
        assert not r["admitted_to_oos"] and r["actual_pfs"] is None
        assert r["learning_bound"]
        assert (r["pfs"] is None) is (not market)


@pytest.mark.parametrize(
    "field,reason",
    [
        ("gate", "AKI_GATE_COPY_DIVERGENCE"),
        ("source", "AKI_GATE_SOURCE_DIVERGENCE"),
        ("axis", "AKI_CALCULATION_COPY_DIVERGENCE"),
        ("signed_gate", "SIGNED_TICKET_PAYLOAD_MISMATCH"),
    ],
)
def test_presentation_guard(field, reason):
    q, src, f, h, c = chain.assemble()
    if field == "gate":
        f["aki_information_gate"] = dict(q["aki_information_gate"], status="LIMITED")
    elif field == "source":
        f["source_snapshot_sha256"] = "1" * 64
    elif field == "axis":
        f["static_prediction"]["aki_jra_v21"]["total"] += 1
    else:
        f["final_prediction_package"]["aki_information_gate"]["status"] = "LIMITED"
    f["sha256"] = digest(f)
    prior = deepcopy(f)
    with pytest.raises(ValueError, match=reason):
        chain.render_checked(f, h, c)
    assert f == prior


@pytest.mark.parametrize("status", ["RULED-HOLD", "NOT-APPLICABLE"])
def test_transport_token_is_not_a_number(status):
    row = adapt_item(
        dict(
            index_name="SYNTHETIC",
            terminal_status=status,
            transport_value=50,
            formal_value=None,
            missing_flag=True,
        ),
        1,
    )
    assert row["status"] == "CALCULATED" and row["terminal_status"] == status
    assert row["formal_value"] is None and row["value"] == 50 and row["missing_flag"]


def test_legacy_rows_without_evidence_remain_unconfirmed():
    assert "STATIC_EXECUTION_CLASS_UNCONFIRMED" in oos_audit.reasons({}, {})


def test_observed_with_conflict_is_still_paper():
    q, source, f, _, _ = chain.assemble()
    result = chain.L.compile_features(q, dict(source, conflicts=["SYNTHETIC"]), chain.L.POLICY)
    package = f["final_prediction_package"]
    package["aki_compiler_receipt"] = result["aki_compiler_receipt"]
    with pytest.raises(ValueError, match="COMPILER_GATE_DIVERGENCE"):
        chain.checked_gate(f)
    package["aki_information_gate"] = result["aki_compiler_receipt"]["information_gate"]
    with pytest.raises(ValueError, match="PAPER_WITH_TICKETS"):
        chain.checked_gate(f)
    f["final_ticket"].update(no_bet=True, tickets=[], total_investment=0)
    gate = chain.checked_gate(f)
    assert (gate["status"], gate["action"], gate["reason"]) == ("KNOWN", "PAPER", "SOURCE_CONFLICT")
    gate["action"] = "ALLOW"
    with pytest.raises(ValueError, match="GATE_ACTION_DIVERGENCE"):
        chain.checked_gate(f)
