"""In-process readback regression for #756. Never looks up a remote run or a saved race.

All transport is synthetic and injected into production_readback through its api argument.
Only explicit in-memory test envelopes and a disposable directory are used. No live
trust, enrollment, real KRS, Windows, or actual workflow is involved.
"""

from contextlib import chdir
from copy import deepcopy
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZipFile
import json

import chain
import lab as L
import manifest_audit as manifest
from jra_bvi_consumption import materialize_frozen_production_evidence
from evidence_feature_compiler import compile_evidence_feature_ledger
from jra_single_entry_outcome import verify_formal_completion_summary
from jra_shadow_checkpoint import production_readback
from jra_role_learning_shadow import WITNESS_REPO
from jra_delivery import verify_signed_final
from jra_aki_capital_preflight import sha
from test_boundary import synthetic_final
from final_audit import digest

WIDTH = "W_WIDTH_SAME_BUDGET_VERIFIED"
MAPPING = "mapping/jra_base_index_evidence_mapping_v1.0_20260921.json"
REQUEST = "runtime/requests/" + L.RACE + ".json"
FINAL = "runtime/final_artifacts/" + L.RACE + ".json"
PREFIX = "krs-artifacts/" + L.RACE + "/"
SUMMARY = PREFIX + "formal_execution_summary.json"


def check_workflow():
    wf = chain.WORKFLOW.read_text()
    assert wf.count('stage_manifest[name]={"status":"PASS", **evidence}') == 1
    assert wf.count('stage("W_WIDTH_SAME_BUDGET_VERIFIED",status=w_width_record.get("status"),') == 1
    assert wf.count('all(x.get("status")=="PASS" for x in stage_manifest.values())') == 2
    assert 'canonical_final_allowed=(temporal_mode=="FORMAL-PRE-RACE" and not acceptance_only)' in wf
    assert {"acceptance_only", "oos_eligible"}.isdisjoint(chain.keys("immutable_final_artifact"))
    return True


OBSERVED_WIDTH_OUTCOMES = frozenset(
    (
        "APPLIED",
        "NOT_APPLICABLE_W_NOT_SINGLE_HEAD",
        "NOT_APPLICABLE_NO_STATIC_NEXT_RUNNER",
        "NOT_APPLICABLE_NO_W_LEDGER_ROW",
        "NOT_APPLIED_BASELINE_MEC_REFUSED",
        "NOT_APPLIED_MEC_REFUSED",
    )
)


def width_row(evidence, *, split):
    # A new-generation field projection only. No normalization of archived evidence.
    value = deepcopy(evidence)
    if split:
        # Only simulate the rename for a freshly recomputed, recognized
        # adoption outcome, never for generic stage errors.
        if not isinstance(value.get("status"), str) or value["status"] not in OBSERVED_WIDTH_OUTCOMES:
            raise ValueError("UNKNOWN_ADOPTION_STATUS")
        if "adoption_status" in value:
            raise ValueError("DUPLICATE_ADOPTION_FIELD")
        value["adoption_status"] = value.pop("status")
    return {"status": "PASS", **value}


def booleans(stages, mode, acceptance):
    passed = all(x.get("status") == "PASS" for x in stages.values())
    return dict(
        all_mandatory_stages_verified=passed,
        all_mandatory_pre_race_stages_verified=mode == "FORMAL-PRE-RACE" and not acceptance and passed,
    )


def encode(value):
    return json.dumps(
        value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False
    ).encode()


def origin(market=True):
    """Synthetic non-acceptance branch for local content tests, with OOS explicitly off."""
    assert check_workflow()
    intent = dict(
        chain.bridge.synthetic_intent(), synthetic_only=True, acceptance_only=False, oos_eligible=False
    )
    with patch.object(chain.bridge, "synthetic_intent", return_value=intent), chdir(L.ROOT):
        q, src, f, _, _ = chain.assemble(market=market)
        assert q["oos_eligible"] is False and not q["acceptance_only"]
        assert q["static_computed_at"] == "2099-01-01T05:51:00+00:00"
        assert not chain.request_oos_policy(q)["oos_allowed"]
        compiled = compile_evidence_feature_ledger(
            q["race_id"], q["source_snapshot_sha256"], q["runners"], L.M
        )
        replay = materialize_frozen_production_evidence(
            deepcopy(q),
            L.M,
            source_snapshot_sha256=src["source_snapshot_sha256"],
            source_freeze_at=src["source_freeze_at"],
        )
    m = manifest.projection(q, src, f)
    krs = chain.response(chain.production_krs_payload(q))
    assert krs["run_receipt"] == f["krs_run_receipt"]
    krs["output_canonical_json"] = encode(krs["output"]).decode()
    assert (
        sha256(krs["output_canonical_json"].encode()).hexdigest()
        == krs["run_receipt"]["receipt"]["output_sha256"]
    )
    return q, src, f, m, compiled, replay["index_provenance_replay"], krs


