from copy import deepcopy
from unittest.mock import patch
import pytest
import lab as L
import flow
import bridge
from jra_external_pack_builder import build_packs
from jra_zero_touch_source_index_orchestrator import build_source_runner_stubs
from workout_candidate import seed_matched_workout


def pack(band):
    # Artificial categories and an artificial race ID, no subscription material.
    bands = dict(
        date="20990101", captured_at=L.FREEZE, res={"05": [["209901050111", "1P" + band + "N,3-P-"]]}
    )
    return build_packs(None, None, ingested_at=L.FREEZE, keibabook=bands)[L.RACE]


def prepare_candidate(b, p):
    def stubs(src):
        return seed_matched_workout(build_source_runner_stubs(src), src)

    with patch("jra_zero_touch_source_index_orchestrator.build_source_runner_stubs", side_effect=stubs):
        _, _, r = bridge.prepare(b, p)
    return r["prepared_numerical_request"]


@pytest.mark.parametrize("band,category", [("C", "CAUTION"), ("X", "EXCEPTIONAL"), ("S", "STRONG")])
def test_preserve_source_speed_and_supplement_gaps(band, category):
    b, p = flow.sample(), pack(band)
    before = deepcopy((b, p))
    _, _, r = bridge.prepare(b, p)
    src = r["source_feature_report"]["runners"]["1"]["generated_production_features"]["workout_speed"]
    assert src["category"] == "STRONG"
    row = r["prepared_numerical_request"]["runners"][0]
    assert row["evidence_features"]["workout_speed"]["category"] == category
    candidate = prepare_candidate(b, p)
    row = candidate["runners"][0]
    assert row["evidence_features"]["workout_speed"] == src
    assert row["evidence_features"]["workout_capability"]["category"] == "POSITIVE"
    assert row["evidence_features"]["stable_comment_state"]["category"] == "NEUTRAL"
    assert candidate["runners"][2]["evidence_features"]["workout_speed"]["category"] == "POSITIVE"
    assert candidate["supplemental_evidence_pack_attestation"]["official_precedence_skipped"] == [
        "1:workout_speed"
    ]
    for k in ("TRI", "SSI"):
        components = row["canonical_components"][k]["components"]
        speed = [x for x in components if x["feature"] == "workout_speed"]
        assert len(speed) == 1 and speed[0]["category"] == "STRONG"
    assert (b, p) == before


def test_precedence_invariance_and_bad_pack():
    b = flow.sample()
    left = prepare_candidate(b, pack("X"))
    right = prepare_candidate(b, pack("C"))
    assert L.values(left["runners"][0]) == L.values(right["runners"][0])
    p = pack("C")
    p["pack_sha256"] = "0" * 64
    rejected = prepare_candidate(b, p)
    assert "SUPPLEMENTAL_PACK_SHA_MISMATCH" in rejected["supplemental_evidence_pack_failure"]["reason"]
    assert "workout_speed" not in rejected["runners"][2]["evidence_features"]


def test_without_identification_preserve_supplement():
    b = flow.sample()
    b.pop("keibabook_final_workouts")
    x = prepare_candidate(b, pack("C"))
    assert x["runners"][0]["evidence_features"]["workout_speed"]["category"] == "CAUTION"


def test_isolated_speed_numeric_impact():
    base = flow.sample()
    expected = {"C": (48.68, 78.779786), "X": (59.68, 79.951509)}
    plain = L.values(bridge.prepare(base)[2]["prepared_numerical_request"]["runners"][0])
    assert (plain["TRI"], plain["ZAI_WIN"]) == (57.04, 79.670296)
    for band, scores in expected.items():
        synthetic = dict(
            date="20990101", captured_at=L.FREEZE, res={"05": [["209901050111", "1-" + band + "-"]]}
        )
        p = build_packs(None, None, ingested_at=L.FREEZE, keibabook=synthetic)[L.RACE]
        row = bridge.prepare(base, p)[2]["prepared_numerical_request"]["runners"][0]
        val = L.values(row)
        assert (val["TRI"], val["ZAI_WIN"]) == scores
        assert L.values(prepare_candidate(base, p)["runners"][0]) == plain
