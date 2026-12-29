"""Owner 2026-12-07 decision 1: read the organizer's call-off notice before any send / recompute / retry."""
from datetime import datetime, timedelta, timezone

from runtime.local_autopilot import rakuten as rk
from runtime.local_autopilot import run

JST = timezone(timedelta(hours=9))
P = '2026120631291104'
NOTICE = ('<ul class="info"><li><a href="/news">【高知】【佐賀】12月6日(日)の高知競馬　第4競走以降、'
          '佐賀競馬　第4、第5競走の取り止めについて</a></li></ul>')


def _rows(prefix, called_from=None):
    return '<table>' + ''.join(
        f'<tr><td><a href="/race_card/list/RACEID/{prefix}{n:02d}">{n}R</a></td>'
        f'<td>{"レース中止" if called_from and n >= called_from else "&nbsp;"}</td></tr>' for n in range(1, 13)) + '</table>'


def test_row_result_column():
    hits = rk.parse_calloff(_rows(P, 4), P, '2026-12-06', '高知')
    assert sorted(hits) == list(range(4, 13))


def test_dated_notice_per_venue():
    assert set(range(4, 13)) <= set(rk.parse_calloff(NOTICE, P, '2026-12-06', '高知'))
    assert rk.parse_calloff(NOTICE, '2026120632301502', '2026-12-06', '佐賀') == {
        4: 'NOTICE:12月6日 佐賀 第4競走', 5: 'NOTICE:12月6日 佐賀 第5競走'}


def test_other_day_or_venue_or_plain_page_ignored():
    assert rk.parse_calloff(NOTICE, P, '2026-12-07', '高知') == {}
    assert rk.parse_calloff(NOTICE, '2026120624301502', '2026-12-06', '名古屋') == {}
    assert rk.parse_calloff(_rows(P), P, '2026-12-06', '高知') == {}
    # a horse-level 競走中止 inside a race card is not a call-off
    assert rk.parse_calloff('<table><tr><td>3</td><td>競走中止</td></tr></table>', P, '2026-12-06', '高知') == {}


def _q(now):
    races = {}
    for n in range(1, 13):
        post = (now + timedelta(minutes=30 * (n - 3))).isoformat()
        races[f'KOC_{n:02d}'] = {'venue_id': 'KOC', 'venue_name': '高知', 'race_no': n, 'rid': f'{P}{n:02d}',
                                 'post_current': post, 'status': 'PRESTART_PUSH_VERIFIED', 'editions': []}
    races['KOC_01']['settlement'] = {'payout': 0}
    return {'race_date': '2026-12-06', 'races': races, 'timings': {}}


class FakeReader:
    def __init__(self, html):
        self.html, self.calls = html, []

    def card_page(self, rid):
        self.calls.append(rid)
        return self.html


def test_probe_marks_prestart_races_only_and_rate_limits(monkeypatch):
    monkeypatch.setattr(run, 'log', lambda *a: None)
    now = datetime(2026, 12, 6, 16, 20, tzinfo=JST)
    q = _q(now)
    q['races']['KOC_02']['post_current'] = (now - timedelta(minutes=5)).isoformat()   # already started
    rd = FakeReader(_rows(P, 2))
    assert run.calloff_probe(rd, q, now)
    assert rd.calls == [P + '00']
    assert q['races']['KOC_02']['status'] != 'ABANDONED'      # past post: left to the result step
    assert all(q['races'][f'KOC_{n:02d}']['status'] == 'ABANDONED' for n in range(4, 13))
    assert q['races']['KOC_04']['abandoned']['source'] == 'RAKUTEN_RACE_LIST_PRESTART'
    assert not run.calloff_probe(rd, q, now + timedelta(minutes=5))   # within the interval: no request
    assert len(rd.calls) == 1


