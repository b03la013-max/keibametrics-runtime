"""Regression controls on a local projection. No inference about external archives."""

from copy import deepcopy
import pytest
import manifest_audit as audit
from jra_aki_capital_preflight import sha
from jra_delivery import signed_payload
from final_audit import digest


def test_one_contract_is_not_one_call_site():
    sites = audit.inventory()
    assert len(sites) == 39 and sum(map(len, sites.values())) == 41
    assert {k for k, v in sites.items() if len(v) > 1} == {
        "TICKET_CANONICAL_VERIFIED",
        "BET_TYPE_DISPOSITIONS_VERIFIED",
    }
    assert sites["FINAL_VERIFIED"][0][0] > sites["PRE_FINAL_TEMPORAL_VERIFIED"][0][0]


@pytest.mark.parametrize("market,tickets", [(True, 2), (False, 0)])
def test_evidence_subset_and_no_certification(market, tickets):
    r = audit.exercise(market)
    assert r["diagnostic"]["measured_pre_sign"] == 23 == r["removed_stages_identified"]
    assert len(r["diagnostic"]["unassessed_pre_sign"]) == 15
    assert r["width_status"] == "APPLIED" and r["expanded_count"] == 2 and r["actual_tickets"] == tickets
    assert r["computed_at"] == "2099-01-01T14:50:00+09:00"
    assert not r["diagnostic"]["external_verified"] and not r["diagnostic"]["completion_granted"]


def test_finalized_only_after_signing():
    m, f, _, _ = audit.fixture()
    before = signed_payload(f)["final_prediction_package"]
    assert sha(m) == before["execution_stage_manifest_sha256"] == sha(before["execution_stage_manifest"])
    assert sha(f["execution_stage_manifest"]) != sha(m)
    assert "FINAL_VERIFIED" not in before["execution_stage_manifest"]
    assert sha(signed_payload(f)) == f["final_receipt"]["receipt"]["artifact_sha256"]
    assert digest(f) == f["sha256"]


def test_strict_metrics_even_when_digest_matches_rows():
    m, f, _, _ = audit.fixture()
    for label, field, value in [
        ("FULL_NUMERICAL_CALCULATION_VERIFIED", "calculated_count", 59),
        ("FULL_NUMERICAL_CALCULATION_VERIFIED", "calculated_count", 60.0),
        ("FULL_NUMERICAL_CALCULATION_VERIFIED", "unresolved_count", False),
        ("W_WIDTH_SAME_BUDGET_VERIFIED", "status", "PASS"),
        ("KRS_EXECUTION_VERIFIED", "actual_run_count", 5000),
        ("TICKET_CANONICAL_VERIFIED", "ticket_count", 0),
        ("CAPITAL_COMPATIBILITY_VERIFIED", "executable_investment", 0),
    ]:
        other = deepcopy(f)
        pkg = other["final_prediction_package"]
        rows = pkg["execution_stage_manifest"]
        rows[label][field] = value
        pkg["execution_stage_manifest_sha256"] = sha(
            {k: v for k, v in rows.items() if k != "FINAL_VERIFIED"}
        )
        assert audit.inspect(m, other)["flags"] == ["MISMATCH:" + label]


def test_check_clock_is_between_freeze_and_receipt():
    m, f, _, _ = audit.fixture()
    for moment in ("14:55", "14:58"):
        other = deepcopy(f)
        other["execution_stage_manifest"]["PRE_FINAL_TEMPORAL_VERIFIED"]["checked_at"] = (
            audit.chain.DAY + moment + ":00+09:00"
        )
        assert "TIME_ORDER" in audit.inspect(m, other)["flags"]
