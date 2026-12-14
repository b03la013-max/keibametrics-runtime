"""DRIVE32 audit (Drive 精読 J1 2026-12-14, n204/n206): candidates ON/OFF never change the signed FINAL."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc
from test_jra_drive27_role_formation import _with_tickets


def test_prereg_is_audit_with_off_twice_control():
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE32.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == {"AUTHORITY_NONINTERFERENCE_ON_OFF", "AUTHORITY_OFF_TWICE_CONTROL"}
    assert p["first_eligible_card"] == "2026-12-19"
    assert "n204" in p["sources"] and "n206" in p["sources"]


def test_all_registered_arms_pass_on_fixture():
    g = _with_tickets()
    before = copy.deepcopy(g)
    r = rc.authority_noninterference(g)
    assert g == before
    assert r["status"] == "PASS", r
    assert r["final_sha_off"] == r["final_sha_on"] == r["final_sha_off2"]
    assert r["arms_checked"] == len(rc.CANDIDATES) and not r["leak_arms"]


def test_leaking_arm_is_detected_and_named():
    g = _with_tickets()
    shared = g["role_registry"]

    def leaky(f):                       # writes into the production object it closed over
        shared.append({"column": "W", "runner_id": 99, "status": "PROTECTED"})
        return True
    r = rc.authority_noninterference(g, {"OK": lambda f: False, "LEAKY": leaky})
    assert r["status"] == "AUTHORITY_LEAKAGE" and r["leak_arms"] == ["LEAKY"]


def test_nondeterministic_arm_is_detected():
    calls = []

    def flip(f):
        calls.append(1)
        f["_cap_tickets"] = len(calls)
        return True
    r = rc.authority_noninterference(_with_tickets(), {"FLIP": flip})
    assert r["status"] == "NONDETERMINISTIC" and r["nondeterministic_arms"] == ["FLIP"]


def test_arm_error_is_recorded_not_raised():
    def boom(f):
        raise KeyError("x")
    r = rc.authority_noninterference(_with_tickets(), {"BOOM": boom})
    assert r["status"] == "PASS" and r["arm_errors"] == ["BOOM"]


def test_freeze_forward_records_noninterference(tmp_path):
    import datetime as dt, shutil
    rid = "KM-JRA-TKY-20261115-R11"
    (tmp_path / "runtime/final_artifacts").mkdir(parents=True)
    shutil.copy(f"runtime/final_artifacts/{rid}.json", tmp_path / f"runtime/final_artifacts/{rid}.json")
    src = (tmp_path / f"runtime/final_artifacts/{rid}.json").read_bytes()
    post = dt.datetime.fromisoformat(json.loads(src)["scheduled_post_at"])
    assert rc.freeze_forward("20261115", root=tmp_path, now=post - dt.timedelta(minutes=30)) == [rid]
    body = json.loads((tmp_path / rc.FWD / rid / "pre_result.json").read_text())
    ni = body["noninterference"]
    assert ni["status"] == "PASS" and ni["final_sha_off"] == ni["final_sha_on"] == ni["final_sha_off2"]
    assert (tmp_path / f"runtime/final_artifacts/{rid}.json").read_bytes() == src
