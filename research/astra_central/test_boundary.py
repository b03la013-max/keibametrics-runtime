"""Fabricated inputs. The ephemeral in-process fixture cannot prove production trust."""

from copy import deepcopy
import base64
import sys
import pytest
import lab as L
import flow
import bridge
import checks
from ticket_audit import after_cap, virtual, sha
from jra_aki_capital_preflight import AKICapitalError, verify_aki_ticket_binding
from jra_delivery import canonical_bytes, signed_payload, verify_signed_final
from jra_production_krs_contract import production_krs_payload, assert_production_krs_receipt
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.exceptions import InvalidSignature

sys.path.insert(0, str(L.ROOT / "tests"))
import test_jra_production_krs_contract as krs


def test_real_functions_through_payload():
    out = bridge.run(flow.sample())
    assert out["verified_full_index_count"] == 60 and out["source_only_full_numerical_ready"]
    assert out["binding"] == "PASS" and out["mode"] == "SIM-HIGH"
    assert out["tickets"] == 2
    assert out["gate"]["action"] == "ALLOW"


def test_sparse_numerical_completion_is_not_observation_coverage():
    b = flow.t.race()
    i, e, r = bridge.prepare(b)
    assert r["verified_full_index_count"] == 60
    assert r["prepared_numerical_request"]["index_provenance_replay"]["trace_complete_runner_count"] == 0
    with pytest.raises(ValueError, match="AKI_EVIDENCE_SELECTED_COLUMN_EMPTY"):
        bridge.handoff(i, e, r)


def test_missing_um_reaches_aki_and_is_visible_in_sidecar():
    b = flow.sample()
    b["records"].pop("UM")
    i, e, r = bridge.prepare(b)
    assert e["receipt"]["status"] == "PASS"
    assert bridge.handoff(i, e, r)["aki_information_gate"]["action"] == "ALLOW"
    assert "PEDIGREE_UNRESOLVED:2" in checks.source_findings(e["artifact"], r)
    assert all(
        x["canonical_components"]["BVI"]["value"] == 50
        for x in r["prepared_numerical_request"]["runners"]
    )


def test_full_intervention():
    report = flow.run()
    assert report["base"]["trace_complete"] == 0
    d = report["interventions"]
    assert d["WE"]["external"] == "LOW" and d["O1"]["external"] == "UNOBSERVABLE"
    assert d["AV"]["rank"] == ["1", "2"]
    for k, idx in (
        ("CH", "CSI"),
        ("KS", "JTI"),
        ("WH", "BWI"),
        ("SD_SE", "GCI"),
        ("HC", "TRI"),
        ("WC", "TRI"),
    ):
        assert idx in d[k]["changed_indices"]
    assert not d["JC"]["changed_indices"] and not d["TC"]["changed_indices"]


def test_source_mutations_and_provider_mismatch():
    i, e, r = bridge.prepare(flow.sample())
    assert checks.source_findings(e["artifact"], r) == []
    a = deepcopy(e)
    a["artifact"]["source_freeze_at"] = L.CUTOFF
    with pytest.raises(ValueError, match="ARTIFACT_SHA_MISMATCH"):
        bridge.verify_payload(a)
    a = deepcopy(e["artifact"])
    a["aki_external_observations"][0]["source_authority"] = "JRA_OFFICIAL"
    q = bridge.handoff(i, e, r)
    with pytest.raises(AKICapitalError, match="EXTERNAL_OBSERVATION_INVALID"):
        L.compile_features(q, a, L.POLICY)
    r["static_owner_executable_diagnostic"]["static_prediction"]["ranking"].reverse()
    with pytest.raises(ValueError, match="OWNER_CONTENT_HASH_MISMATCH"):
        bridge.handoff(i, e, r)


def test_two_point_observation_gate():
    i, e, r = bridge.prepare(flow.sample())
    q = bridge.handoff(i, e, r)
    a = deepcopy(e["artifact"])
    a.pop("aki_external_observations")
    result = L.compile_features(q, a, L.POLICY)
    assert result["aki_compiler_receipt"]["information_gate"]["action"] == "PAPER"


def test_cap_loss_not_paid():
    a, w, m, p, r, c = L.trial(19)
    source = L.synthetic_source([str(i + 1) for i in range(10)])
    assert (
        verify_aki_ticket_binding(w, m, source=source, current_authority=L.AUTH, root=L.ROOT)[
            "ticket_count"
        ]
        == 4
    )
    assert L.mec.validate_mec_plan(p)["material_coverage_ratio"] == 1
    d = after_cap(m, p, r)
    assert d["retained_ratio"] == 0.25 and d["ordered_heads"] == [5]
    s, v, l = virtual(w, m, p["tickets"], [1, 5, 9])
    assert v["mec"]["ordered_pair_unit_present"] and not v["capital"]["hit"]
    assert s["total_payout"] == 0 and not l["production_change_authorized"]
    replaced = deepcopy(p)
    replaced["tickets"] = [m["tickets"][1]]
    with pytest.raises(ValueError, match="CAP_RECORD"):
        after_cap(m, replaced, r)


