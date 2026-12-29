"""Drive HQ3_BAN_CP048 FG5（2026-12-28 帯広5R）：直前見直し後の証拠用オッズ取得（約116秒）が data ブランチ公開の前に入り、
修正版の公開が締切を越えたかを反省会で数える（review.check10_publish_lag、証拠のみ）。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import review  # noqa: E402

POST = '2026-12-28T15:55:00+09:00'     # 締切 15:50:00


def race(dec='REVISION_2', fin='2026-12-28T15:48:08.693+09:00'):
    return {'post': POST, 'check10': {'decision': dec, 'started_at': '2026-12-28T15:47:50+09:00', 'finished_at': fin}}


def odds(r1, r2):
    return {'post': POST, 'fetched_at': r2,
            'audit': {'sanrenfuku': {'requested_at': '2026-12-28T15:48:08.7+09:00', 'received_at': r1},
                      'sanrentan': {'requested_at': r1, 'received_at': r2}}}


def test_cp048_race5_blocked_past_cutoff():
    x = review.check10_publish_lag(race(), odds('2026-12-28T15:49:04.270+09:00', '2026-12-28T15:50:05.163+09:00'))
    assert x['status'] == 'REV2_PUBLISH_BLOCKED'
    assert x['margin_after_check10_s'] == 111.307 and x['left_after_odds_s'] == -5.163


def test_in_time_race1_shape():
    r = race(fin='2026-12-28T15:46:25.329+09:00')
    r['check10']['started_at'] = '2026-12-28T15:46:10+09:00'
    o = odds('2026-12-28T15:47:20+09:00', '2026-12-28T15:48:22.207+09:00')
    o['audit']['sanrenfuku']['requested_at'] = '2026-12-28T15:46:26+09:00'
    x = review.check10_publish_lag(r, o)
    assert x['status'] == 'REV2_IN_TIME' and x['left_after_odds_s'] == 97.793


def test_other_states_kept_apart():
    assert review.check10_publish_lag(race(dec='KEEP (変化なし)'), None) == {'status': 'NO_REVISION'}
    assert review.check10_publish_lag(race(dec='MISSED_WINDOW (直前見直しの時間帯に実行が無かった。Rev1 が有効)'), None) \
        == {'status': 'CHECK10_MISSED'}
    assert review.check10_publish_lag(race(dec='REVISION_2_PAPER (BAN-MG)'), None)['status'] == 'REV2_NO_ODDS'
    assert review.check10_publish_lag({'post': POST}, None) is None


def test_unreadable_times_hold():
    assert review.check10_publish_lag(race(fin='2026-12-28T15:48:08'), None) is None          # 時差なし
    assert review.check10_publish_lag(race(fin='bad'), None) is None
    old = {'post': POST, 'fetched_at': '2026-12-28T15:49:30+09:00'}                         # 旧形式は保存時刻で判定
    assert review.check10_publish_lag(race(), old)['status'] == 'REV2_IN_TIME'


def test_summary_counts():
    revs = [{'check10_publish': {'status': 'REV2_PUBLISH_BLOCKED'}}, {'check10_publish': {'status': 'NO_REVISION'}},
            {'check10_publish': {'status': 'NO_REVISION'}}, {'check10_publish': None}, {}]
    assert review.check10_publish_lag_summary(revs) == {'REV2_PUBLISH_BLOCKED': 1, 'NO_REVISION': 2}


def test_incomplete_and_late_receipts():
    a = odds('2026-12-28T15:49:04+09:00', '2026-12-28T15:49:59+09:00')
    a['fetched_at'] = '2026-12-28T15:50:00+09:00'
    r = review.check10_publish_lag(race(), a)
    assert r['status'] == 'REV2_PUBLISH_BLOCKED'
    assert r['left_after_odds_s'] == 1 and r['left_after_fetch_s'] == 0
    assert not r['publish_verified']
    del a['audit']['sanrentan']['received_at']
    assert review.check10_publish_lag(race(), a) is None
    assert review.check10_publish_lag(race(), {'audit': []}) is None
    assert review.check10_publish_lag({'check10': 'bad'}, a) is None
