"""Drive HQ3 LOCAL CP046 (n498) / CP049 (n499): record-only display additions.

n498 formal_eval.measurement_scope: signed summaries vs. races that actually entered LIVE_R54 settlement.
n499 delivery_ledger.result_watch: results recorded / unconfirmed / retry stopped / retry scheduled on the next day.
Neither changes tickets, scores, delivery or retry decisions.
"""
from datetime import datetime, timedelta, timezone

from runtime.local_autopilot import delivery_ledger as dl, formal_eval as fe

JST = timezone(timedelta(hours=9))


def _race(post, status, **kw):
    r = {'venue_name': '金沢', 'race_no': 1, 'post_current': post, 'status': status, 'editions': []}
    r.update(kw)
    return r


def _q():
    return {'race_date': '2026-12-27', 'races': {
        'KNZ_04': _race('2026-12-27T15:00:00+09:00', 'SETTLED', settlement={'order': [3, 1, 2]},
                        formal_settlement={'result_receipt_verified': True}),
        'KNZ_05': _race('2026-12-27T15:30:00+09:00', 'RESULT_UNAVAILABLE'),
        'KNZ_10': _race('2026-12-27T18:00:00+09:00', 'PRESTART_PUSH_VERIFIED',
                        result_next_at='2026-12-28T00:46:27.506391+09:00'),
        'KNZ_11': _race('2026-12-27T23:50:00+09:00', 'PRESTART_PUSH_VERIFIED'),
        'KNZ_01': _race('2026-12-27T11:00:00+09:00', 'ABANDONED'),
    }}


def test_result_watch_separates_results_stops_and_next_day():
    w = dl._observe_outcomes(_q(), datetime(2026, 12, 27, 23, 19, 39, tzinfo=JST))
    assert w['reported_results'] == ['KNZ_04'] and w['receipt_flag'] == ['KNZ_04']
    assert w['stop'] == ['KNZ_05'] and set(w['no_result']) == {'KNZ_05', 'KNZ_10'}
    assert w['next_day'] == [{'race': 'KNZ_10', 'card_day': '2026-12-27',
                              'next_at': '2026-12-28T00:46:27.506391+09:00', 'elapsed': False}]
    assert w['not_posted'] == ['KNZ_11'] and w['called_off'] == ['KNZ_01']
    txt = dl._outcomes_text(w)
    assert '日付をまたぐ再照会予定 KNZ_10 2026-12-28 00:46:27 JST' in txt and '取得終了 KNZ_05' in txt


def test_result_watch_never_breaks_build(tmp_path):
    q = _q()
    s = dl.build(q, tmp_path, datetime(2026, 12, 27, 23, 19, 39, tzinfo=JST))['summary']
    assert s['result_watch']['stop'] == ['KNZ_05']
    # a naive clock is refused by the observer; the ledger keeps working and shows "no extra record"
    assert dl._observe_outcomes_safe(q, datetime(2026, 12, 27, 23, 0)) is None
    assert dl._outcomes_text(None) == '結果照合の追加記録なし'


def test_result_watch_bad_clock_is_flagged_not_guessed():
    q = {'race_date': '2026-12-27', 'races': {
        'A': _race('2026-12-27 15:00', 'PRESTART_PUSH_VERIFIED'),              # no offset → uncertain
        'B': _race('2026-12-27T15:00:00+09:00', 'PRESTART_PUSH_VERIFIED', result_next_at='bad'),
    }}
    w = dl._observe_outcomes(q, datetime(2026, 12, 27, 23, 0, tzinfo=JST))
    assert w['uncertain'] == ['A'] and w['check_time'] == ['B'] and w['next_day'] == []


def _row(mode, revision=1, rev1=None, krs=None):
    return {'cap': {'mode': mode}, 'revision': revision, 'check10_vs_rev1': rev1,
            'krs': krs or {'winner_rank_static': 3, 'winner_rank_krs_ssr_w': 2,
                           'top3_capture_static': 1, 'top3_capture_krs_ssr_t3': 0}}


def test_measurement_scope_counts_only_settled_live():
    rows = [_row('LIVE_R54', rev1={'x': 1}), _row('LIVE_R54'), _row('REPLAY_CAP_ONLY'),
            _row('LIVE_R54', krs={'winner_rank_static': None})]
    labels = [('R54', 'B', 60), ('R54', 'B', 60), ('R54', '', 30), ('C33', '', 40)]
    sc = fe._measurement_scope(zip(rows, labels))
    assert sc['settled_live'] == [['R54', 'B', 60, 2], ['C33', '', 40, 1]]
    assert sc['shadow_compared'] == 1
    assert sc['krs_opposite'] == 3 and sc['krs_direction_unscored'] == 1 and sc['krs_same_nonzero'] == 0


def test_measurement_scope_error_is_recorded_not_raised():
    assert fe._measurement_scope_safe([{'cap': None}], [('R54', '', 1)]) == {'error': 'TypeError'}
    assert fe._method_text([('R54', 'B', 60, 2), ('C33', '', 40, 1)]) == 'R54→B 60点×2R・C33 40点×1R'
