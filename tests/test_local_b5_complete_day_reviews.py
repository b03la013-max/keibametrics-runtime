"""2027-01-01 反省（司令部22 P0-1）：高知12R の結果 receipt はあるが個別 review が未生成のまま、
daily_summary が 35/36R・complete_day=true・旧 PFS で出ていた。精算済みの全Rに review が揃うまで完了としない。"""
import json

from runtime.local_autopilot import review


def _day(tmp, reviewed):
    d = tmp / '2027-01-01'
    (d / 'review').mkdir(parents=True)
    for k in reviewed:
        (d / 'review' / f'{k}.review.json').write_text(json.dumps({'key': k}))
    q = {'races': {k: {'settlement': {'payout': 0}} for k in ('KOC_11', 'KOC_12')}}
    return d, q


def _patch(monkeypatch):
    monkeypatch.setattr(review, '_aggregate', lambda rs: {'races': len(rs), 'all_local': {'paper_pfs': 0, 'formal_pfs': 0}})
    monkeypatch.setattr(review, '_audit', lambda d, q: {})
    monkeypatch.setattr(review, '_summary_md', lambda title, s: title)


def test_missing_last_review_is_not_complete(tmp_path, monkeypatch):
    _patch(monkeypatch)
    d, q = _day(tmp_path, ['KOC_11'])
    s = review.write_daily(d, q)
    assert s['complete_day'] is False
    assert s['review_coverage'] == {'settled': 2, 'reviewed': 1, 'missing_reviews': ['KOC_12'], 'queue_terminal': True}
    assert '（途中）' in (d / 'review' / 'daily_summary.md').read_text()


def test_all_reviews_present_is_complete(tmp_path, monkeypatch):
    _patch(monkeypatch)
    d, q = _day(tmp_path, ['KOC_11', 'KOC_12'])
    s = review.write_daily(d, q)
    assert s['complete_day'] is True and s['review_coverage']['missing_reviews'] == []
