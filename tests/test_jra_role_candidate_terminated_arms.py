"""Owner 2026-12-07 第1回採否判断 ①：市場上位3〜5頭を足す3案の前向きの記録を 12/08 の開催から止める。"""
import datetime as dt, json, shutil, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

RID = "KM-JRA-TKY-20261115-R11"
STOPPED = {"W_PLUS_MARKET_TOP3", "P2_MARKET_TOP3", "P3_MARKET_TOP5"}


def _root(tmp_path):
    (tmp_path / "runtime/final_artifacts").mkdir(parents=True)
    shutil.copy(Path(".").resolve() / f"runtime/final_artifacts/{RID}.json",
                tmp_path / f"runtime/final_artifacts/{RID}.json")
    return tmp_path


def _post(root):
    return dt.datetime.fromisoformat(
        json.loads((root / f"runtime/final_artifacts/{RID}.json").read_text())["scheduled_post_at"])


def test_registered_stop_matches_owner_decision():
    assert set(rc.TERMINATED_ARMS) == STOPPED
    assert all(n in rc.CANDIDATES for n in STOPPED)  # functions kept for replay / old freezes
    decision = json.loads(Path("profiles/KM_JRA_FIRST_ADOPTION_DECISION_20261207.json").read_text())
    assert set(decision["terminated_arms"]) == STOPPED
    for n in STOPPED:
        assert rc.TERMINATED_ARMS[n]["from_race_date"] == decision["terminated_from_race_date"] == "20261208"
        assert not rc.terminated(n, "20261207") and rc.terminated(n, "20261208") and rc.terminated(n, "20261212")
    # continued arms are not stopped
    for n in ("W_PLUS_MARKET1", "W_PLUS_STATIC_SAME_COUNT_CONTROL", "P2_STATIC_SAME_COUNT_CONTROL",
              "P3_STATIC_SAME_COUNT_CONTROL", "W_PLUS_STATIC2_SAME_BUDGET"):
        assert not rc.terminated(n, "20261212")


def test_freeze_before_stop_date_is_unchanged(tmp_path):
    root = _root(tmp_path)
    rc.freeze_forward("20261115", root=root, now=_post(root) - dt.timedelta(minutes=30))
    body = json.loads((root / rc.FWD / RID / "pre_result.json").read_text())
    assert "terminated_arms" not in body and set(body["arms"]) == set(rc.CANDIDATES)


def test_freeze_on_or_after_stop_date_records_null_with_reason(tmp_path, monkeypatch):
    root = _root(tmp_path)
    for n in STOPPED:  # treat the fixture race as if it ran on/after the stop date
        monkeypatch.setitem(rc.TERMINATED_ARMS, n, {**rc.TERMINATED_ARMS[n], "from_race_date": "20261115"})
    rc.freeze_forward("20261115", root=root, now=_post(root) - dt.timedelta(minutes=30))
    body = json.loads((root / rc.FWD / RID / "pre_result.json").read_text())
    assert set(body["arms"]) == set(rc.CANDIDATES)
    assert set(body["terminated_arms"]) == STOPPED
    assert all(body["arms"][n] is None for n in STOPPED)
    ev = rc.evaluate_forward(root=root)  # no result yet: nothing counted, no crash
    assert ev["summary"]["baseline"]["races"] == 0