def test_probe_failure_never_blocks(monkeypatch):
    monkeypatch.setattr(run, 'log', lambda *a: None)
    now = datetime(2026, 12, 6, 16, 20, tzinfo=JST)
    q = _q(now)

    class Bad:
        def card_page(self, rid):
            raise rk.SourceStop('HTTP_503')
    assert run.calloff_probe(Bad(), q, now)
    assert not any(r['status'] == 'ABANDONED' for r in q['races'].values())


def test_card_pages_are_read_for_the_notice(monkeypatch):
    monkeypatch.setattr(run, 'log', lambda *a: None)
    monkeypatch.setattr(run, 'now_jst', lambda: datetime(2026, 12, 6, 16, 20, tzinfo=JST))
    q = _q(datetime(2026, 12, 6, 16, 20, tzinfo=JST))
    rd = run.CalloffReader(FakeReader('<html>card' + NOTICE + '</html>'), q)
    rd.card_page(P + '05')
    assert q['races']['KOC_05']['status'] == 'ABANDONED'
    assert q['races']['KOC_05']['abandoned']['source'] == 'RAKUTEN_PAGE_NOTICE'


# ---- P0 2026-12-27 金沢5R・10R: called off after the last pre-start probe
KP = '2026122722181704'


class _List:
    def __init__(self, called):
        self.called, self.reads = called, 0

    def card_page(self, rid):
        self.reads += 1
        return '<table>' + ''.join(f'<tr><td><a href="/race_card/list/RACEID/{KP}{n:02d}">{n}R</a></td>'
                                   f'<td>{"レース中止" if n in self.called else "結果"}</td></tr>' for n in range(1, 11)) + '</table>'


def _day(now):
    def r(n, **k):
        return dict({'venue_id': 'KNZ', 'venue_name': '金沢', 'race_no': n, 'rid': f'{KP}{n:02d}', 'status': 'PRESTART_PUSH_VERIFIED',
                     'post_current': (now + timedelta(minutes=(n - 7) * 30)).isoformat(), 'delivered_rev': f'KNZ_{n:02d}.r2',
                     'formal': {'delivery': {'url': 'x'}}}, **k)
    return {'race_date': '2026-12-27', 'timings': {}, 'races': {
        'KNZ_04': r(4, settlement={'order': [7, 8, 1]}, status='POSTRESULT_DIAGNOSTIC'), 'KNZ_05': r(5), 'KNZ_06': r(6), 'KNZ_10': r(10)}}


def test_called_off_after_the_start_is_closed_and_notified_once(monkeypatch):
    now = datetime(2026, 12, 27, 16, 0, tzinfo=JST)
    q, rd, sent = _day(now), _List({4, 5, 10}), []
    assert run.calloff_after_start(rd, q, 'KNZ_05', now) == ['KNZ_05']
    assert q['races']['KNZ_05']['abandoned']['refund'] == 'ALL'
    assert q['races']['KNZ_04']['status'] == 'POSTRESULT_DIAGNOSTIC'       # a settled race is never touched
    assert q['races']['KNZ_10']['status'] == 'PRESTART_PUSH_VERIFIED'      # not started: left to the pre-start probe
    monkeypatch.setenv('KM_LOCAL_DELIVERY_ISSUE', '720')
    monkeypatch.setattr(run, '_post_comment', lambda i, b: sent.append(b['body']))
    assert run.calloff_notice(q) == ['KNZ_05'] and run.calloff_notice(q) == []
    assert len(sent) == 1 and '金沢5R' in sent[0]


def test_late_result_is_not_a_calloff():
    now = datetime(2026, 12, 27, 16, 0, tzinfo=JST)
    q, rd = _day(now), _List(set())
    assert run.calloff_after_start(rd, q, 'KNZ_05', now) == [] and q['races']['KNZ_05']['status'] == 'PRESTART_PUSH_VERIFIED'
    assert run.calloff_after_start(rd, q, 'KNZ_06', now - timedelta(minutes=10)) == [] and rd.reads == 1   # too early: no request

    class Down:
        def card_page(self, rid):
            raise OSError('timeout')
    assert run.calloff_after_start(Down(), q, 'KNZ_05', now) == []
