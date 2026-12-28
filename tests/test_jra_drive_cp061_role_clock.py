"""HQ3 JRA CP061 J68 (Drive 精読 n508, 2026-12-28): the three legacy research readers of the role
candidate replay (evaluate_forward / evaluate_nobet_forward / evaluate_drive35_forward) compared
freeze and result times as text. Equal instants in different offsets were mis-ordered and late
freezes could be scored. Record only: no production, signing, threshold or arm change."""
import json, subprocess, sys
from pathlib import Path

import pytest

sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc


def test_role_time_compares_instants_not_text():
    freeze = rc._role_time("2026-12-28T14:50:00+09:00")       # 05:50 UTC
    result = rc._role_time("2026-12-28T06:04:00+00:00")
    assert "2026-12-28T14:50:00+09:00" >= "2026-12-28T06:04:00+00:00"   # the old text order said "late"
    assert freeze < result                                              # the real order is "before"
    late = rc._role_time("2026-12-28T06:01:00+00:00")                  # after a 15:00 JST post
    post = rc._role_time("2026-12-28T15:00:00+09:00")
    assert "2026-12-28T06:01:00+00:00" < "2026-12-28T06:04:00+00:00" and late > post
    assert rc._role_time("2026-12-28T06:00:00Z") == post


@pytest.mark.parametrize("bad", ["2026-12-28T15:00:00", "not a time", None, 123])
def test_role_time_without_zone_is_held(bad):
    with pytest.raises(rc._RoleHold, match="TIME_UNKNOWN"):
        rc._role_time(bad)


def test_role_packet_rejects_duplicate_keys_and_nonfinite(tmp_path):
    p = tmp_path / "x.json"
    p.write_text('{"a": 1, "a": 2}')
    with pytest.raises(rc._RoleHold, match="DUPLICATE_JSON_KEY"):
        rc._role_packet(p)
    p.write_text('{"a": NaN}')
    with pytest.raises(rc._RoleHold, match="NONFINITE"):
        rc._role_packet(p)
    p.write_text('[1]')
    with pytest.raises(rc._RoleHold, match="INVALID_OBJECT"):
        rc._role_packet(p)


def _pre(root, name, body):
    d = root / rc.FWD / name
    d.mkdir(parents=True)
    (d / "pre_result.json").write_text(json.dumps(body))


def test_role_study_holds_with_reasons_and_never_certifies(tmp_path):
    _pre(tmp_path, "bad-name", {"race_id": "bad-name"})
    _pre(tmp_path, "KM-JRA-NAK-20261228-R01", {"race_id": "KM-JRA-NAK-20261228-R02"})
    _pre(tmp_path, "KM-JRA-NAK-20261228-R03", {"race_id": "KM-JRA-NAK-20261228-R03"})
    _pre(tmp_path, "KM-JRA-NAK-20261228-R04", {"race_id": "KM-JRA-NAK-20261228-R04"})
    (tmp_path / "runtime/results").mkdir(parents=True)
    (tmp_path / "runtime/results/KM-JRA-NAK-20261228-R04.json").write_text("{}")
    rows, report = rc._role_study(tmp_path, "paid", lambda *a: pytest.fail("must not build"))
    assert rows == []
    reasons = {e["race_id"]: e["reason"] for e in report["excluded"]}
    assert reasons == {"bad-name": "RACE_PATH_INVALID",
                       "KM-JRA-NAK-20261228-R01": "RACE_ID_MISMATCH",
                       "KM-JRA-NAK-20261228-R03": "AWAITING_RESULT",
                       "KM-JRA-NAK-20261228-R04": "INPUT_OR_SETTLEMENT_FileNotFoundError"}
    assert report["classification"] == "PRESTART_RESEARCH_REPLAY / NOT_CERTIFIED"
    assert report["evidence"]["certified_forward"] == 0


@pytest.mark.parametrize("fn", ["evaluate_forward", "evaluate_nobet_forward", "evaluate_drive35_forward"])
def test_three_readers_report_exclusions(tmp_path, fn):
    _pre(tmp_path, "KM-JRA-NAK-20261228-R05", {"race_id": "KM-JRA-NAK-20261228-R05"})
    ev = getattr(rc, fn)(root=tmp_path)
    assert ev["excluded"] == [{"race_id": "KM-JRA-NAK-20261228-R05", "reason": "AWAITING_RESULT"}]
    assert ev["evidence"]["certified_forward"] == 0


def _full_history():
    try:
        return subprocess.check_output(["git", "rev-parse", "--is-shallow-repository"], text=True).strip() == "false"
    except (OSError, subprocess.SubprocessError):
        return False


@pytest.mark.skipif(not _full_history(), reason="git commit times need the full history (fetch-depth: 0)")
def test_freeze_saved_after_post_is_excluded_on_repo_data():
    rid = "KM-JRA-TKY-20261129-R09"   # frozen 04:49:15Z, committed 04:50:02Z, post 13:50 JST (04:50Z)
    p = Path(rc.ROOT) / rc.FWD / rid / "pre_result.json"
    if not p.exists() or rc._d41_git_saved_at(p) is None:
        pytest.skip("frozen record not present in this checkout")
    pre = json.loads(p.read_text())
    assert rc._role_time(pre["frozen_at"]) < rc._role_time(pre["scheduled_post_at"]) < rc._d41_git_saved_at(p)
    ev = rc.evaluate_forward()
    assert {"race_id": rid, "reason": "EVENT_ORDER"} in ev["excluded"]
    assert rid not in {r["race_id"] for r in ev.get("rows", [])}
