"""Fictional controls for lineage, OOS opt-out and the thirty-row threshold."""

from copy import deepcopy
import pytest
import cohort_audit as c


@pytest.fixture(scope="module")
def handoff():
    req, src, final, *_ = c.rb.origin()
    res, _, _ = c.join(final, [1, 2, 3])
    return req, final, res


@pytest.mark.parametrize("market", [False, True])
def test_explicit_optout_along_both_paths(market):
    run = c.experiment(market)
    assert run["counts"] == dict(
        orders=6,
        unit_eligible=6,
        result_flag_only=6,
        explicit_acceptance_result=0,
        origin_disabled_detected=6,
    )
    assert run["tie_would_skip_current_result_branch"] and run["tie_unit_eligible"]
    assert run["forward_races"] == run["results_submitted"] == 0


def test_exclusion_survives_absent_or_affirmative_result(handoff):
    origin, f, r = handoff
    ref = deepcopy(handoff)
    for res in (r, dict(r, oos_eligible=True), dict(r, oos_eligible=False)):
        assert "ORIGIN_REQUEST_OOS_DISABLED" in c.diagnostic(
            origin, f, res, verified_origin_sha=c.sha(origin)
        )
    assert ref == handoff
    assert c.diagnostic(None, f, r) == ["ORIGIN_UNAVAILABLE"]
    allowed = dict(origin, oos_eligible=True)
    assert c.diagnostic(allowed, f, r, verified_origin_sha=c.sha(origin)) == [
        "ORIGIN_WITNESS_UNCONFIRMED"
    ]
    assert not c.diagnostic(allowed, f, r, verified_origin_sha=c.sha(allowed))


@pytest.mark.parametrize(
    "key", ["race_id", "source_snapshot_sha256", "scheduled_post_at", "family_id", "prediction_cutoff"]
)
def test_unrelated_origin(handoff, key):
    q, f, r = handoff
    q = dict(q, **{key: "DIFFERENT"})
    assert "ORIGIN_MISMATCH:" + key in c.diagnostic(q, f, r, verified_origin_sha=c.sha(q))


@pytest.mark.parametrize("key", ["acceptance_only", "oos_eligible"])
@pytest.mark.parametrize("value", ["false", 0, None])
def test_boolean_fields_do_not_accept_ambiguous_forms(handoff, key, value):
    q, f, r = handoff
    assert "RESULT_UNTYPED:" + key in c.diagnostic(q, f, dict(r, **{key: value}))


@pytest.mark.parametrize("key", ["immutable_final_sha256", "final_receipt_sha256"])
def test_only_bound_result(handoff, key):
    q, f, r = handoff
    r = deepcopy(r)
    r["frozen_prediction_ref"].pop(key)
    assert "UNBOUND:" + key in c.diagnostic(q, f, r)


@pytest.mark.parametrize("order", [[1, 2, 2], [1, 2, False], [1, 2, 99], [1, 2], [1, 2, {}], None])
def test_validated_top_three(handoff, order):
    q, f, r = handoff
    r = deepcopy(r)
    r["official_result"]["top3"] = order
    assert "INVALID_OUTCOME" in c.diagnostic(q, f, r)


def test_static_evidence_and_threshold_composition():
    assert c.trace() == [234, 237, 383, 387, 391, 395, 396]
    z = c.threshold_controls()
    assert z["reference"]["legacy_count"] == 30 and not z["reference"]["problems"]
    assert z["tied"]["legacy_count"] == 29
    for case in ("missing_result", "excluded", "single_flag", "different_id", "copied", "wrong_hash"):
        assert z[case]["legacy_count"] == 30 and z[case]["problems"]
    assert z["copied"]["distinct"] == 29
    assert not any(v["eligibility_granted"] for v in z.values())
