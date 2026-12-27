"""Additional synthetic gap-link checks. No archived files, requests or deployment."""

import json

import pytest
from test_jra_drive43_gap_integrity_cp040 import EXEC, ID, failed, numerical, okay, order, stamp


def restamp(d):
    return stamp({key: value for key, value in d.items() if key != "sha256"})


@pytest.mark.parametrize(
    "source",
    [
        "partial_id",
        "rid",
        "bool",
        "stale",
        "final_receipt",
        "no_exec",
        "run_num",
        "claim",
        "inf",
        "stage",
    ],
)
def test_full_marker_is_specific(tmp_path, source):
    p = failed(tmp_path)
    q = json.loads(p.read_bytes())
    r = q["formal_execution_failures"]["9"]
    if source == "partial_id":
        r["execution_id"] = "KM"
    if source == "rid":
        r["execution_id"] = ID
    if source == "bool":
        r["production_prediction_change"] = 0
    if source == "stale":
        r["immutable_final_sha256"] = "1" * 64
    if source == "final_receipt":
        r["final_receipt_sha256"] = "1" * 64
    if source == "no_exec":
        del r["execution_id"]
    if source == "run_num":
        r["run_id"] = 9.0
    if source == "claim":
        q["signed_final"] = True
    if source == "inf":
        q["coverage"] = float("inf")
    if source == "stage":
        q["first_blocked_stage"] = " "
    q["formal_execution_failure"] = r
    p.write_text(order(q))
    assert not okay(tmp_path)


@pytest.mark.parametrize(
    "name",
    [
        "wrong",
        "ambiguous",
        "absent",
        "near",
        "same",
        "after",
        "late_day",
        "stale",
        "removed",
        "boolean",
        "inner_family",
        "scope",
        "links",
    ],
)
def test_full_preparation_clocks_and_scope(tmp_path, name):
    p = numerical(tmp_path)
    d = json.loads(p.read_bytes())
    m = d["source_checkpoint_manifest"]
    if name == "wrong":
        d["independent_blockers"][0]["stage"] = "unrelated"
    if name == "ambiguous":
        m["source_freeze_at"] = "2026-12-27T09:01:00"
    if name == "absent":
        del m["prediction_cutoff"]
    if name == "near":
        m["source_freeze_at"] = "2026-12-27T00:05Z"
    if name == "same":
        m["source_freeze_at"] = m["prediction_cutoff"]
    if name == "after":
        m["source_freeze_at"] = "2026-12-27T09:06+09:00"
    if name == "late_day":
        m["prediction_cutoff"] = "2026-12-28T10:30+09:00"
    if name == "stale":
        d["status"] = "SIGNED_FINAL"
    if name == "boolean":
        d["production_prediction_change"] = 0
    if name == "inner_family":
        m["family_id"] = "LOCAL"
    if name == "scope":
        m["acceptance_only"] = True
    if name == "links":
        m["source_execution_id"] = ID
    d["source_checkpoint_manifest"] = restamp(m)
    if name == "removed":
        del d["source_checkpoint_manifest"]
    p.write_text(order(restamp(d)))
    assert not okay(tmp_path)


def test_previous_day_freeze_allowed_without_timezone_assumption(tmp_path):
    p = numerical(tmp_path)
    d = json.loads(p.read_bytes())
    d["source_checkpoint_manifest"] = restamp(
        dict(
            d["source_checkpoint_manifest"],
            source_freeze_at="2026-12-26T22:05:50+09:00",
        )
    )
    p.write_text(order(restamp(d)))
    assert okay(tmp_path)


def test_valid_derived_annotation_has_same_execution(tmp_path):
    p = numerical(tmp_path)
    p.rename(p.parent / (EXEC + "-TEMPORAL.json"))
    assert okay(tmp_path)


def test_conflicting_sibling_is_not_a_suffix(tmp_path):
    p = numerical(tmp_path)
    p.rename(p.parent / (ID + "-LIVE-R10-TEMPORAL.json"))
    assert not okay(tmp_path)


def test_non_live_single_writer_suffix_is_retained(tmp_path):
    p = numerical(tmp_path)
    d = json.loads(p.read_bytes())
    d["source_checkpoint_manifest"] = restamp(
        dict(d["source_checkpoint_manifest"], source_execution_id=ID + "-SINGLE-R1")
    )
    p.write_text(order(restamp(d)))
    p.rename(p.parent / (ID + "-SINGLE-R1.json"))
    assert okay(tmp_path)
