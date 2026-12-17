"""Acceptance guardrails for the #756 generation-side candidate."""

from copy import deepcopy
import pytest
import readback_audit as a


@pytest.fixture(scope="module")
def observed():
    return a.origin(True)


@pytest.mark.parametrize("market", [True, False])
def test_serialized_round_trip_without_external_io(market, observed):
    inputs = observed if market else a.origin(False)
    before = deepcopy(inputs)
    cases = a.experiment(inputs)
    assert cases["current"] == "JRA_SINGLE_ENTRY_COMPLETION_STAGES"
    assert cases["candidate"] == "LOCAL_READBACK_MATCH"
    assert cases["tickets"] == (2 if market else 0) and cases["unchanged_ticket"]
    assert not cases["same_stage_digest"] and not cases["real_eligibility"]
    assert inputs == before


@pytest.mark.parametrize("seed,expected", [(4, "NOT_APPLICABLE_W_NOT_SINGLE_HEAD"), (19, "APPLIED")])
def test_two_recomputed_width_outcomes(seed, expected):
    actual = a.L.trial(seed)[4]
    assert actual["status"] == expected
    row = {"status": actual["status"], "added_head": actual.get("added_head")}
    prior = a.width_row(row, split=False)
    future = a.width_row(row, split=True)
    assert prior["status"] == future["adoption_status"] == expected
    assert "adoption_status" not in row and row == prior
    assert future["status"] == "PASS" and future["added_head"] == prior["added_head"]


@pytest.mark.parametrize("status", sorted(a.OBSERVED_WIDTH_OUTCOMES))
def test_never_override_checks_or_acceptance(status):
    before = a.width_row({"status": status}, split=False)
    after = a.width_row({"status": status}, split=True)
    formal = "FORMAL-PRE-RACE"
    assert not any(a.booleans({a.WIDTH: before}, formal, False).values())
    assert all(a.booleans({a.WIDTH: after}, formal, False).values())
    assert not a.booleans({a.WIDTH: after}, formal, True)["all_mandatory_pre_race_stages_verified"]
    assert not a.booleans({a.WIDTH: after}, "REPLAY", False)["all_mandatory_pre_race_stages_verified"]
    assert not any(a.booleans({a.WIDTH: after, "OTHER": {"status": "HOLD"}}, formal, False).values())


@pytest.mark.parametrize("bad", ["HOLD", "PASS", "FAIL", "NEW_STATE", None, False, {}])
def test_unknown_outcome_cannot_become_pass(bad):
    with pytest.raises(ValueError, match="UNKNOWN_ADOPTION_STATUS"):
        a.width_row({"status": bad}, split=True)
    with pytest.raises(ValueError, match="DUPLICATE_ADOPTION_FIELD"):
        a.width_row({"status": "APPLIED", "adoption_status": "APPLIED"}, split=True)


@pytest.mark.parametrize(
    "bad,err",
    [
        ("count", "JRA_SINGLE_ENTRY_COMPLETION_KRS_COUNT"),
        ("omit", "PRODUCTION_PARTIAL_STAGE_ARCHIVE"),
        ("other_stage", "JRA_SINGLE_ENTRY_COMPLETION_STAGES"),
        ("receipt", "PRODUCTION_STAGE_RECEIPT_BINDING"),
        ("replay", "JRA_SINGLE_ENTRY_COMPLETION_REPLAY_OR_ACCEPTANCE"),
        ("numerical", "JRA_SINGLE_ENTRY_COMPLETION_FULL20"),
        ("post", "JRA_SINGLE_ENTRY_COMPLETION_FINAL_TIME_INVALID"),
    ],
)
def test_negative_controls_still_stop_before_restoration(observed, bad, err):
    files, h, c = a.generate(observed, split=True)
    summary = files[a.SUMMARY]
    if bad == "count":
        summary["krs"]["actual_run_count"] -= 1
    elif bad == "omit":
        files.pop(a.PREFIX + "krs_response.json")
    elif bad == "other_stage":
        summary["execution_stage_manifest"] = deepcopy(summary["execution_stage_manifest"])
        summary["execution_stage_manifest"]["STATIC_PREDICTION_VERIFIED"]["status"] = "HOLD"
    elif bad == "receipt":
        summary["pre_krs"]["receipt_sha256"] = "f" * 64
    elif bad == "replay":
        summary["acceptance_only"] = True
    elif bad == "numerical":
        summary["manifest"]["calculated_count"] -= 1
    elif bad == "post":
        summary["final"]["receipt_timestamp"] = files[a.REQUEST]["scheduled_post_at"]
    assert a.readback(files, h, c) == err


def test_do_not_relabel_old_summary_or_edit_signed_history(observed):
    files, h, c = a.generate(observed, split=False)
    before = deepcopy(files)
    assert a.readback(files, h, c) == "JRA_SINGLE_ENTRY_COMPLETION_STAGES"
    assert before == files
    rec = files[a.SUMMARY]
    assert rec["status"] == "FULL_FORMAL_E2E_PASS"
    assert not rec["all_mandatory_stages_verified"]
    assert not rec["all_mandatory_pre_race_stages_verified"]
