"""No stored cards. Counterexamples contrast acceptance, counts and consumption."""

from copy import deepcopy
import pytest
import quality_audit as Q


@pytest.fixture(scope="module")
def cases():
    return Q.run()


def test_history_loss_changes_role_and_rank_even_when_allowed(cases):
    a, b = cases["reference"], cases["history_one_missing"]
    assert a["first_profile"] == "ESTABLISHED" and b["first_profile"] == "NEWCOMER"
    assert a["career_starts"] == [5, 5, 5] and b["career_starts"] == [0, 5, 5]
    assert all(c["source_accepted"] and c["gate"] == "ALLOW" for c in (a, b))
    assert a["rank"] == ["1", "2", "3"] and b["rank"] == ["2", "3", "1"]
    assert a["columns"]["W"] == ["1"] and b["columns"]["W"] == ["2"]
    assert [v["first_indices"]["ZAI_WIN"] for v in (a, b)] == [79.670296, 59.080068]
    assert b["count_check"]["issues"] == ["HISTORY_COUNT:1"]
    assert cases["history_all_missing"]["stop"] == "AKI_EVIDENCE_SELECTED_COLUMN_EMPTY"


def test_reference_absent_never_certifies_newcomer_or_full_field():
    b = Q.fixture("history_one_missing")
    a = Q.flow.t.baseline(b)
    observed = Q.coverage(b, a)
    assert observed["unknown"] == [
        "DECLARED_REFERENCE",
        "HISTORY_COUNT:1",
        "HISTORY_COUNT:2",
        "HISTORY_COUNT:3",
    ]
    assert observed["approval"] is False
    ids = {
        row["horse_id"]: (0 if row["horse_no"] == 1 else 5)
        for row in a["jra_official_race_card_detail"]["runners"]
    }
    same = Q.coverage(b, a, history_counts=ids, declared=set(ids))
    assert same["issues"] == same["unknown"] == []
    assert same["approval"] is False
    # A missing reference or a Boolean is never interpreted as zero starts.
    ids["2095100001"] = False
    other = Q.coverage(b, a, history_counts=ids, declared={"2095100002", "2095100003"})
    assert "HISTORY_COUNT:1" in other["unknown"] and "DECLARED_REFERENCE" in other["issues"]


@pytest.mark.parametrize("key", ["same_day_top3_only", "same_day_winners_only"])
def test_fewer_rows_than_ra_starters_alters_going_features(cases, key):
    v = cases[key]
    assert cases["reference"]["first_indices"]["GCI"] == 85.365854
    assert v["first_indices"]["GCI"] == 88 and v["gate"] == "ALLOW"
    assert v["count_check"]["issues"] == ["SD_FEWER_ROWS_THAN_STARTERS"]


def test_non_finishers_and_duplicate_winners_are_not_automatically_missing():
    b = Q.fixture("reference")
    records = Q.J.decode_records(b["records"]["SD_SE"], "SD_SE")
    records[1] = Q.flow.edit(records[1], {335: "01"})
    records[5] = Q.flow.edit(records[5], {335: "00"})
    b["records"]["SD_SE"] = Q.f.ent(records)
    a = Q.flow.t.baseline(b)
    assert not Q.coverage(b, a)["issues"]
    del b["records"]["PAST_RA"]
    assert "PAST_CONTEXT_MISSING" in Q.coverage(b, Q.flow.t.baseline(b))["issues"]


@pytest.mark.parametrize("key,n", [("market_absent", 0), ("market_two", 2)])
def test_field_size_is_not_market_observation_count(cases, key, n):
    v = cases[key]
    assert v["gate"] == "PAPER" and v["source_accepted"]
    check = v["count_check"]
    assert check["market_reported_observed"] == 3 and check["market_usable_odds"] == n
    assert "O1_DECLARED_AS_OBSERVED" in check["issues"] and "ACTIVE_ODDS_MISSING" in check["unknown"]


def test_duplicate_market_rank_propagates_to_vmi(cases):
    a, b = cases["reference"], cases["market_rank_duplicate"]
    assert a["gate"] == b["gate"] == "ALLOW"
    assert a["second_vmi"] == 60.470588 and b["second_vmi"] == 76.588235
    assert b["count_check"]["issues"] == ["ACTIVE_RANK_INCOMPLETE_OR_AMBIGUOUS"]
    assert cases["declared_short"]["count_check"]["issues"] == ["RA_STARTERS_EXCEED_CARD"]


@pytest.mark.parametrize(
    "key,flag",
    [
        ("weight_absent_with_delta", "WH_WEIGHT_UNRESOLVED"),
        ("weight_zero", "WH_WEIGHT_UNRESOLVED"),
        ("weight_sign_unknown", "WH_DELTA_SIGN_UNKNOWN"),
    ],
)
def test_bodyweight_status(cases, key, flag):
    assert cases[key]["count_check"]["issues"] == [flag]


@pytest.mark.parametrize(
    "label,reason",
    [
        ("hc_unknown", "CENTRE_UNKNOWN"),
        ("hc_no_lap", "MEASUREMENT"),
        ("hc_sentinel", "MEASUREMENT"),
        ("hc_before_training_day", "IDENTIFIED_BEFORE_TRAINING_DAY"),
        ("hc_missing_id", "SOURCE_ID"),
        ("hc_missing_hash", "SOURCE_DIGEST"),
    ],
)
def test_false_workout_equivalence_or_incomplete_provenance(cases, label, reason):
    v = cases[label]
    assert v["source_accepted"] and v["first_match"] == "MATCHED_FINAL1F_ONLY"
    assert v["preflight_flag"] == "ASTRA_WORKOUT_" + reason
    assert v["first_speed"] == (None if reason == "MEASUREMENT" else "STRONG")


@pytest.mark.parametrize("label", ["hc_miho", "reference"])
def test_two_legitimate_centres_unchanged(cases, label):
    v = cases[label]
    assert v["first_speed"] == "STRONG" and v["preflight_flag"] is None
    assert v["provider"] == "JRAVAN-DATALAB"
    assert v["first_feature_authorities"] == {"JRA_OFFICIAL": 43, "REGISTERED_JRA_COMMON": 1}


def test_wood_and_unregistered_use_separate_controls():
    b = Q.fixture("reference")
    x = b["keibabook_final_workouts"][1]
    x.update(tresen="?", course="Ｗ")
    row = Q.J.decode_records(b["records"]["WC"], "WC")[0]
    b["records"]["WC"] = Q.f.ent([Q.flow.edit(row, {12: "0"})])
    assert Q.flow.t.baseline(b)["jra_registered_common"]["workout"]["runners"][1][
        "match_status"
    ].startswith("MATCHED")
    with pytest.raises(ValueError, match="CENTRE_UNKNOWN"):
        Q.preflight(b, Q.L.CUTOFF)
    x["course"] = "架空の対象外コース"
    before = deepcopy(b)
    Q.preflight(b, Q.L.CUTOFF)
    assert b == before
