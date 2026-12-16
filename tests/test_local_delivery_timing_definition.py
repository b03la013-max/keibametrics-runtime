"""ChatGPT 司令部20 12/16 夜間独立監査 P0: Check10 / 送信の時刻の余裕を一つの定義で台帳に書く（証拠のみ）。"""
from datetime import datetime, timedelta, timezone

from runtime.local_autopilot import delivery_ledger as dl

JST = timezone(timedelta(hours=9))


def _q():
    def race(post, chk, sent, fsent):
        return {'venue_name': '水沢', 'race_no': 1, 'post_current': post, 'status': 'SETTLED',
                'source_fetched_at': '2026-12-15T10:00:00+09:00', 'delivered_rev': 'x', 'delivery_attempts': 1,
                'check10': {'checked_at': chk, 'material': False, 'decision': 'KEEP'},
                'editions': [{'rev': 'x', 'frozen_at': '2026-12-15T10:00:00+09:00',
                              'delivery': {'COMMITTED': sent, 'PUSH_VERIFIED': sent, 'USER_DELIVERY_SENT': sent,
                                           'DELIVERY_READBACK_VERIFIED': True}}],
                'formal': {'status': 'SIGNED_FINAL', 'final_verified_remote': True,
                           'delivery': {'USER_DELIVERY_SENT': fsent, 'READBACK_VERIFIED': True}}}
    return {'race_date': '2026-12-15', 'races': {
        'MIZ_01': race('2026-12-15T15:00:00+09:00', '2026-12-15T14:50:02+09:00',
                       '2026-12-15T14:00:00+09:00', '2026-12-15T14:52:29+09:00'),
        'MIZ_02': race('2026-12-15T15:30:00+09:00', '2026-12-15T15:24:31.68+09:00',
                       '2026-12-15T14:30:00+09:00', '2026-12-15T15:20:00+09:00'),
        'MIZ_03': race('2026-12-15T16:00:00+09:00', '2026-12-15T15:51:06.18+09:00',
                       '2026-12-15T15:10:00+09:00', '2026-12-15T15:50:00+09:00')}}


def test_check10_minutes_before_post_uses_post_current():
    L = dl.build(_q(), '/nonexistent', datetime(2026, 12, 15, 20, 0, tzinfo=JST))
    r = {x['race']: x for x in L['races']}
    assert r['MIZ_01']['check10']['minutes_before_post'] == 9.967
    assert r['MIZ_01']['check10']['decision'] == 'KEEP'
    d = L['summary']['check10']['minutes_before_post']
    assert d == {'n': 3, 'min': 5.472, 'median': 8.897, 'max': 9.967}


def test_submit_margins_to_cutoff_and_definitions():
    L = dl.build(_q(), '/nonexistent', datetime(2026, 12, 15, 20, 0, tzinfo=JST), cutoff_min=3)
    r = {x['race']: x for x in L['races']}
    assert r['MIZ_01']['margins']['formal'] == {'minutes_before_cutoff': 4.517, 'minutes_before_post': 7.517}
    t = L['summary']['timing']
    assert t['formal_minutes_before_cutoff']['min'] == 4.517
    assert t['paper_minutes_before_cutoff']['min'] == 47.0
    assert 'post_current' in t['definitions']['check10_minutes_before_post']
    text = dl.md(L)
    assert '10分前チェックの発走前 5.472／8.897／9.967分（3R）' in text


def test_missing_check10_is_none_not_zero():
    q = _q()
    del q['races']['MIZ_02']['check10']
    L = dl.build(q, '/nonexistent', datetime(2026, 12, 15, 20, 0, tzinfo=JST))
    assert L['summary']['check10']['minutes_before_post']['n'] == 2
