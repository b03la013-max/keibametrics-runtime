"""Candidate B precedence at the empty-stub boundary, not a live adapter."""

from copy import deepcopy
from jra_source_to_evidence_features import _registered_common_workout_features


def seed_matched_workout(stubs, source):
    out = deepcopy(stubs)
    rc = source.get("jra_registered_common") or {}
    if (
        source.get("provider") != "JRAVAN-DATALAB"
        or rc.get("profile") != "KM-JRA-WORKOUT-JRAVAN-MATCHED-FINAL-v1"
        or rc.get("status") != "PASS"
    ):
        return out
    for row in out:
        rid = str(row["runner_id"])
        speed = _registered_common_workout_features(rid, source).get("workout_speed")
        if speed is not None:
            dst = row.setdefault("evidence_features", {})
            if "workout_speed" in dst and dst["workout_speed"] != speed:
                raise ValueError("WORKOUT_EXPECT_EMPTY_STUB")
            dst["workout_speed"] = speed
    return out
