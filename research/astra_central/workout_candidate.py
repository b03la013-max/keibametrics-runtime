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
    import jra_source_to_evidence_features as features

    check_identification(source)
    # Counterexample to the original priority-only proposal (#751).
    # A known mismatched rule cannot be allowed even if this one clock happens to agree.
    for value in (rc.get("workout") or {}).get("runners") or []:
        if value.get("course") == "美浦W" and value.get("final1f") is not None:
            band = features.workout_final_1f_band
            if any(band(tick / 10, "美浦W") != band(tick / 10, "栗東CW") for tick in range(80, 201)):
                raise ValueError("WORKOUT_MIHO_PARITY_REQUIRED")
    for row in out:
        rid = str(row["runner_id"])
        speed = _registered_common_workout_features(rid, source).get("workout_speed")
        if speed is not None:
            dst = row.setdefault("evidence_features", {})
            if "workout_speed" in dst and dst["workout_speed"] != speed:
                raise ValueError("WORKOUT_EXPECT_EMPTY_STUB")
            dst["workout_speed"] = speed
    return out


def check_identification(bundle):
    """Extra preflight for the fabricated, registered HC/WC identification path.
    Do not turn a missing value into a match or infer a centre from an unknown label.
    """
    from datetime import datetime
    import math
    import re
    import jravan_source as J

    def require(ok, label):
        if not ok:
            raise J.JravanSourceError("ASTRA_WORKOUT_" + label)

    for x in bundle.get("keibabook_final_workouts") or []:
        if x.get("course") not in J.KB_COURSE:
            continue
        require(x.get("tresen") in ("栗", "美"), "CENTRE_UNKNOWN")
        require(type(x.get("horse_no")) is int and x["horse_no"] > 0, "NUMBER")
        require(isinstance(x.get("source_id"), str) and x["source_id"].strip(), "SOURCE_ID")
        digest = x.get("content_sha256")
        require(isinstance(digest, str) and re.fullmatch(r"[0-9a-fA-F]{64}", digest), "SOURCE_DIGEST")
        for k in ("final1f", "total"):
            value = x.get(k)
            if k == "total" and value is None:
                continue
            require(type(value) in (float, int) and math.isfinite(value) and value > 0, "MEASUREMENT")
        try:
            captured = J._ts(x["captured_at"])
            require(captured.utcoffset() is not None, "TIMEZONE")
            stamp = x["date"]
            require(isinstance(stamp, str) and re.fullmatch("[0-9]{8}", stamp), "DAY")
            day = datetime.strptime(stamp, "%Y%m%d").date()
        except (KeyError, ValueError, TypeError) as exc:
            raise J.JravanSourceError("ASTRA_WORKOUT_TIME") from exc
        require(day <= captured.astimezone(J.JST).date(), "IDENTIFIED_BEFORE_TRAINING_DAY")
