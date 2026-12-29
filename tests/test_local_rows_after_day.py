"""Drive HQ3_LOCAL_CP032（2026-12-26 P0）：判定日より後のレースが判定の窓に混ざった数を記録する（記録のみ、判定は不変）。"""
from runtime.local_autopilot import auto_policy as ap
from runtime.local_autopilot import auto_promote
from test_local_auto_policy import _rows


def test_rows_after_day_counts_only_later_days():
    rows = [{'day': '2026-12-25'}, {'day': '2026-12-26'}, {'day': '2026-12-27'}, {}]
    assert auto_promote.rows_after_day(rows, '2026-12-25') == 2
    assert auto_promote.rows_after_day(rows, '2026-12-27') == 0


def test_budget_decision_records_rows_after_day_without_changing_action(tmp_path):
    rows = _rows(120)
    rec = ap.decide_budget(tmp_path, '2026-12-28', rows)
    assert rec['action'] == 'ADOPT'
    assert all(v['rows_after_day'] == 0 for v in rec['evaluated'].values())
    (tmp_path / 'b').mkdir()
    rec2 = ap.decide_budget(tmp_path / 'b', '2026-12-10', rows)          # replay with later days in the window
    assert rec2['action'] == 'ADOPT'                                       # the rule still counts them (unchanged)
    assert rec2['evaluated']['B2_GAP_HALF']['rows_after_day'] > 0
