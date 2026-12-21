import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime/analysis")); sys.path.insert(0, str(ROOT / "runtime"))
import jra_rev2_shadow as R2

JST = dt.timezone(dt.timedelta(hours=9))
FINAL = {"sha256": "x", "scheduled_post_at": "2026-11-28T10:05:00+09:00",
         "final_prediction_package": {"ranking": ["3", "1", "2", "4"],
                                      "roles": {"3": ["W", "P2", "P3"], "1": ["P2", "P3"], "2": ["P3"], "4": []}},
         "final_ticket": {"frozen_at": "t", "no_bet": False, "tickets": [
             {"bet_type": "EXACTA", "selection": [3, 1], "stake": 100},
             {"bet_type": "EXACTA", "selection": [3, 2], "stake": 100}]}}


def test_withdrawal_makes_rev2_without_touching_rev1():
    import copy
    f = copy.deepcopy(FINAL)
    rec = R2.build("KM-JRA-TKY-20261128-R01", f, "obs", [{"type": "競走除外", "horse_no": 2}], dt.datetime(2026, 11, 28, 9, 55, tzinfo=JST))
    assert rec["material"] and rec["withdrawn"] == [2]
    assert rec["rev2"]["ranking"] == ["3", "1", "4"] and "2" not in rec["rev2"]["roles"]
    assert rec["rev2"]["removed_tickets"] == 1 and rec["rev2"]["investment"] == 100
    assert f == FINAL and rec["production_effect"] == "NONE"


def test_jockey_change_is_recorded_but_not_material():
    rec = R2.build("KM-JRA-TKY-20261128-R01", FINAL, "obs", [{"type": "騎手変更", "horse_no": 1}], dt.datetime(2026, 11, 28, 9, 55, tzinfo=JST))
    assert not rec["material"] and "rev2" not in rec and rec["other_changes"]
    assert rec["body_weight_odds"] == "NOT_OBSERVED_BY_V1"


def test_notice_lookup_maps_meeting_name_to_venue(tmp_path, monkeypatch):
    monkeypatch.setattr(R2, "ROOT", tmp_path)
    d = tmp_path / "runtime/jra_official_daily"; d.mkdir(parents=True)
    (d / "2026-11-28.json").write_text(json.dumps({"observations": [{"observed_at": "a", "last_seen_at": "b", "notices": {
        "meetings": [{"meeting": "5回東京7日", "races": {"1": [{"type": "出走取消", "horse_no": 4}]}},
                     {"meeting": "5回京都7日", "races": {"1": []}}]}}]}, ensure_ascii=False))
    at, n = R2.notices_for("2026-11-28", "KM-JRA-TKY-20261128-R01")
    assert at == "b" and n[0]["horse_no"] == 4
    assert R2.notices_for("2026-11-28", "KM-JRA-KYO-20261128-R01")[1] == []


def test_check_writes_once_inside_the_window_only(tmp_path, monkeypatch):
    monkeypatch.setattr(R2, "ROOT", tmp_path); monkeypatch.setattr(R2, "OUT", tmp_path / "runtime/jra_rev2_shadow")
    rid = "KM-JRA-TKY-20261128-R01"
    (tmp_path / "runtime/jra_race_day_status").mkdir(parents=True)
    (tmp_path / "runtime/jra_race_day_status/2026-11-28.json").write_text(json.dumps({"races": [{"race_id": rid, "post": "2026-11-28T10:05:00+09:00"}]}))
    (tmp_path / "runtime/final_artifacts").mkdir(parents=True)
    (tmp_path / f"runtime/final_artifacts/{rid}.json").write_text(json.dumps(FINAL))
    (tmp_path / "runtime/jra_official_daily").mkdir(parents=True)
    (tmp_path / "runtime/jra_official_daily/2026-11-28.json").write_text(json.dumps({"observations": [{"observed_at": "2026-11-28T09:50:00+09:00", "notices": {"meetings": [{"meeting": "5回東京7日", "races": {"1": []}}]}}]}, ensure_ascii=False))
    assert R2.check("2026-11-28", dt.datetime(2026, 11, 28, 9, 40, tzinfo=JST)) == []
    assert R2.check("2026-11-28", dt.datetime(2026, 11, 28, 9, 56, tzinfo=JST)) == [{"race_id": rid, "material": False}]
    assert R2.check("2026-11-28", dt.datetime(2026, 11, 28, 9, 58, tzinfo=JST)) == []
    assert R2.check("2026-11-28", dt.datetime(2026, 11, 28, 10, 6, tzinfo=JST)) == []


