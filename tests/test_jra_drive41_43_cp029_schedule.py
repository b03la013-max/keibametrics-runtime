"""DRIVE41/42 malformed pre_result / FINAL / result and DRIVE43 day-plan roster check (Drive 精読 2026-12-22, n448/n449).

Source: Astra HQ3_JRA_CP029 D41_42.patch / J29_COMPLETE.json / CLAUDE_HANDOFF.md (synthetic cases on public main
24055d90): one incomplete file in the middle of three DRIVE41/42 races stopped the whole forward count (14 of 28
mutations per path); a DRIVE43 race dropped from both the counted rows and the exclusions was invisible to the
date-only closure. NON-PRODUCTION, record only: widths, controls, gates and adoption / rollback rules unchanged."""
import importlib.util, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

_spec = importlib.util.spec_from_file_location("_d41t", Path(__file__).with_name("test_jra_drive41_w_width_head_floor.py"))
d41 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(d41)


def _three(tmp_path, saved):
    import datetime as dt
    for i in (1, 2, 3):
        f = d41._race(tmp_path, i, d41.OK)
        body = {"race_id": d41.RID % i, "final_sha256": f["sha256"], "scheduled_post_at": "2026-12-26T10:00:00+09:00",
                "frozen_at": "2026-12-26T00:50:00+00:00",
                "arms": {a: {"tickets": rc.drive41_tickets(f, control=a != d41.ARMS[0])} for a in d41.ARMS}}
        p = d41._write(tmp_path, f"{rc.FWD}/{d41.RID % i}/pre_result.json", body)
        saved[p] = dt.datetime.fromisoformat("2026-12-26T00:55:00+00:00")


MUTANTS = {
    "pre_bytes": ("pre", b"\xff\xfe{"), "pre_json": ("pre", b'{"race_id": '), "pre_list": ("pre", b"[1, 2]"),
    "pre_arm_list": ("pre_arm", None),
    "final_bytes": ("final", b"\xff\xfe{"), "final_list": ("final", b"[1]"),
    "result_json": ("result", b"{"), "result_list": ("result", b"[]"), "result_settlement_list": ("result_field", None),
}


def test_one_bad_file_keeps_the_neighbours(tmp_path, monkeypatch):
    monkeypatch.setattr(rc, "_settle", d41._fake_settle)
    for name, (kind, data) in MUTANTS.items():
        root = tmp_path / name
        saved = {}
        _three(root, saved)
        rid = d41.RID % 2
        pre_p = root / rc.FWD / rid / "pre_result.json"
        if kind == "pre":
            pre_p.write_bytes(data)
        elif kind == "pre_arm":
            body = json.loads(pre_p.read_text()); body["arms"][d41.ARMS[0]] = [1]; pre_p.write_text(json.dumps(body))
        elif kind == "final":
            (root / "runtime/final_artifacts" / f"{rid}.json").write_bytes(data)
        elif kind == "result":
            (root / "runtime/results" / f"{rid}.json").write_bytes(data)
        else:
            rp = root / "runtime/results" / f"{rid}.json"
            body = json.loads(rp.read_text()); body["settlement"] = []; rp.write_text(json.dumps(body))
        out = rc.evaluate_drive41_forward(root=root, saved_at=lambda p, s=saved: s.get(str(p)) or s.get(p))
        assert out["summary"]["comparable_races"] == 2, name  # races 1 and 3 still counted
        reasons = {x["race_id"]: x["reason"] for x in out["excluded"]}
        assert rid in reasons and reasons[rid].endswith("_INVALID"), (name, reasons)


def test_unfired_arm_is_still_a_normal_skip(tmp_path, monkeypatch):
    monkeypatch.setattr(rc, "_settle", d41._fake_settle)
    saved = {}
    _three(tmp_path, saved)
    p = tmp_path / rc.FWD / (d41.RID % 2) / "pre_result.json"
    body = json.loads(p.read_text()); body["arms"][d41.ARMS[1]] = None; p.write_text(json.dumps(body))
    out = rc.evaluate_drive41_forward(root=tmp_path, saved_at=lambda q: saved.get(str(q)) or saved.get(q))
    assert out["summary"]["both_arms_fired_races"] == 2 and not out["excluded"]


def _plan(root, date, ids, scope=()):
    p = root / "runtime/jra_race_day_plan" / f"{date[:4]}-{date[4:6]}-{date[6:]}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"race_date": f"{date[:4]}-{date[4:6]}-{date[6:]}", "management_race_ids": ids,
                             "scope_exclusions": [{"race_id": r} for r in scope]}))


