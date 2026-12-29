"""DRIVE43: contradictions inside a gap record keep the day on HOLD (Drive 精読 2026-12-27, n478).

Source: Astra HQ3_JRA_CP036 (Drive, 2026-12-27 04:39 JST) CHECKPOINT P0 / history/J36guard.patch, synthetic only:
after #875 a record whose latest failure disagrees with its run history, that belongs to another execution, that is
an acceptance-only copy, or whose race already has a settled result still counted as SOURCE_GAP_NO_FINAL (5 synthetic
cases moved SUPPORTED -> HOLD, 3 normal cases unchanged). NON-PRODUCTION, record only: widths, controls, gates and
adoption rules unchanged. Not a signature or provenance proof."""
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


def _formal(root, run="9"):
    return record_formal_failure(root, {"race_id": R, "family_id": "JRA", "execution_id": E},
                                 {"run_id": run, "first_failed_stage": "SOURCE_ACQUISITION", "conclusion": "failure"})


def _edit(p, fn):
    g = json.loads(p.read_text())
    fn(g)
    p.write_text(json.dumps(g))


def test_producer_history_stays_a_gap(tmp_path):
    _formal(tmp_path, "9")
    p = _formal(tmp_path, "10")  # numeric latest is 10, lexically "9" sorts last
    assert json.loads(p.read_text())["formal_execution_failure"]["run_id"] == "10"
    assert _reason(tmp_path) == "SOURCE_GAP_NO_FINAL"


def test_derived_suffix_of_the_same_execution_is_allowed(tmp_path):
    p = Path(tmp_path) / "runtime/exact_gaps" / f"{E}-TEMPORAL.json"
    p.parent.mkdir(parents=True)
    p.write_text(json.dumps({"race_id": R, "execution_id": E, "first_blocked_stage": "TSL"}))
    assert _reason(tmp_path) == "SOURCE_GAP_NO_FINAL"


@pytest.mark.parametrize("case", ["wrong_latest", "other_execution", "replay_key", "acceptance", "pipeline_ready",
                                  "run_claim", "run_family", "run_conclusion", "manifest_exec"])
def test_contradictions_hold(tmp_path, case):
    _formal(tmp_path, "9")
    p = _formal(tmp_path, "10")

    def fn(g):
        runs = g["formal_execution_failures"]
        if case == "wrong_latest":
            g["formal_execution_failure"] = runs["9"]
        elif case == "other_execution":
            runs["10"]["execution_id"] = R + "-LIVE-R2"
        elif case == "replay_key":
            runs["010"] = dict(runs["10"], run_id="010")
        elif case == "acceptance":
            g["acceptance_only"] = True
        elif case == "pipeline_ready":
            g["production_full_pipeline_ready"] = True
        elif case == "run_claim":
            runs["9"]["production_prediction_change"] = True
        elif case == "run_family":
            runs["9"]["family_id"] = "BAN"
        elif case == "run_conclusion":
            runs["9"]["conclusion"] = "success"
        elif case == "manifest_exec":
            g["source_checkpoint_manifest"] = {"race_id": R, "source_execution_id": R + "-LIVE-R2"}
    _edit(p, fn)
    assert _reason(tmp_path) == "SCHEDULED_FINAL_MISSING"


def test_settled_result_contradicts_no_final(tmp_path):
    _formal(tmp_path)
    r = Path(tmp_path) / "runtime/results" / f"{R}.json"
    r.parent.mkdir(parents=True)
    r.write_text("{}")
    assert _reason(tmp_path) == "SCHEDULED_FINAL_MISSING"


def test_saved_records_in_the_drive43_window_still_pass():
    root = Path(__file__).resolve().parents[1]
    paths = sorted((root / "runtime/exact_gaps").glob("KM-JRA-*.json"))
    win = [p for p in paths if p.stem.split("-")[3] >= "20261128"]  # saved day plans start 11/28
    assert win
    for p in win:
        assert rc._d43_gap_record_ok(p, json.loads(p.read_text())["race_id"]), p.name