def _obs_env(tmp_path, monkeypatch):
    monkeypatch.setattr(R2, "ROOT", tmp_path); monkeypatch.setattr(R2, "OUT", tmp_path / "runtime/jra_rev2_shadow")
    rid = "KM-JRA-TKY-20261206-R01"
    for d in ("runtime/jra_race_day_status", "runtime/final_artifacts", "runtime/jra_formal_intents"):
        (tmp_path / d).mkdir(parents=True)
    (tmp_path / "runtime/jra_race_day_status/2026-12-06.json").write_text(json.dumps({"races": [{"race_id": rid, "post": "2026-12-06T10:05:00+09:00"}]}))
    (tmp_path / f"runtime/final_artifacts/{rid}.json").write_text(json.dumps(FINAL))
    (tmp_path / f"runtime/jra_formal_intents/{rid}-LIVE-R1.json").write_text(json.dumps(
        {"race_no": 1, "race_date": "2026-12-06", "jra_source": {"jra_meeting_key": "0520260509"}}))
    return rid


DETAIL = {"race_environment": {"going": "良"}, "runners": [
    {"horse_no": 2, "win_odds": 3.1, "popularity_rank": 1, "current_body_weight": 480, "current_body_weight_change": -6, "status": "ACTIVE"},
    {"horse_no": 1, "win_odds": 5.0, "popularity_rank": 2, "current_body_weight": 500, "current_body_weight_change": 2, "status": "ACTIVE"}]}
SNAP = {"fetched_at": "2026-12-06T00:55:00+00:00", "cutoff_relation": "PRE_CUTOFF", "snapshot_sha256": "s", "source_id": "JRA-OFFICIAL-RACE-CARD-DETAIL-REOBSERVATION"}


def _snap(at):
    return dict(SNAP, fetched_at=at, snapshot_sha256="s" + at[-8:-6])


def test_observe_takes_two_points_and_freezes_once(tmp_path, monkeypatch):
    rid = _obs_env(tmp_path, monkeypatch)
    calls = []
    def fetch(cutoff, d, mk, rno):
        calls.append((cutoff, d, mk, rno))
        at = "2026-12-06T00:53:00+00:00" if len(calls) == 1 else "2026-12-06T00:54:30+00:00"
        return DETAIL, _snap(at)
    od = tmp_path / "runtime/jra_rev2_shadow/2026-12-06/obs"
    assert R2.observe("2026-12-06", dt.datetime(2026, 12, 6, 9, 50, tzinfo=JST), fetch) == []
    assert R2.observe("2026-12-06", dt.datetime(2026, 12, 6, 9, 53, tzinfo=JST), fetch) == []
    assert (od / f"{rid}.first.json").exists() and not (od / f"{rid}.json").exists()
    assert R2.observe("2026-12-06", dt.datetime(2026, 12, 6, 9, 53, 50, tzinfo=JST), fetch) == [] and len(calls) == 1
    assert R2.observe("2026-12-06", dt.datetime(2026, 12, 6, 9, 54, 30, tzinfo=JST), fetch) == [{"race_id": rid, "status": "OBSERVED"}]
    assert calls[0] == ("2026-12-06T10:05:00+09:00", "2026-12-06", "0520260509", 1) and len(calls) == 2
    rec = json.loads((od / f"{rid}.json").read_text())
    assert rec["first_observed_at"] == "2026-12-06T00:53:00+00:00" and rec["observed_at"] == "2026-12-06T00:54:30+00:00"
    assert [r["horse_no"] for r in rec["runners"]] == [1, 2] and rec["runners"][1]["current_body_weight_change"] == -6
    assert rec["production_effect"] == "NONE" and not (od / f"{rid}.first.json").exists()
    snap = json.loads((od / f"{rid}.snap.json").read_text())
    assert snap["second"]["snap"]["fetched_at"] == "2026-12-06T00:54:30+00:00"
    assert R2.observe("2026-12-06", dt.datetime(2026, 12, 6, 9, 58, tzinfo=JST), fetch) == [] and len(calls) == 2
    assert R2.observe("2026-12-06", dt.datetime(2026, 12, 6, 10, 6, tzinfo=JST), fetch) == []


def test_observe_failure_is_retried_then_frozen_as_failed(tmp_path, monkeypatch):
    rid = _obs_env(tmp_path, monkeypatch)
    def bad(*a):
        raise ValueError("JRA_DETAIL_REOBSERVATION_POST_CUTOFF")
    assert R2.observe("2026-12-06", dt.datetime(2026, 12, 6, 9, 55, tzinfo=JST), bad) == []
    assert not (tmp_path / f"runtime/jra_rev2_shadow/2026-12-06/obs/{rid}.json").exists()
    assert R2.observe("2026-12-06", dt.datetime(2026, 12, 6, 10, 3, 30, tzinfo=JST), bad) == [{"race_id": rid, "status": "FETCH_FAILED"}]
    rec = json.loads((tmp_path / f"runtime/jra_rev2_shadow/2026-12-06/obs/{rid}.json").read_text())
    assert rec["revision_in_force"] == "REV1" and "POST_CUTOFF" in rec["last_error"]["error"]
    lines = (tmp_path / f"runtime/jra_rev2_shadow/2026-12-06/obs/{rid}.attempts.jsonl").read_text().splitlines()
    assert len(lines) == 2