def test_hit_but_loss_and_refund():
    _, w, m, p, _, _ = L.trial(9)
    s, v, l = virtual(w, m, p["tickets"], [7, 6, 3])
    assert v["capital"]["hit_but_loss"] and s["profit_loss"] == -500
    assert s["actual_purchase_pfs"] is None
    s, v, _ = virtual(w, m, p["tickets"], [7, 6, 3], refunds=[1])
    assert s["refund"] > 0
    assert s["pfs"] == pytest.approx(100 * s["total_payout"] / (600 - s["refund"]))


def test_capital_boundary_does_not_expand_or_spend_to_cap():
    for n in (9900, 10000, 10100):
        d = L.resolve_capital_policy({}, {"minimum_required_capital": n})
        assert d["decision"] == ("PAPER" if n > 10000 else "EXECUTE_FULL_MEC")
        assert d["required_capital"] == n


def test_receipt_contract_is_not_signature_verification():
    p = production_krs_payload(krs.request())
    resp = krs.executed(p)
    run = resp["run_receipt"]
    assert_production_krs_receipt(p, resp, expected_engine_sha256=krs.ENGINE)
    with pytest.raises(ValueError, match="RECEIPT_HASH"):
        checks.receipt_consistency(p, run)
    run["receipt_sha256"] = sha(run["receipt"])
    checks.receipt_consistency(p, run)
    p["input_data"]["race"]["prediction_id"] = "SYNTHETIC-OTHER"
    with pytest.raises(ValueError, match="RACE_ID"):
        checks.receipt_consistency(p, run)


def synthetic_final(prepare=None, *, signed_at="2099-01-01T15:02:00+09:00"):
    b64 = lambda b: base64.b64encode(b).decode()
    key = Ed25519PrivateKey.generate()
    signer = dict(
        ready=True, key_id="SYNTHETIC", public_key_b64=b64(key.public_key().public_bytes_raw())
    )
    health = dict(
        status="READY",
        receipt_signer=signer,
        engine=dict(sha256="a" * 64),
        parameter_map=dict(sha256="b" * 64),
    )
    contract = dict(engine_sha256="a" * 64, parameter_map_sha256="b" * 64)
    final = dict(
        family_id="JRA",
        race_id=L.RACE,
        temporal_mode="FORMAL-PRE-RACE",
        prediction_cutoff=L.CUTOFF,
        scheduled_post_at="2099-01-01T15:30:00+09:00",
        final_freeze_timestamp="2099-01-01T15:01:00+09:00",
        krs_run_receipt={"synthetic": True},
        final_prediction_package={"synthetic": True},
        final_ticket=dict(no_bet=True, tickets=[], total_investment=0),
    )
    if prepare is not None:
        prepare(final)
    receipt = dict(
        phase="FINAL",
        status="PASS",
        race_id=L.RACE,
        timestamp=signed_at,
        artifact_sha256=sha(signed_payload(final)),
    )
    final["final_receipt"] = dict(
        receipt=receipt,
        signer_key_id="SYNTHETIC",
        signature_alg="Ed25519",
        receipt_sha256=sha(receipt),
        signature=b64(key.sign(canonical_bytes(receipt))),
    )
    final["final_receipt_sha256"] = sha(receipt)
    return final, health, contract


def test_delivery_local_binding():
    final, h, c = synthetic_final()
    source = flow.t.baseline(flow.sample())
    checks.chronology(final, source)
    assert verify_signed_final(dict(final, sha256=sha(final)), h, c)
    change = deepcopy(final)
    change["final_ticket"]["no_bet"] = False
    with pytest.raises(ValueError, match="PAYLOAD_MISMATCH"):
        verify_signed_final(dict(change, sha256=sha(change)), h, c)
    change = deepcopy(final)
    change["final_receipt"]["signature"] = base64.b64encode(bytes(64)).decode()
    with pytest.raises(InvalidSignature):
        verify_signed_final(dict(change, sha256=sha(change)), h, c)
    change = deepcopy(final)
    change["scheduled_post_at"] = "2099-01-01T15:45:00+09:00"
    assert verify_signed_final(dict(change, sha256=sha(change)), h, c)
    with pytest.raises(ValueError, match="CONTEXT_MISMATCH"):
        checks.chronology(change, source)
