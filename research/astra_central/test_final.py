"""Pure local test, zero live delivery, no service credentials."""

from copy import deepcopy
import pytest
import flow
from test_boundary import synthetic_final
from jra_delivery import verify_signed_final, build_publication
from formal_temporal_audit import build_temporal_audit
from final_audit import flags, sha


def example(*, late=False):
    src = flow.t.baseline(flow.sample())

    def prepare(final):
        if not late:
            final["prediction_cutoff"] = "2099-01-01T15:05:00+09:00"
            # Build a fresh synthetic SOURCE with the corresponding boundary.
            src.update(flow.t.J.build_artifact(flow.sample(), final["prediction_cutoff"]))
        final["static_computed_at"] = "2099-01-01T14:58:00+09:00"
        final["temporal_audit"] = build_temporal_audit(final, src, final["final_freeze_timestamp"])
        final["source_snapshot_sha256"] = src["source_snapshot_sha256"]
        final["index_provenance_hash"] = "1" * 64
        final["minimum_efficient_coverage"] = {"synthetic": True}
        final["capital_policy_decision"] = {"decision": "NO_BET"}
        stages = {
            "PRE_FINAL_TEMPORAL_VERIFIED": {
                "status": "PASS",
                "scheduled_post_at": final["scheduled_post_at"],
            }
        }
        pkg = final["final_prediction_package"]
        for name in (
            "minimum_efficient_coverage",
            "temporal_audit",
            "capital_policy_decision",
            "index_provenance_hash",
            "source_snapshot_sha256",
        ):
            pkg[name] = deepcopy(final[name])
        pkg["execution_stage_manifest"] = stages
        pkg["execution_stage_manifest_sha256"] = sha(stages)
        u = {"summary": []}
        u["sha256"] = sha(u)
        final["krs_prediction_utility"] = u
        pkg["krs_prediction_utility_shadow"] = dict(utility_sha256=u["sha256"])
        ledger = dict(
            final_downstream_hashes=dict(
                krs_run_receipt=sha(final["krs_run_receipt"]),
                mec=sha(pkg["minimum_efficient_coverage"]),
                capital=sha(pkg["capital_policy_decision"]),
                ticket_transport=sha(final["final_ticket"]["tickets"]),
            )
        )
        ledger["sha256"] = sha(ledger)
        pkg["bvi_consumption_ledger"] = ledger

    final, h, c = synthetic_final(prepare)
    final["final_prediction_package"]["execution_stage_manifest"]["FINAL_VERIFIED"] = {"status": "PASS"}
    return final, h, c, src


def test_pre_post_and_c2_separate():
    f, h, c, src = example(late=True)
    assert verify_signed_final(dict(f, sha256=sha(f)), h, c)
    assert flags(f, src) == ["C2_SIGNED_AFTER_CUTOFF", "TEMPORAL_AUDIT_NOT_PASS"]


def test_same_signed_clocks_different_render_flag():
    f, h, c, src = example()

    def render(x):
        # Local render only. Nothing is sent to a transport.
        record, _ = build_publication(
            dict(x, sha256=sha(x)),
            health=h,
            contract=c,
            published_at="2099-01-01T15:35:00+09:00",
            run_url="synthetic",
        )
        assert not record["user_delivery_verified"] and record["published_at"] is None
        return record["rendered_before_post"]

    assert flags(f, src) == [] and not render(f)
    f["scheduled_post_at"] = "2099-01-01T15:45:00+09:00"
    assert render(f)
    assert "CLOCK:scheduled_post_at" in flags(f, src)


@pytest.mark.parametrize(
    "field",
    [
        "source_snapshot_sha256",
        "minimum_efficient_coverage",
        "capital_policy_decision",
        "temporal_audit",
        "index_provenance_hash",
        "krs_prediction_utility",
    ],
)
def test_mirrors_need_their_own_consistency_check(field):
    f, h, c, src = example()
    f[field] = dict(synthetic="changed") if isinstance(f[field], dict) else "9" * 64
    assert verify_signed_final(dict(f, sha256=sha(f)), h, c)
    reason = "UTILITY_LINK" if field == "krs_prediction_utility" else "MIRROR:" + field
    assert reason in flags(f, src)
