"""DRIVE43: a gap record counts as "no FINAL ever existed" only if its shape holds (Drive 精読 2026-12-27, n472).

Source: Astra HQ3_JRA_CP035 (Drive, 2026-12-27 02:32 JST) CHECKPOINT §3 / history/J35gapGuard.patch, synthetic only:
with the file-name check, an empty, truncated, other-race or signed-looking runtime/exact_gaps record turned a missing
FINAL into SOURCE_GAP_NO_FINAL, and over 91 synthetic days one losing race dropped that way moved the gap from
NO_DIFFERENCE to SUPPORTED. NON-PRODUCTION, record only: widths, controls, gates and adoption rules unchanged."""
import json, sys
from pathlib import Path
import pytest
sys.path[:0] = ["runtime/analysis", "runtime"]
import jra_role_candidate_replay as rc
from jra_single_entry_outcome import record_formal_failure

D = "20261226"
R = f"KM-JRA-HSN-{D}-R01"
E = R + "-LIVE-R1"


def _reason(root):
    out = []
    rc.drive43_schedule_check([], out, root=root, plan=lambda d: ({R}, set()), calendar=({D: 1}, D, {D: [R]}))
    assert [x["race_id"] for x in out] == [R]
    return out[0]["reason"]


def _formal(root):
    return record_formal_failure(root, {"race_id": R, "family_id": "JRA", "execution_id": E},
                                 {"run_id": "10", "first_failed_stage": "SOURCE_ACQUISITION", "conclusion": "failure"})


def _prep(root, **kw):
    g = {"race_id": R, "family_id": "JRA", "status": "PARTIAL_EXACT_GAP_IDENTIFIED", "first_blocked_stage": "TSL",
         "source_checkpoint_manifest": {"race_id": R, "source_execution_id": E}}
    g.update(kw)
    p = Path(root) / "runtime/exact_gaps" / f"{E}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(g))
    return p


def test_real_producer_shapes_are_gaps(tmp_path):
    _formal(tmp_path)
    assert _reason(tmp_path) == "SOURCE_GAP_NO_FINAL"
    _prep(tmp_path / "b")
    assert _reason(tmp_path / "b") == "SOURCE_GAP_NO_FINAL"


@pytest.mark.parametrize("raw", ["", "{", "null", "[]", "{}", '{"race_id":"other"}', '{"race_id":"%s"}' % R,
                                 '{"race_id":"%s","first_blocked_stage":"X","race_id":"%s"}' % (R, R), b"\xff"])
def test_name_alone_is_not_a_gap(tmp_path, raw):
    p = _formal(tmp_path)
    p.write_bytes(raw if isinstance(raw, bytes) else raw.encode())
    assert _reason(tmp_path) == "SCHEDULED_FINAL_MISSING"


@pytest.mark.parametrize("kw", [{"signed_final": True}, {"final_sha256": "a" * 64}, {"family_id": "BAN"},
                                {"first_blocked_stage": " "}, {"source_checkpoint_manifest": {"race_id": "other"}},
                                {"formal_execution_failures": {}},
                                {"formal_execution_failures": {"1": {"run_id": "1", "race_id": "other",
                                                                     "signed_final": False, "first_failed_stage": "S"}}}])
def test_contradicting_fields_hold(tmp_path, kw):
    _prep(tmp_path, **kw)
    assert _reason(tmp_path) == "SCHEDULED_FINAL_MISSING"


def test_final_on_disk_or_one_bad_sibling_holds(tmp_path):
    _formal(tmp_path)
    (tmp_path / "runtime/exact_gaps" / f"{R}-LIVE-R2.json").write_text("{}")
    assert _reason(tmp_path) == "SCHEDULED_FINAL_MISSING"
    (tmp_path / "runtime/exact_gaps" / f"{R}-LIVE-R2.json").unlink()
    f = tmp_path / "runtime/final_artifacts" / f"{R}.json"
    f.parent.mkdir(parents=True)
    f.write_text("{}")
    assert _reason(tmp_path) == "SCHEDULED_FINAL_MISSING"


def test_symlink_is_not_a_gap(tmp_path):
    src = _prep(tmp_path / "src")
    d = tmp_path / "runtime/exact_gaps"
    d.mkdir(parents=True)
    (d / f"{E}.json").symlink_to(src)
    assert _reason(tmp_path) == "SCHEDULED_FINAL_MISSING"


def test_nested_calendar_ids_refuse_instead_of_raising(tmp_path):
    p = Path(tmp_path) / rc.DRIVE43_CALENDAR
    p.parent.mkdir(parents=True)
    p.write_text(json.dumps({"source": "fixture", "covered_through": D, "dates": {D: 1}, "race_ids": {D: [[R]]}}))
    assert rc._d43_calendar(tmp_path, with_slots=True) is None


def test_saved_gap_records_pass_the_shape_check():
    """Reference: every saved day plan from 11/28 on — the races neither FINAL nor scope-excluded keep a valid record."""
    root = Path(".")
    n = 0
    for p in sorted((root / "runtime/jra_race_day_plan").glob("????-??-??.json")):
        d = p.stem.replace("-", "")
        got = rc._d43_day_plan(root, d) if d >= "20261128" else None
        if got is None:
            continue
        ids, scope = got
        finals = {q.stem for q in (root / "runtime/final_artifacts").glob(f"KM-JRA-*-{d}-R*.json")}
        for rid in ids - finals - scope:
            n += 1
            assert rc._d43_recorded_gap(root, rid), rid
    assert n >= 0


def test_amendment_recorded():
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261226_DRIVE43.json").read_text())
    a = [x for x in p["amendments"] if "n472" in x.get("change", "")]
    assert a and p["production_effect"] == "NONE" and p["record_only"] is True
