import json
from datetime import datetime, timedelta, timezone

from runtime.local_autopilot import run

NOW = datetime(2026, 12, 28, 8, 30, tzinfo=timezone(timedelta(hours=9)))


def _day(tmp_path, monkeypatch, races, last_day='2026-12-26'):
    monkeypatch.setattr(run, 'ROOT', tmp_path)
    from runtime.local_autopilot import auto_promote
    monkeypatch.setattr(auto_promote, 'load_state', lambda root: {'last_decision': {'day': last_day}})
    d = tmp_path / '2026-12-27'
    d.mkdir(exist_ok=True)
    q = {'race_date': '2026-12-27', 'discovered_at': '2026-12-27T00:00:00+09:00', 'timings': {}, 'races': races}
    (d / 'queue.json').write_text(json.dumps(q))


def _settled(**kw):
    return dict({'status': 'POSTRESULT_DIAGNOSTIC', 'editions': [{'edition': '朝版'}], 'settlement': {'effective_invest': 0},
                 'review': {'sha256': 'x'}}, **kw)


def test_pending_result_across_midnight_is_carried_over(tmp_path, monkeypatch):
    # 12/27 KNZ_10: result retry 6 of 8 due 00:46, left behind when the loop moved to 12/28
    _day(tmp_path, monkeypatch, {'KNZ_09': _settled(),
                                 'KNZ_10': {'status': 'PRESTART_PUSH_VERIFIED', 'editions': [{'edition': '朝版'}],
                                            'result_attempts': 6}})
    assert run.carryover_day(NOW) == '2026-12-27'


def test_exhausted_retries_and_daily_done_is_not_carried(tmp_path, monkeypatch):
    races = {'KNZ_09': _settled(), 'KNZ_10': {'status': 'RESULT_UNAVAILABLE', 'editions': [{'edition': '朝版'}],
                                              'result_attempts': 8},
             'KNZ_01': {'status': 'ABANDONED', 'editions': []}}
    _day(tmp_path, monkeypatch, races, last_day='2026-12-27')
    assert run.carryover_day(NOW) is None


def test_all_settled_but_daily_step_not_taken_is_carried(tmp_path, monkeypatch):
    _day(tmp_path, monkeypatch, {'KNZ_09': _settled(),
                                 'KNZ_10': {'status': 'RESULT_UNAVAILABLE', 'editions': [{'edition': '朝版'}]}})
    assert run.carryover_day(NOW) == '2026-12-27'


def test_newer_decision_is_never_overwritten(tmp_path, monkeypatch):
    _day(tmp_path, monkeypatch, {'KNZ_09': _settled()}, last_day='2026-12-28')
    assert run.carryover_day(NOW) is None


def test_settled_race_waiting_for_review_is_carried(tmp_path, monkeypatch):
    r = _settled()
    r.pop('review')
    _day(tmp_path, monkeypatch, {'KNZ_09': r}, last_day='2026-12-27')
    assert run.carryover_day(NOW) == '2026-12-27'
    r['review_attempts'] = 2
    _day(tmp_path, monkeypatch, {'KNZ_09': r}, last_day='2026-12-27')
    assert run.carryover_day(NOW) is None


def test_no_queue_yesterday(tmp_path, monkeypatch):
    monkeypatch.setattr(run, 'ROOT', tmp_path)
    assert run.carryover_day(NOW) is None
