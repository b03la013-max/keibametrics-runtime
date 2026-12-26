"""DRIVE43 day plans checked against a meeting calendar registered apart from the plan generator (Drive 精読 2026-12-22, n459).

Source: Astra HQ3_JRA_CP031 J31_CLAUDE.md / FINDINGS.md §1 (synthetic only, public main e7b21ba4 = #848): when a
meeting date loses its day plan, every FINAL and every result together, nothing on the roster points at that date,
so the date is invisible to drive43_schedule_check and the count can still reach a verdict. A plan whose file name
and content agree is not proof the date is complete. NON-PRODUCTION, record only: widths, controls, gates and
adoption / rollback rules unchanged."""
import importlib.util, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

_spec = importlib.util.spec_from_file_location("_d29c", Path(__file__).with_name("test_jra_drive41_43_cp029_schedule.py"))
d29 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(d29)


def _ids(d, n):
    return [f"KM-JRA-NKY-{d}-R{i:02d}" for i in range(1, n + 1)]


def test_a_date_lost_whole_is_seen_only_through_the_calendar(tmp_path):
    a, b = "20261226", "20261227"
    d29._plan(tmp_path, a, _ids(a, 3))
    rows = [{"race_id": r, "date": a, "diff": 0} for r in _ids(a, 3)]
    # 12/27: plan, FINALs and results all gone -> without a calendar the date does not exist
    plain = rc.drive43_schedule_check(list(rows), [], root=tmp_path)
    assert plain["dates_without_plan"] == [] and plain["calendar"]["registered"] is False
    cal = ({a: 3, b: 3}, b)
    s = rc.drive43_schedule_check(list(rows), [], root=tmp_path, calendar=cal)
    assert s["dates_without_plan"] == [b] and s["calendar"]["count_mismatch"] == []


def test_plan_with_fewer_races_than_the_calendar_and_off_calendar_rows(tmp_path):
    a = "20261226"
    d29._plan(tmp_path, a, _ids(a, 2))  # the plan itself is short by one race (name and content agree)
    rows = [{"race_id": r, "date": a, "diff": 0} for r in _ids(a, 2)]
    s = rc.drive43_schedule_check(list(rows), [], root=tmp_path, calendar=({a: 3}, a))
    assert s["calendar"]["count_mismatch"] == [a] and s["scheduled_final_missing"] == []
    b = "20261228"
    d29._plan(tmp_path, b, _ids(b, 2))
    rows2 = rows + [{"race_id": r, "date": b, "diff": 0} for r in _ids(b, 2)]
    s = rc.drive43_schedule_check(rows2, [], root=tmp_path, calendar=({a: 2}, b))
    assert s["calendar"]["off_calendar"] == [b] and s["calendar"]["count_mismatch"] == []


def test_gate_needs_a_calendar_that_covers_the_gate_date():
    rows = d29._rows(90, 36)
    gd = rows[-1]["date"]
    ok = {"checked_dates": 90, "dates_without_plan": [], "not_in_plan": [], "scheduled_final_missing": []}
    base = rc.drive43_gate_report(rows, [], n_boot=50, closed_through=gd, schedule=ok)["summary"]["verdict"]
    assert base != "HOLD"  # legacy schedule without a calendar entry: unchanged (control)
    cal = {"registered": True, "covered_through": gd, "count_mismatch": [], "off_calendar": []}
    v = lambda c: rc.drive43_gate_report(rows, [], n_boot=50, closed_through=gd,
                                        schedule={**ok, "calendar": c})["summary"]["verdict"]
    assert v(cal) == base
    assert v({**cal, "registered": False, "covered_through": None}) == "HOLD"
    assert v({**cal, "covered_through": rows[-37]["date"]}) == "HOLD"
    assert v({**cal, "count_mismatch": [rows[0]["date"]]}) == "HOLD"
    assert v({**cal, "off_calendar": [rows[40]["date"]]}) == "HOLD"
    assert v({**cal, "count_mismatch": ["20990101"]}) == base  # after the gate date: the fixed verdict stays


def test_calendar_shape(tmp_path):
    p = tmp_path / rc.DRIVE43_CALENDAR
    p.parent.mkdir(parents=True)
    good = {"source": "JRA 開催日程（手写し）", "covered_through": "20261228", "dates": {"20261226": 24, "20261227": 36}}
    p.write_text(json.dumps(good))
    assert rc._d43_calendar(tmp_path) == ({"20261226": 24, "20261227": 36}, "20261228")
    for bad in ({**good, "dates": {"20261226": True}}, {**good, "dates": {"20261229": 24}},
                {**good, "covered_through": "2026-12-28"}, {**good, "dates": {"20261226": 0}},
                {k: v for k, v in good.items() if k != "source"}):
        p.write_text(json.dumps(bad))
        assert rc._d43_calendar(tmp_path) is None, bad
    p.write_text("{")
    assert rc._d43_calendar(tmp_path) is None


def test_registered_calendar_reads_and_covers_the_first_cards():
    # 2026-12-27 (CP033, n464): JRA published 12/26 and 12/27 (中山・阪神 各12R) copied by hand
    got = rc._d43_calendar(Path("."))
    assert got is not None and got[1] >= rc.DRIVE43_FIRST_ELIGIBLE
    assert all(d >= rc.DRIVE43_FIRST_ELIGIBLE for d in got[0])
