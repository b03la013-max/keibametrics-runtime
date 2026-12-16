"""Synthetic acceptance boundary only. Does not dispatch or create live attestations."""

import base64
from contextlib import chdir, redirect_stderr, redirect_stdout
from io import StringIO
from tempfile import TemporaryDirectory
from unittest.mock import patch
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding, PrivateFormat, NoEncryption
import flow
import lab as L
from jra_execution_maturity_bridge import prepare_production_numerical
from jra_production_auto_handoff import compile_production_auto_handoff
from jra_production_krs_contract import production_krs_payload
from jra_aki_capital_preflight import verify_aki_ticket_binding
import app
from verify_source_envelope import verify_payload
from formal_oos_policy import request_oos_policy


def synthetic_intent():
    return dict(
        family_id="JRA",
        race_id=L.RACE,
        venue_id="NKY",
        race_date="2099-01-01",
        race_no=11,
        race=dict(venue="中山", surface="芝", distance=1200, course="右", **{"class": "オープン"}),
        prediction_cutoff=L.CUTOFF,
        scheduled_post_at="2099-01-01T15:30:00+09:00",
        external_dispatch_deadline_at="2099-01-01T15:10:00+09:00",
        run_count=20000,
        seed=63,
        acceptance_only=True,
        oos_eligible=False,
        orchestration_ref=dict(
            authority="BASE44",
            execution_session_id="SYNTHETIC-TEST-ONLY",
            session_nonce="SYNTHETIC-TEST",
            created_at=L.FREEZE,
        ),
    )


def prepare(b, pack=None):
    intent = synthetic_intent()
    if pack is not None:
        intent["supplemental_evidence_pack"] = pack
    assert not request_oos_policy(intent)["oos_allowed"]
    raw = Ed25519PrivateKey.generate().private_bytes(Encoding.Raw, PrivateFormat.Raw, NoEncryption())
    with patch.object(app, "PRIVATE_B64", base64.b64encode(raw).decode()):
        env = app.source_acquire_jravan(dict(intent, jravan_bundle=b))
        assert app.verify_envelope(env)
        env["receipt_public_key_b64"] = app._public_b64()
    env["signer_trust_class"] = "PRIVATE_GHA_EPHEMERAL_ED25519_PLUS_GITHUB_OIDC_WITNESS_JRAVAN"
    verify_payload(env)  # local signature only; no witness claim
    if env["receipt"]["status"] != "PASS":
        raise ValueError("SOURCE_NOT_PASS")
    with (
        chdir(L.ROOT),
        TemporaryDirectory() as directory,
        patch(
            "jra_pedigree_corpus.build_corpus",
            side_effect=lambda root, **kw: flow.build_corpus(directory, **kw),
        ),
        redirect_stderr(StringIO()),
        redirect_stdout(StringIO()),
    ):
        report = prepare_production_numerical(intent, env, current_authority=L.AUTH)
    return intent, env, report


def handoff(intent, env, report):
    with chdir(L.ROOT):
        return compile_production_auto_handoff(
            intent, env, report, current_authority=L.AUTH, frozen_at=L.FREEZE, root=L.ROOT
        )


def run(b):
    intent, env, report = prepare(b)
    out = {
        k: report.get(k)
        for k in (
            "verified_full_index_count",
            "production_full_numerical_ready",
            "source_only_full_numerical_ready",
            "static_owner_executable_error",
            "production_numerical_error",
            "first_blocked_stage",
            "static_owner_activation_error",
        )
    }
    out["errors"] = env["artifact"]["errors"]
    try:
        q = handoff(intent, env, report)
    except ValueError as exc:
        return dict(out, stop=str(exc))
    if "krs_input_data" not in q:
        return dict(out, stop="NO_KRS_INPUT", terminal=q.get("status"))
    payload = production_krs_payload(q)
    m = L.mec.build_mec_plan(q)
    v = verify_aki_ticket_binding(q, m, source=env["artifact"], current_authority=L.AUTH, root=L.ROOT)
    plan, rec = L.width.same_budget_plan(q, m)
    return dict(
        out,
        mode=payload["mode"],
        gate=q.get("aki_information_gate"),
        binding=v["status"],
        columns=q["aki_column_selection"]["columns"],
        tickets=plan["ticket_count"],
        capital=L.resolve_capital_policy(q, plan)["decision"],
    )


if __name__ == "__main__":
    import json

    no_um = flow.sample()
    no_um["records"].pop("UM")
    for label, b in (("rich", flow.sample()), ("sparse", flow.t.race()), ("missing_um", no_um)):
        result = run(b)
        if result.get("gate"):
            result["gate"].pop("source_snapshot_sha256", None)
        print(json.dumps({label: result}, sort_keys=True))
