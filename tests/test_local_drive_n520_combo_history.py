"""Drive n520 (Astra HQ3 LOCAL CP084): the combination-odds retry reads the whole history (evidence only)."""
from datetime import timedelta

from tests.test_local_drive_b10_n461 import NOW, race
from tests.test_local_drive_n516_combo_retry import stopped


def due(co, now=NOW + timedelta(minutes=1), **kw):
    from runtime.local_autopilot import run
    return run.combo_odds_due(race(6, combo_odds=co, **kw), now)


def t(m):
    return (NOW + timedelta(seconds=m)).isoformat()


def test_empty_stop_before_first_request_still_retries(monkeypatch):
    monkeypatch.delenv('KM_LOCAL_COMBO_ODDS', raising=False)
    assert due(stopped('TICK_BUDGET', kinds={}))           # stopped before any kind: kinds == {}
    assert due({'started_at': t(1), 'finished_at': t(2), 'stopped': 'TICK_BUDGET'})   # kinds absent


def test_broken_or_successful_history_never_retries(monkeypatch):
    monkeypatch.delenv('KM_LOCAL_COMBO_ODDS', raising=False)
    ok = {'sanrentan': 'OK', 'sanrenfuku': 'MISSING', 'umatan': 'MISSING'}
    assert not due(stopped('TICK_BUDGET', previous='xx'))                       # len('xx') used to count tries
    assert not due(stopped('TICK_BUDGET', previous={'a': 1}))
    assert not due(stopped('TICK_BUDGET', previous=['x']))
    assert not due(stopped('TICK_BUDGET', previous=[stopped('TICK_BUDGET', kinds=ok)]))   # earlier try took one
    assert not due(stopped('TICK_BUDGET', previous=[stopped('POST_WINDOW')]))
    assert not due(stopped('TICK_BUDGET', previous=[stopped('TICK_BUDGET', error='x')]))
    assert not due(stopped('TICK_BUDGET', previous=[stopped('TICK_BUDGET', previous=[])]))   # nested history
    assert not due(stopped('TICK_BUDGET', kinds=['MISSING']))


def test_times_must_run_forward_from_check10(monkeypatch):
    monkeypatch.delenv('KM_LOCAL_COMBO_ODDS', raising=False)
    first = {'started_at': t(1), 'finished_at': t(5), 'stopped': 'TICK_BUDGET', 'kinds': {}}
    assert due({'started_at': t(10), 'finished_at': t(20), 'stopped': 'TICK_BUDGET', 'kinds': {}, 'previous': [first]})
    # reversed order
    assert not due({'started_at': t(3), 'finished_at': t(20), 'stopped': 'TICK_BUDGET', 'kinds': {}, 'previous': [first]})
    # a try finished in the future
    assert not due({'started_at': t(10), 'finished_at': t(600), 'stopped': 'TICK_BUDGET', 'kinds': {}})
    # a try started before the T-10 check finished
    assert not due({'started_at': t(-5), 'finished_at': t(2), 'stopped': 'TICK_BUDGET', 'kinds': {}})
    # an old record without a start time
    assert not due({'finished_at': t(2), 'stopped': 'TICK_BUDGET', 'kinds': {}})


def test_still_at_most_three_tries(monkeypatch):
    monkeypatch.delenv('KM_LOCAL_COMBO_ODDS', raising=False)
    p = [{'started_at': t(1), 'finished_at': t(2), 'stopped': 'TICK_BUDGET', 'kinds': {}},
         {'started_at': t(3), 'finished_at': t(4), 'stopped': 'CHECK10_SOON', 'kinds': {}}]
    assert due({'started_at': t(5), 'finished_at': t(6), 'stopped': 'TICK_BUDGET', 'kinds': {}, 'previous': p[:1]})
    assert not due({'started_at': t(5), 'finished_at': t(6), 'stopped': 'TICK_BUDGET', 'kinds': {}, 'previous': p})
