"""Drive n516 (12/28 大井3・4・5・7・8R): an ODDS job dropped by BUDGET_STOP after a late T-10 check is recorded."""
from datetime import timedelta

from tests.test_local_drive_b10_n461 import NOW, race


def test_dropped_job_is_recorded_and_retryable(monkeypatch):
    from runtime.local_autopilot import run
    monkeypatch.delenv('KM_LOCAL_COMBO_ODDS', raising=False)
    r = race(8)
    now = NOW + timedelta(seconds=30)
    assert run.combo_odds_not_started(r, 'OHI_03', 'TICK_BUDGET', now)
    co = r['combo_odds']
    assert co['not_started'] and co['kinds'] == {} and co['stopped'] == 'TICK_BUDGET'
    assert run.combo_odds_retry(co) and run.combo_odds_due(r, now + timedelta(seconds=60))
    # a second drop keeps the first in the history; the third try is the last
    assert run.combo_odds_not_started(r, 'OHI_03', 'TICK_BUDGET', now + timedelta(seconds=60))
    assert len(r['combo_odds']['previous']) == 1
    assert run.combo_odds_not_started(r, 'OHI_03', 'TICK_BUDGET', now + timedelta(seconds=90))
    assert len(r['combo_odds']['previous']) == 2 and not run.combo_odds_retry(r['combo_odds'])
    assert not run.combo_odds_not_started(r, 'OHI_03', 'TICK_BUDGET', now + timedelta(seconds=120))


def test_never_over_a_try_that_took_something_or_after_post(monkeypatch):
    from runtime.local_autopilot import run
    monkeypatch.delenv('KM_LOCAL_COMBO_ODDS', raising=False)
    done = {'started_at': NOW.isoformat(), 'finished_at': NOW.isoformat(), 'stopped': None,
            'kinds': {'sanrentan': 'OK', 'sanrenfuku': 'OK', 'umatan': 'OK'}}
    r = race(8, combo_odds=dict(done))
    assert not run.combo_odds_not_started(r, 'K', 'TICK_BUDGET', NOW + timedelta(seconds=30))
    assert r['combo_odds'] == done
    r = race(0.3)
    assert not run.combo_odds_not_started(r, 'K', 'TICK_BUDGET', NOW) and 'combo_odds' not in r
    r = race(8, check10={'started_at': 'x'})
    assert not run.combo_odds_not_started(r, 'K', 'TICK_BUDGET', NOW) and 'combo_odds' not in r


def test_disabled_switch_records_nothing(monkeypatch):
    from runtime.local_autopilot import run
    monkeypatch.setenv('KM_LOCAL_COMBO_ODDS', '0')
    r = race(8)
    assert not run.combo_odds_not_started(r, 'K', 'TICK_BUDGET', NOW + timedelta(seconds=30)) and 'combo_odds' not in r
