"""DRIVE43 meeting calendar binds venue and race number, not only the count (Drive 精読 2026-12-27, n464).

Source: Astra HQ3_JRA_CP033 (Drive, 2026-12-26 22:07 JST) J33slots / FINDINGS P0-4, synthetic only: over 91 days and
3,264 slots a same-count substitution (阪神 -> 京都 on the first card) passed the per-date count check and reached a
verdict. With race_ids registered for a date, a plan whose race-id set differs is slot_mismatch and keeps the gate HOLD.
Calendars without race_ids keep the count-only behaviour. NON-PRODUCTION, record only: widths, controls, gates and
adoption / rollback rules unchanged."""
import json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

D = "20261226"


def card(day=D, venues=("HSN", "NKY")):
    return [f"KM-JRA-{v}-{day}-R{i:02d}" for v in venues for i in range(1, 13)]


def _write(root, **kw):
    p = Path(root) / rc.DRIVE43_CALENDAR
    p.parent.mkdir(parents=True, exist_ok=True)
    obj = {"source": "independent fixture", "covered_through": D, "dates": {D: 24}, "race_ids": {D: card()}}
    obj.update(kw)
    p.write_text(json.dumps(obj))
    return p


def test_same_count_other_venue_is_slot_mismatch(tmp_path):
    _write(tmp_path)
    cal = rc._d43_calendar(tmp_path, with_slots=True)
    assert cal[0] == {D: 24} and cal[2][D] == sorted(card())
    ok_ids = set(card())
    s = rc.drive43_schedule_check([{"race_id": r, "date": D, "diff": 0} for r in ok_ids], [], root=tmp_path,
                                  plan=lambda d: (ok_ids, set()))
    assert s["calendar"]["ids_checked"] and s["calendar"]["slot_mismatch"] == [] and s["calendar"]["count_mismatch"] == []
    swapped = set(card(venues=("KYO", "NKY")))  # 24 races, same count, 阪神 -> 京都
    s = rc.drive43_schedule_check([{"race_id": r, "date": D, "diff": 0} for r in swapped], [], root=tmp_path,
                                  plan=lambda d: (swapped, set()))
    assert s["calendar"]["count_mismatch"] == [] and s["calendar"]["slot_mismatch"] == [D]


def test_slot_mismatch_holds_the_gate():
    base = {"dates_without_plan": [], "not_in_plan": [],
            "calendar": {"registered": True, "covered_through": "20990101", "count_mismatch": [], "off_calendar": [],
                         "slot_mismatch": []}}
    rows = [{"race_id": f"KM-JRA-NKY-2026{m:02d}{d:02d}-R{r:02d}", "date": f"2026{m:02d}{d:02d}", "diff": 0}
            for m in (1, 2, 3, 4) for d in range(1, 29) for r in range(1, 13)]
    v = lambda sched: rc.drive43_gate_report(rows, [], n_boot=99, schedule=sched)["summary"]["verdict"]
    bad = json.loads(json.dumps(base))
    bad["calendar"]["slot_mismatch"] = [rows[0]["date"]]
    assert v(bad) == "HOLD"


def test_count_only_calendar_still_reads_and_does_not_check_ids(tmp_path):
    p = _write(tmp_path)
    obj = json.loads(p.read_text())
    obj.pop("race_ids")
    p.write_text(json.dumps(obj))
    assert rc._d43_calendar(tmp_path) == ({D: 24}, D)
    cal = rc._d43_calendar(tmp_path, with_slots=True)
    assert cal[2] is None
    ids = set(card(venues=("KYO", "NKY")))
    s = rc.drive43_schedule_check([], [], root=tmp_path, plan=lambda d: (ids, set()))
    assert s["calendar"]["ids_checked"] is False and s["calendar"]["slot_mismatch"] == []


def test_malformed_race_ids_make_the_calendar_unreadable(tmp_path):
    for bad in ({"race_ids": {D: card()[:23]}}, {"race_ids": {D: card()[:23] + card()[:1]}},
                {"race_ids": {D: [x.replace(D, "20261227") for x in card()]}}, {"race_ids": {}},
                {"race_ids": {D: card()[:23] + ["KM-JRA-NKY-20261226-R13"]}}, {"race_ids": []}, {"source": "  "}):
        _write(tmp_path, **bad)
        assert rc._d43_calendar(tmp_path) is None, bad
        assert rc._d43_calendar(tmp_path, with_slots=True) is None, bad


def test_registered_calendar_has_ids_for_12_26_and_12_27():
    cal = rc._d43_calendar(Path("."), with_slots=True)
    assert cal is not None and cal[1] == "20261227"
    for d in ("20261226", "20261227"):
        assert cal[0][d] == 24 and cal[2][d] == sorted(card(d))