def test_schedule_accounts_for_every_planned_race(tmp_path):
    d = "20261226"
    ids = [f"KM-JRA-NKY-{d}-R{i:02d}" for i in range(1, 6)]
    _plan(tmp_path, d, ids, scope=[ids[3]])
    (tmp_path / "runtime/exact_gaps").mkdir(parents=True)
    # a real-shaped gap record (an empty "{}" no longer counts, CP035 n472)
    (tmp_path / "runtime/exact_gaps" / f"{ids[2]}-LIVE-R1.json").write_text(
        json.dumps({"race_id": ids[2], "family_id": "JRA", "first_blocked_stage": "SOURCE_ACQUISITION"}))
    rows = [{"race_id": ids[0], "date": d, "diff": 0}]
    excluded = [{"race_id": ids[1], "reason": "RESULT_UNRESOLVED"}]
    s = rc.drive43_schedule_check(rows, excluded, root=tmp_path)
    got = {x["race_id"]: x["reason"] for x in excluded}
    assert got[ids[2]] == "SOURCE_GAP_NO_FINAL" and got[ids[3]] == "SCHEDULE_SCOPE_EXCLUDED"
    assert got[ids[4]] == "SCHEDULED_FINAL_MISSING" and s["scheduled_final_missing"] == [ids[4]]
    assert s["dates_without_plan"] == [] and s["not_in_plan"] == []


def _rows(days, per_day):
    import datetime as dt
    out = []
    for k in range(days):
        ds = (dt.date(2027, 1, 1) + dt.timedelta(days=k)).strftime("%Y%m%d")
        out += [{"race_id": f"KM-JRA-NAK-{ds}-R{i + 1:02d}", "date": ds, "diff": 1 if (i == 0 and k < 6) else 0}
                for i in range(per_day)]
    return out


def test_gate_report_holds_on_missing_or_unlisted_and_passes_when_complete():
    rows = _rows(90, 36)
    gd = rows[-1]["date"]
    ok = {"checked_dates": 90, "dates_without_plan": [], "not_in_plan": [], "scheduled_final_missing": []}
    base = rc.drive43_gate_report(rows, [], n_boot=50, closed_through=gd)["summary"]["verdict"]
    assert base != "HOLD"
    assert rc.drive43_gate_report(rows, [], n_boot=50, closed_through=gd, schedule=ok)["summary"]["verdict"] == base
    # the last race of the gate day was never saved and is not on any list: unresolved -> HOLD
    miss = [{"race_id": f"KM-JRA-NAK-{gd}-R37", "reason": "SCHEDULED_FINAL_MISSING"}]
    assert rc.drive43_gate_report(rows, miss, n_boot=50, closed_through=gd, schedule=ok)["summary"]["verdict"] == "HOLD"
    gap = [{"race_id": f"KM-JRA-NAK-{gd}-R37", "reason": "SOURCE_GAP_NO_FINAL"}]
    assert rc.drive43_gate_report(rows, gap, n_boot=50, closed_through=gd, schedule=ok)["summary"]["verdict"] == base
    for bad in ({**ok, "dates_without_plan": [rows[0]["date"]]}, {**ok, "not_in_plan": [rows[5]["race_id"]]}):
        assert rc.drive43_gate_report(rows, [], n_boot=50, closed_through=gd, schedule=bad)["summary"]["verdict"] == "HOLD"
    # a missing plan after the gate date does not reopen the fixed verdict
    late = {**ok, "dates_without_plan": ["20280101"]}
    assert rc.drive43_gate_report(rows, [], n_boot=50, closed_through=gd, schedule=late)["summary"]["verdict"] == base


def test_known_saved_days_are_fully_accounted():
    """Reference (known results, not evidence): since runtime/exact_gaps records every pre-post failure
    (2026-11-28 on), every race of the saved day plans is counted, scope-excluded or a recorded source gap.
    Earlier plans (11/01: 3, 11/07: 1, 11/08: 2, 11/21: 6, 11/23: 2 races) predate the gap records and would be
    SCHEDULED_FINAL_MISSING; DRIVE43 starts 12/26, so they never enter its roster."""
    root = Path(".")
    for p in sorted((root / "runtime/jra_race_day_plan").glob("????-??-??.json")):
        d = p.stem.replace("-", "")
        if d < "20261128":
            continue
        got = rc._d43_day_plan(root, d)
        if got is None:
            continue
        ids, scope = got
        finals = {q.stem for q in (root / "runtime/final_artifacts").glob(f"KM-JRA-*-{d}-R*.json")}
        for rid in ids - finals - scope:
            assert list((root / "runtime/exact_gaps").glob(f"{rid}-*.json")), rid
