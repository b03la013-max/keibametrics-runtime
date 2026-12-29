"""Drive n522 (Astra HQ3 LOCAL CP089 / L104, l104_reporting.patch): malformed records stop or skip only themselves.

- stat_rank: a duplicated field, a finisher missing from the field, or a long zero-padded number skips the race
  for training (never promotes the 4th finisher). Real data (CP089, 190 races): 0 targets change.
- combo-odds retry: kinds = null / unknown kinds / an empty or non-dict record never trigger another request.
- combo_timing: one malformed history is an ERROR row; the other races stay in the daily evidence report.
Evidence / challenger learning only: no ticket, mark, budget or deadline changes."""
from datetime import timedelta

from runtime.local_autopilot import combo_timing as ct
from runtime.local_autopilot import stat_rank as sr
from tests.test_local_drive_b10_n461 import NOW, race
from tests.test_local_drive_n516_combo_retry import stopped


def test_training_target_skips_inconsistent_fields():
    res = {'order': [3, 1, 2, 4]}
    assert sr._training_target([1, 2, 3, 4], res) == (set(), [3, 1, 2])
    assert sr._training_target([1, 2, 3, 3, 4], res) is None                 # duplicate in the field
    assert sr._training_target([1, 2, 4, 5], res) is None                    # winner 3 not in the field
    assert sr._training_target([1, 2, 4, 5], dict(res, non_starters=[3])) == ({3}, [1, 2, 4])
    assert sr._training_target(['1', 2, 3, 4], res) is None                  # field must be ints
    assert sr._training_target([1, 2, 3, 4], {'order': ['03', '1', '2', '4']}) == (set(), [3, 1, 2])
    assert sr._runner_no('0' * 40 + '7') == 7
    assert sr._runner_no('0' * 40 + '123') is None and sr._runner_no('000') is None


def due(co, **kw):
    from runtime.local_autopilot import run
    return run.combo_odds_due(race(6, combo_odds=co, **kw), NOW + timedelta(minutes=1))


def test_retry_needs_a_well_formed_empty_try(monkeypatch):
    monkeypatch.delenv('KM_LOCAL_COMBO_ODDS', raising=False)
    assert due(stopped('TICK_BUDGET', kinds={}))
    assert not due(dict(stopped('TICK_BUDGET'), kinds=None))
    assert not due(stopped('TICK_BUDGET', kinds={'wide': 'MISSING'}))
    assert not due(dict(stopped('TICK_BUDGET'), previous=None))
    assert not due({})
    assert not due([])


def test_daily_report_keeps_other_rows():
    from tests.test_local_drive_b10_combo_timing import race as tr
    bad = ct.race_row('X_01', tr(combo_odds={'kinds': {}, 'stopped': 'TICK_BUDGET', 'previous': 5}), None)
    assert bad['state'] == 'ERROR' and bad['tries'] is None
    nested = ct.race_row('X_02', tr(combo_odds={'kinds': {}, 'stopped': 'TICK_BUDGET', 'previous': [{'previous': []}]}), None)
    assert nested['state'] == 'ERROR'
    ok = ct.race_row('X_03', tr(combo_odds={'kinds': {}, 'stopped': 'TICK_BUDGET', 'previous': [{'kinds': {}}]}), None)
    assert ok['state'] == 'MISSING' and ok['tries'] == 2
    none = ct.race_row('X_04', tr(), None)
    assert none['state'] == 'NO_RECORD' and none['tries'] == 0
