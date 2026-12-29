"""Drive n516 (司令部22 12/28 指令, B10): 予算切れなどで何も取れなかった組合せオッズは次の tick で再試行（証拠のみ、最大3回）."""
import time

from tests.test_local_drive_b10_n461 import NOW, FakeClient, FakeReader, page, race


def stopped(why, kinds=None, **kw):
    co = {'started_at': NOW.isoformat(), 'finished_at': NOW.isoformat(), 'stopped': why,
          'kinds': kinds or {'sanrentan': 'MISSING', 'sanrenfuku': 'MISSING', 'umatan': 'MISSING'}}
    co.update(kw)
    return co


def test_retry_after_nothing_taken_for_a_tick_reason(monkeypatch):
    from runtime.local_autopilot import run
    monkeypatch.delenv('KM_LOCAL_COMBO_ODDS', raising=False)
    for why in ('TICK_BUDGET', 'CHECK10_SOON', 'BAN_CHECK10_SOON'):
        assert run.combo_odds_due(race(5, combo_odds=stopped(why)), NOW)


def test_no_retry_when_something_was_taken_or_the_stop_is_final(monkeypatch):
    from runtime.local_autopilot import run
    monkeypatch.delenv('KM_LOCAL_COMBO_ODDS', raising=False)
    part = {'sanrentan': 'OK', 'sanrenfuku': 'MISSING', 'umatan': 'MISSING'}
    assert not run.combo_odds_due(race(5, combo_odds=stopped('TICK_BUDGET', part)), NOW)
    for why in ('POST_WINDOW', 'ROBOTS_DISALLOWED', 'RECEIVED_AT_OR_AFTER_POST', 'RuntimeError:HTTP_403', None):
        assert not run.combo_odds_due(race(5, combo_odds=stopped(why)), NOW)
    assert not run.combo_odds_due(race(5, combo_odds=stopped('TICK_BUDGET', error='x')), NOW)
    assert not run.combo_odds_due(race(5, combo_odds={'started_at': 'x'}), NOW)          # running / interrupted
    assert not run.combo_odds_due(race(0.4, combo_odds=stopped('TICK_BUDGET')), NOW)     # at the post


def test_at_most_three_tries(monkeypatch):
    from runtime.local_autopilot import run
    monkeypatch.delenv('KM_LOCAL_COMBO_ODDS', raising=False)
    assert run.combo_odds_due(race(5, combo_odds=stopped('TICK_BUDGET', previous=[stopped('TICK_BUDGET')])), NOW)
    assert not run.combo_odds_due(
        race(5, combo_odds=stopped('TICK_BUDGET', previous=[stopped('TICK_BUDGET'), stopped('CHECK10_SOON')])), NOW)


def test_retry_keeps_the_earlier_try_and_the_race(tmp_path, monkeypatch):
    from runtime.local_autopilot import run
    monkeypatch.setattr(run, 'now_jst', lambda: NOW)
    r = race(5)
    run.combo_odds_job(FakeReader(FakeClient()), {'races': {'K': r}}, r, 'K', tmp_path, time.monotonic() - 400, 480)
    assert r['combo_odds']['stopped'] == 'TICK_BUDGET' and run.combo_odds_retry(r['combo_odds'])
    first = dict(r['combo_odds'])
    c = FakeClient({'sanrentan': page([('1-2-3', '30.0')]), 'sanrenfuku': page([('1-2-3', '5.0')]),
                    'umatan': page([('1-2', '4.0')])})
    run.combo_odds_job(FakeReader(c), {'races': {'K': r}}, r, 'K', tmp_path, time.monotonic(), 480)
    assert r['combo_odds']['kinds'] == {'sanrentan': 'OK', 'sanrenfuku': 'OK', 'umatan': 'OK'}
    assert r['combo_odds']['previous'] == [first] and not run.combo_odds_retry(r['combo_odds'])
