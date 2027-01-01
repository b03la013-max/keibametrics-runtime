"""P0 2027-01-01: daily_summary said complete with 35 of 36 races."""
import json

from runtime.local_autopilot import review as rv, run


def _q(**last):
    done = {'settlement': {'order': [1, 2, 3]}, 'status': 'POSTRESULT_DIAGNOSTIC', 'review': {'sha256': 'x'}}
    return {'timings': {}, 'races': {'KOC_11': dict(done), 'KOC_12': last}}


def test_settled_but_not_reviewed_is_not_complete():
    q = _q(settlement={'order': [5, 10, 9]}, status='POSTRESULT_DIAGNOSTIC')
    assert rv.open_races(q) == {'unsettled': [], 'not_reviewed': ['KOC_12']}
    assert run.last_reviews_pending(q)


def test_called_off_and_unavailable_close_the_day():
    for s in ('ABANDONED', 'RESULT_UNAVAILABLE', 'MISSED_DEADLINE'):
        assert not any(rv.open_races(_q(status=s)).values()) and not run.last_reviews_pending(_q(status=s))


def test_a_running_day_and_an_exhausted_review_do_not_hold_the_refresh():
    assert rv.open_races(_q(status='PRESTART_PUSH_VERIFIED'))['unsettled'] == ['KOC_12']
    assert not run.last_reviews_pending(_q(status='PRESTART_PUSH_VERIFIED'))
    q = _q(settlement={'order': [5, 10, 9]}, status='POSTRESULT_DIAGNOSTIC', review_attempts=2)
    assert not run.last_reviews_pending(q)                       # never waits for ever
    assert rv.open_races(q)['not_reviewed'] == ['KOC_12']        # but the summary still says so


def test_write_daily_reports_the_missing_review(tmp_path, monkeypatch):
    (tmp_path / 'review').mkdir()
    (tmp_path / 'review' / 'KOC_11.review.json').write_text('{}')
    monkeypatch.setattr(rv, '_aggregate', lambda x: {'races': len(x)})
    monkeypatch.setattr(rv, '_audit', lambda d, q: {})
    monkeypatch.setattr(rv, '_summary_md', lambda title, s: title)
    rv.write_daily(tmp_path, _q(settlement={'order': [5]}, status='POSTRESULT_DIAGNOSTIC'))
    s = json.loads((tmp_path / 'review' / 'daily_summary.json').read_text())
    assert s['complete_day'] is False and s['review_coverage']['missing_reviews'] == ['KOC_12'] and s['races'] == 1
    assert '途中' in (tmp_path / 'review' / 'daily_summary.md').read_text()


def test_a_called_off_race_does_not_keep_the_summary_open(tmp_path, monkeypatch):
    (tmp_path / 'review').mkdir()
    (tmp_path / 'review' / 'KOC_11.review.json').write_text('{}')
    monkeypatch.setattr(rv, '_aggregate', lambda x: {'races': len(x)})
    monkeypatch.setattr(rv, '_audit', lambda d, q: {})
    monkeypatch.setattr(rv, '_summary_md', lambda title, s: title)
    assert rv.write_daily(tmp_path, _q(status='ABANDONED'))['complete_day'] is True