def test_observe_rejects_post_cutoff_snapshot(tmp_path, monkeypatch):
    rid = _obs_env(tmp_path, monkeypatch)
    late = dict(SNAP, cutoff_relation="POST_CUTOFF")
    assert R2.observe("2026-12-06", dt.datetime(2026, 12, 6, 9, 55, tzinfo=JST), lambda *a: (DETAIL, late)) == []
    assert not (tmp_path / f"runtime/jra_rev2_shadow/2026-12-06/obs/{rid}.first.json").exists()


def _daily(tmp_path, monkeypatch, *observations):
    monkeypatch.setattr(R2, "ROOT", tmp_path)
    d = tmp_path / "runtime/jra_official_daily"; d.mkdir(parents=True, exist_ok=True)
    (d / "2026-11-22.json").write_text(json.dumps({"observations": list(observations)}, ensure_ascii=False))


def _ob(at, meetings):
    return {"observed_at": at, "last_seen_at": at, "notices": None if meetings is None else {"meetings": [
        {"meeting": k, "races": v} for k, v in meetings]}}


W = [{"type": "出走取消", "horse_no": 4}]
RID, KEY = "KM-JRA-TKY-20261122-R01", "0520260506"
NOW = dt.datetime(2026, 11, 22, 9, 55, tzinfo=JST)


def test_notice_uses_the_same_meeting_day_when_two_days_are_listed(tmp_path, monkeypatch):
    assert R2.meeting_label(RID, KEY) == "5回東京6日" and R2.meeting_label(RID, None) is None
    _daily(tmp_path, monkeypatch, _ob("2026-11-22T09:54:00+09:00", [("5回東京5日", {"1": []}), ("5回東京6日", {"1": W})]))
    assert R2.notices_for("2026-11-22", RID, KEY, NOW)[1] == W
    assert R2.notices_for("2026-11-22", RID) == (None, None)      # day unknown and ambiguous -> unknown


def test_failed_latest_or_stale_or_missing_row_is_unknown_not_empty(tmp_path, monkeypatch):
    good = _ob("2026-11-22T09:38:00+09:00", [("5回東京6日", {"1": []})])
    _daily(tmp_path, monkeypatch, good, _ob("2026-11-22T09:54:00+09:00", None))
    assert R2.notices_for("2026-11-22", RID, KEY, NOW) == (None, None)
    _daily(tmp_path, monkeypatch, good)
    assert R2.notices_for("2026-11-22", RID, KEY, NOW) == (None, None)
    assert R2.notices_for("2026-11-22", RID, KEY, NOW - dt.timedelta(minutes=10))[1] == []
    for other in ([("5回東京5日", {"1": W})], [("5回京都6日", {"1": W})], [("5回東京6日", {"2": W})]):
        _daily(tmp_path, monkeypatch, _ob("2026-11-22T09:54:00+09:00", other))
        assert R2.notices_for("2026-11-22", RID, KEY, NOW) == (None, None)


def test_notice_observed_after_now_is_unknown_then_read_on_retry(tmp_path, monkeypatch):
    _daily(tmp_path, monkeypatch, _ob("2026-11-22T09:55:01+09:00", [("5回東京6日", {"1": W})]))
    assert R2.notices_for("2026-11-22", RID, KEY, NOW) == (None, None)      # 1 s in the future
    assert R2.notices_for("2026-11-22", RID, KEY, NOW + dt.timedelta(seconds=1))[1] == W      # age 0 is valid


def test_autopilot_checks_with_the_time_after_the_notices_were_fetched(tmp_path, monkeypatch):
    sys.path.insert(0, str(ROOT / "runtime/jra_source_runtime"))
    import jra_official_daily
    import jra_race_day_autopilot as A
    rid = _obs_env(tmp_path, monkeypatch)
    clock = [dt.datetime(2026, 12, 6, 9, 55, tzinfo=JST)]

    class Clock(dt.datetime):
        @classmethod
        def now(cls, tz=None):
            return clock[0]

    def record(root, date, force=False):
        clock[0] += dt.timedelta(seconds=3)
        d = root / "runtime/jra_official_daily"; d.mkdir(parents=True, exist_ok=True)
        (d / f"{date}.json").write_text(json.dumps({"observations": [
            _ob(clock[0].isoformat(), [("5回東京9日", {"1": []})])]}, ensure_ascii=False))

    monkeypatch.setattr(A._dt, "datetime", Clock)
    monkeypatch.setattr(R2, "observe", lambda *a: [])
    monkeypatch.setattr(jra_official_daily, "record", record)
    assert A._rev2_shadow_check(tmp_path, "2026-12-06") == [{"race_id": rid, "material": False}]
    rec = json.loads((tmp_path / f"runtime/jra_rev2_shadow/2026-12-06/{rid}.json").read_text())
    assert rec["checked_at"] >= rec["official_notices_observed_at"]
