"""DRIVE43 judging at a dead heat: any permitted official order counts once (Drive 精読 2026-12-27, n489).

Source: Astra HQ3_JRA_CP044 FINDINGS.md P0 / J44Grade (historical: 2026-11-22 Tokyo R12, permitted orders
1-2-6 and 1-6-2). drive43_capture only looked at the one listed finish_order. NON-PRODUCTION, record only."""
import datetime as dt, sys
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

JST = dt.timezone(dt.timedelta(hours=9))
RANK = [str(i) for i in range(1, 10)]
OK = dt.datetime(2026, 12, 26, 10, 0, tzinfo=JST)


def _final():
    return {"race_id": "KM-JRA-HSN-20261226-R01", "sha256": "x", "scheduled_post_at": "2026-12-26T10:05:00+09:00",
            "static_prediction": {"ranking": RANK},
            "evidence_feature_compiler_attestation": {"runners": {r: {} for r in RANK}}}


def _off(fo, orders=None):
    o = {"captured_at": "2026-12-26T10:10:00+09:00", "finish_order": fo}
    if orders is not None:
        o["top3_orders"] = orders
    return o


def _paths_without(order):
    return [p for p in rc.drive43_paths(RANK) if p != tuple(order)]


def test_without_top3_orders_unchanged():
    paths = rc.drive43_paths(RANK)
    assert rc.drive43_capture(paths, [1, 2, 3]) == 1
    assert rc.drive43_capture(paths, [9, 8, 7]) == 0
    assert rc.drive43_capture(paths, [1, 2]) is None


def test_any_permitted_order_counts_once():
    paths = _paths_without(["1", "2", "3"])
    assert ("1", "3", "2") in paths
    assert rc.drive43_capture(paths, [1, 2, 3]) == 0
    assert rc.drive43_capture(paths, [1, 2, 3], [["1", "2", "3"], ["1", "3", "2"]]) == 1
    assert rc.drive43_capture(rc.drive43_paths(RANK), [1, 2, 3], [["1", "2", "3"], ["1", "3", "2"]]) == 1


def test_row_uses_official_orders_and_aliases():
    off = _off([1, 2, 3], [[1, 2, 3], ["01", "3", "2"]])
    assert rc._d43_legal_orders(off) == [["1", "2", "3"], ["1", "3", "2"]]
    assert rc._d43_row(_final(), off) is not None


def test_malformed_orders_never_widen():
    for bad in ("123", [["1", "2"]], [["1", "1", "2"]], [[True, "2", "3"]], [["1", "2", "19"]]):
        assert rc._d43_legal_orders(_off([1, 2, 3], bad)) == []


def test_forward_exclusion_for_bad_or_disagreeing_orders():
    f = _final()
    assert rc.drive43_forward_exclusion(f, _off([1, 2, 3]), OK) is None
    assert rc.drive43_forward_exclusion(f, _off([1, 2, 3], [["1", "2", "3"], ["1", "3", "2"]]), OK) is None
    assert rc.drive43_forward_exclusion(f, _off([1, 2, 3], [["1", "3", "2"]]), OK) == "FINISH_ORDER_INVALID"
    assert rc.drive43_forward_exclusion(f, _off([1, 2, 3], "123"), OK) == "FINISH_ORDER_INVALID"
    assert rc.drive43_forward_exclusion(f, _off([1, 2, 3], []), OK) == "FINISH_ORDER_INVALID"
