"""DRIVE41/42/43 nested record types, head spelling, finish disagreement and day-plan shape (Drive 精読 2026-12-22, n452〜n455).

Source: Astra HQ3_JRA_CP030 COMBINED.patch / J30_REPAIR / J30_SCHEDULE / J30_NOTE.md (synthetic cases on public main
ba5183f2 = #845): a FINAL whose final_prediction_package is a list stops the whole DRIVE41/42 forward count; the
added / control head compares str() so '02' never equals '2'; a finish_order [2,4,5] that contradicts top3 [3,2,5]
passes; a day plan with duplicate ids, wrongly shaped scope_exclusions, a counted race that the plan scope-excludes,
or the same race twice in the roster still looks complete. NON-PRODUCTION, record only: widths, controls, gates
and adoption / rollback rules unchanged."""
import importlib.util, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

_spec = importlib.util.spec_from_file_location("_d41t", Path(__file__).with_name("test_jra_drive41_w_width_head_floor.py"))
d41 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(d41)
_spec2 = importlib.util.spec_from_file_location("_d29t", Path(__file__).with_name("test_jra_drive41_43_cp029_schedule.py"))
d29 = importlib.util.module_from_spec(_spec2)
_spec2.loader.exec_module(d29)


NESTED = {  # on main ba5183f2 the first two stop the whole count (TypeError); the last two are counted silently
    "role_registry_str": ("runtime/final_artifacts", ["role_registry"], "x"),
    "role_registry_items": ("runtime/final_artifacts", ["role_registry"], [1, 2]),
    "finish_order_dict": ("runtime/results", ["official_result", "finish_order"], {"a": 1}),
    "finish_order_none": ("runtime/results", ["official_result", "finish_order"], [None, None, None]),
}


def test_nested_record_type_keeps_the_neighbours(tmp_path, monkeypatch):
    monkeypatch.setattr(rc, "_settle", d41._fake_settle)
    for name, (folder, path, value) in NESTED.items():
        root = tmp_path / name
        saved = {}
        d29._three(root, saved)
        rid = d41.RID % 2
        fp = root / folder / f"{rid}.json"
        body = json.loads(fp.read_text()); o = body
        for k in path[:-1]:
            o = o[k]
        o[path[-1]] = value
        fp.write_text(json.dumps(body))
        out = rc.evaluate_drive41_forward(root=root, saved_at=lambda p, s=saved: s.get(str(p)) or s.get(p))
        assert out["summary"]["comparable_races"] == 2, name  # races 1 and 3 still counted, race 2 never counted
        reasons = {x["race_id"]: x["reason"] for x in out["excluded"]}
        assert reasons.get(rid) in ("NESTED_RECORD_INVALID", "FINISH_ORDER_INVALID", "MARK_INVALID"), (name, reasons)


def test_head_match_ignores_number_spelling():
    plan = {"added": "2", "control_head": "3"}
    for win, added, control in (("02", True, False), (2, True, False), ("3", False, True), ("03", False, True)):
        row = rc._d41_heads({}, plan, {"finish_order": [win, "4", "5"]})
        assert (row["added_head_won"], row["control_head_won"]) == (added, control), win


def test_finish_order_that_contradicts_the_legal_orders_is_unresolved():
    final = {"static_prediction": {"ranking": ["1", "2", "3", "4", "5"]}}
    assert not rc._d41_finish_disagrees({"finish_order": [2, 4, 5]}, final)
    assert not rc._d41_finish_disagrees({"finish_order": ["02", 4, 5], "top3": [2, 4, 5]}, final)
    assert rc._d41_finish_disagrees({"finish_order": [2, 4, 5], "top3": [3, 2, 5]}, final)
    # dead heat: either legal order is accepted, never re-oriented
    dh = {"top3_orders": [[2, 4, 5], [4, 2, 5]]}
    assert not rc._d41_finish_disagrees({**dh, "finish_order": [4, 2, 5]}, final)
    assert rc._d41_finish_disagrees({**dh, "finish_order": [2, 5, 4]}, final)
    assert rc._d41_finish_disagrees({"finish_order": [2, 2, 5]}, final)
    assert rc._d41_finish_disagrees({"finish_order": [2, 4, 9]}, final)  # off the frozen field


def _plan(root, date, body):
    p = root / "runtime/jra_race_day_plan" / f"{date[:4]}-{date[4:6]}-{date[6:]}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(body))


def test_day_plan_shape_is_checked(tmp_path):
    d = "20261226"
    ids = [f"KM-JRA-NKY-{d}-R{i:02d}" for i in range(1, 4)]
    base = {"race_date": "2026-12-26", "management_race_ids": ids, "scope_exclusions": [{"race_id": ids[2]}]}
    _plan(tmp_path, d, base)
    assert rc._d43_day_plan(tmp_path, d) == (set(ids), {ids[2]})
    for bad in ({**base, "management_race_ids": ids + [ids[0]]},                       # duplicate id
                {**base, "management_race_ids": ids[:2] + ["KM-JRA-NKY-20261227-R03"]},  # another date
                {**base, "scope_exclusions": {"race_id": ids[2]}},                    # not a list
                {**base, "scope_exclusions": [ids[2]]},                               # not a record
                {**base, "scope_exclusions": [{"race_id": "KM-JRA-NKY-20261226-R09"}]},  # outside the plan
                {**base, "scope_exclusions": [{"race_id": ids[2]}, {"race_id": ids[2]}]},
                {**base, "plan_sha256": "0" * 64}):                                   # self hash does not match
        _plan(tmp_path, d, bad)
        assert rc._d43_day_plan(tmp_path, d) is None, bad


def test_schedule_conflicts_keep_the_date_unchecked(tmp_path):
    d = "20261226"
    ids = [f"KM-JRA-NKY-{d}-R{i:02d}" for i in range(1, 4)]
    _plan(tmp_path, d, {"race_date": "2026-12-26", "management_race_ids": ids, "scope_exclusions": [{"race_id": ids[2]}]})
    rows = [{"race_id": ids[0], "date": d, "diff": 0}, {"race_id": ids[1], "date": d, "diff": 0}]
    assert rc.drive43_schedule_check(list(rows), [], root=tmp_path)["dates_without_plan"] == []
    # a counted race that the plan scope-excludes
    s = rc.drive43_schedule_check(rows + [{"race_id": ids[2], "date": d, "diff": 0}], [], root=tmp_path)
    assert s["dates_without_plan"] == [d]
    # the same race counted and excluded
    s = rc.drive43_schedule_check(list(rows), [{"race_id": ids[0], "reason": "RESULT_UNRESOLVED"}], root=tmp_path)
    assert s["dates_without_plan"] == [d]
    # a row whose date field disagrees with its id
    s = rc.drive43_schedule_check([rows[0], {**rows[1], "date": "20261227"}], [], root=tmp_path)
    assert s["dates_without_plan"] == [d]


def test_saved_plans_from_1128_still_read():
    """Reference (known data): the stricter shape check still reads every saved day plan from 11/28 that read before."""
    root = Path(".")
    for p in sorted((root / "runtime/jra_race_day_plan").glob("????-??-??.json")):
        d = p.stem.replace("-", "")
        if d < "20261128":
            continue
        raw = json.loads(p.read_text())
        if isinstance(raw.get("management_race_ids"), list) and raw["management_race_ids"]:
            assert rc._d43_day_plan(root, d) is not None, p.name