def generate(inputs, *, split=False):
    """Compare alternatives at generation time. Existing FINALs are never edited."""
    q, src, f, m, compiled, replay, krs = inputs
    stages = deepcopy(m)
    stages[WIDTH] = width_row(m[WIDTH], split=split)
    pre = dict(synthetic_only=True, receipt_sha256=sha({"local_pre_krs_marker": True}))
    stages["PRE_KRS_VERIFIED"] = dict(status="PASS", receipt_sha256=pre["receipt_sha256"])
    stages["EVIDENCE_FEATURE_COMPILER_VERIFIED"] = dict(
        status="PASS",
        profile=compiled["profile"],
        mapping_id=compiled["mapping_id"],
        runner_count=compiled["runner_count"],
        ledger_sha256=compiled["sha256"],
        freehand_numeric_score_allowed=False,
    )

    def before(body):
        body.update(
            deepcopy(
                {
                    k: v
                    for k, v in f.items()
                    if k not in ("sha256", "final_receipt", "final_receipt_sha256")
                }
            )
        )
        body["evidence_feature_compiler_attestation"] = deepcopy(compiled)
        body["pre_krs_receipt"] = pre
        body["execution_stage_manifest"] = stages
        pkg = body["final_prediction_package"]
        pkg.update(
            index_provenance_replay=deepcopy(replay),
            execution_stage_manifest=stages,
            execution_stage_manifest_sha256=sha(stages),
        )

    final, health, contract = synthetic_final(before, signed_at=chain.SIGNED)
    stages["FINAL_VERIFIED"] = manifest.after_sign(final)
    final["sha256"] = digest(final)
    assert verify_signed_final(final, health, contract)
    stage_summary = deepcopy(stages["FULL_NUMERICAL_CALCULATION_VERIFIED"])
    stage_summary.pop("status")
    kr = krs["run_receipt"]
    mode = final["temporal_mode"]
    summary = dict(
        synthetic_only=True,
        race_id=L.RACE,
        family_id="JRA",
        status="FULL_FORMAL_E2E_PASS",
        manifest=stage_summary,
        source_snapshot_sha256=q["source_snapshot_sha256"],
        execution_stage_manifest=stages,
        execution_stage_manifest_sha256=final["final_prediction_package"][
            "execution_stage_manifest_sha256"
        ],
        pre_krs=dict(verified=True, receipt_sha256=pre["receipt_sha256"]),
        krs=dict(
            verified=True,
            receipt_sha256=kr["receipt_sha256"],
            requested_run_count=kr["receipt"]["requested_run_count"],
            actual_run_count=kr["receipt"]["actual_run_count"],
        ),
        final=dict(
            verified=True,
            receipt_sha256=final["final_receipt_sha256"],
            receipt_timestamp=chain.SIGNED,
            immutable_artifact_sha256=final["sha256"],
        ),
        acceptance_only=False,
        temporal_formality=mode,
        **booleans(stages, mode, False),
    )
    files = {
        REQUEST: q,
        FINAL: final,
        SUMMARY: summary,
        PREFIX + "krs_response.json": krs,
        PREFIX + "krs_prediction_utility.json": final["krs_prediction_utility"],
    }
    return files, health, contract


def memory_provider(files):
    buf = BytesIO()
    with ZipFile(buf, "w") as z:
        for key, value in files.items():
            z.writestr(key, encode(value))
    raw = buf.getvalue()
    run = dict(
        id=1,
        repository=dict(full_name=WITNESS_REPO),
        head_repository=dict(full_name=WITNESS_REPO),
        path=".github/workflows/km-formal-request-runner.yml",
        head_branch="main",
        event="workflow_dispatch",
        status="completed",
        head_sha="0" * 40,
    )
    archive = dict(
        name="krs-production-1",
        id=2,
        workflow_run=run,
        expired=False,
        size_in_bytes=len(raw),
        digest="sha256:" + sha256(raw).hexdigest(),
    )
    # Only exact dictionary lookups. No filesystem API, environment or network access.
    replies = {
        "actions/runs/1/artifacts?per_page=100": encode({"artifacts": [archive]}),
        "actions/runs/1": encode(run),
        "actions/artifacts/2/zip": raw,
    }
    return replies.__getitem__


def readback(files, health, contract):
    verified = []

    def check(f):
        assert verify_signed_final(f, health, contract)
        verified.append(f["sha256"])

    with TemporaryDirectory(prefix="astra-archive-") as tmp, chdir(L.ROOT):
        root = Path(tmp)
        for name, b in ((MAPPING, (L.ROOT / MAPPING).read_bytes()), (REQUEST, encode(files[REQUEST]))):
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_bytes(b)
        try:
            result = production_readback(
                root, REQUEST, verify_final=check, origin_run_id="1", api=memory_provider(files)
            )
        except ValueError as exc:
            assert not (root / FINAL).exists()
            return str(exc)
        assert result["reused"] and verified == [files[FINAL]["sha256"]]
        assert all((root / k).read_bytes() == encode(value) for k, value in files.items())
        return "LOCAL_READBACK_MATCH"


def experiment(inputs):
    old = generate(inputs, split=False)
    candidate = generate(inputs, split=True)
    current = old[0][SUMMARY]
    future = candidate[0][SUMMARY]
    bad = [key for key, val in current["execution_stage_manifest"].items() if val["status"] != "PASS"]
    assert bad == [WIDTH]
    assert (
        not current["all_mandatory_stages_verified"]
        and not current["all_mandatory_pre_race_stages_verified"]
    )
    assert future["all_mandatory_stages_verified"] and future["all_mandatory_pre_race_stages_verified"]
    assert old[0][FINAL]["final_ticket"] == candidate[0][FINAL]["final_ticket"]
    assert current["execution_stage_manifest_sha256"] != future["execution_stage_manifest_sha256"]
    assert verify_formal_completion_summary(future, candidate[0][REQUEST])["status"] == "FORMAL_COMPLETE"
    result = readback(*old), readback(*candidate)
    assert result == ("JRA_SINGLE_ENTRY_COMPLETION_STAGES", "LOCAL_READBACK_MATCH"), result
    return dict(
        synthetic_only=True,
        failed_stage=bad[0],
        current=result[0],
        candidate=result[1],
        tickets=len(candidate[0][FINAL]["final_ticket"]["tickets"]),
        unchanged_ticket=True,
        same_stage_digest=False,
        external_verification=False,
        real_eligibility=False,
    )


def run():
    return {name: experiment(origin(b)) for name, b in (("market", True), ("paper", False))}
