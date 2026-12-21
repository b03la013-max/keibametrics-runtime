"""Independent counterexample to preferring SOURCE before course-rule parity.

Only use fabricated measurements. Production functions remain unchanged on disk.
"""

from unittest.mock import patch
from copy import deepcopy
import json

import lab as L
import flow
import bridge
import workout_candidate
from jra_external_pack_builder import build_packs
from jra_evidence_feature_normalizer_production import workout_final_1f_band
from jra_zero_touch_source_index_orchestrator import build_source_runner_stubs
from jra_source_to_evidence_features import _registered_common_workout_features

ALIAS = {
    "栗ＣＷ": "栗東CW",
    "美Ｗ": "美浦W",
    "栗坂": "栗東坂路",
    "美坂": "美浦坂路",
    "美Ｐ": "美Ｐ",
    "栗Ｐ": "栗Ｐ",
}


def candidate(seconds, course):
    """Offline intervention limited to a WC alias. Use existing thresholds."""
    return workout_final_1f_band(seconds, "CW" if course == "美浦W" else course)


def compare(grid):
    """Compare the independently executed public JS grid with baseline and matched-HC/WC candidate."""
    if set(grid["grid"]) != set(ALIAS):
        raise ValueError("WORKOUT_COURSE_UNIVERSE")
    results = {}
    for key, course in ALIAS.items():
        ref = grid["grid"][key]
        assert len(ref) == 121 and all(ref)
        py = [workout_final_1f_band(i / 10, course) for i in range(80, 201)]
        test = [candidate(i / 10, course) for i in range(80, 201)]
        wc_or_hc = "Ｐ" not in key
        assert (ref == test) == wc_or_hc
        results[key] = dict(
            source_course=course,
            matched_scope=wc_or_hc,
            baseline_mismatches=sum(x != y for x, y in zip(ref, py)),
            candidate_mismatches=sum(x != y for x, y in zip(ref, test)) if wc_or_hc else None,
        )
    return dict(
        positions_per_course=121,
        results=results,
        expanded_label_missing=grid["expanded_label_missing"],
        yearless_missing=grid["yearless_missing"],
    )


def fixture(lap=115):
    b = flow.sample()
    b["records"]["WC"] = flow.f.ent([flow.f.wc("2095100002", "20981226", "0700", str(lap), tresen="0")])
    b["keibabook_final_workouts"][1].update(course="Ｗ", tresen="美", final1f=lap / 10)
    return b


def pack(band):
    m = dict(date="20990101", captured_at=L.FREEZE, res={"05": [["209901050111", "2-" + band + "-"]]})
    return build_packs(None, None, ingested_at=L.FREEZE, keibabook=m)[L.RACE]


def observe(b, band, *, priority, align):
    """Compare identical SOURCE and pack with exactly two interventions in process."""

    def stubs(source):
        original = build_source_runner_stubs(source)
        if priority and align:
            return workout_candidate.seed_matched_workout(original, source)
        if priority:
            # Retain the *rejected* priority-only intervention as a negative control.
            out = deepcopy(original)
            for row in out:
                rid = str(row["runner_id"])
                speed = _registered_common_workout_features(rid, source).get("workout_speed")
                if speed is not None:
                    row.setdefault("evidence_features", {})["workout_speed"] = speed
            return out
        return original

    p = None if band is None else pack(band)
    with (
        patch("jra_zero_touch_source_index_orchestrator.build_source_runner_stubs", side_effect=stubs),
        patch(
            "jra_source_to_evidence_features.workout_final_1f_band",
            candidate if align else workout_final_1f_band,
        ),
    ):
        _, env, r = bridge.prepare(b, p)
    source = env["artifact"]
    row = r["prepared_numerical_request"]["runners"][1]
    v = L.values(row)
    assert row["runner_id"] == "2"
    generated = r["source_feature_report"]["runners"]["2"]["generated_production_features"][
        "workout_speed"
    ]
    selected = row["evidence_features"]["workout_speed"]
    assert all(
        sum(t["feature"] == "workout_speed" for t in row["canonical_components"][k]["components"]) == 1
        for k in ("TRI", "SSI")
    )
    return dict(
        course=source["jra_registered_common"]["workout"]["runners"][1]["course"],
        generated=generated["category"],
        selected=selected["category"],
        selected_source=selected.get("source_authority"),
        TRI=v["TRI"],
        SSI=v["SSI"],
        ZAI_WIN=v["ZAI_WIN"],
    )


def run():
    b = fixture()
    out = {}
    for lab, align, priority in [
        ("current", False, False),
        ("priority_only_rejected", False, True),
        ("align_only", True, False),
        ("combined", True, True),
    ]:
        out[lab] = {
            band or "none": observe(b, band, priority=priority, align=align) for band in (None, "X", "C")
        }
    return out


if __name__ == "__main__":
    import sys

    if len(sys.argv) == 2 and sys.argv[1] == "--compare-js":
        print(json.dumps(compare(json.load(sys.stdin)), sort_keys=True, ensure_ascii=False, indent=2))
    else:
        print(json.dumps(run(), sort_keys=True, ensure_ascii=False, indent=2))
