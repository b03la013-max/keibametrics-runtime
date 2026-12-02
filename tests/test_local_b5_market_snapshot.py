import json

from runtime.local_autopilot import market_snapshot as ms


def test_as_of_parse_found_previous_day_and_not_guessed():
    f = '2026-12-02T14:05:30+09:00'
    assert ms.parse_as_of('<p>13時58分現在</p>', f) == ('2026-12-02T13:58:00+09:00', 'FOUND')
    assert ms.parse_as_of('<span>13:58 現在</span>', f)[1] == 'FOUND'
    assert ms.parse_as_of('<p>オッズ</p>', f) == (None, 'NOT_FOUND')
    assert ms.parse_as_of('13:58現在 14:01現在', f) == (None, 'AMBIGUOUS')
    # fetched just after midnight, stamp from the evening before
    assert ms.parse_as_of('23:55現在', '2026-12-02T00:03:00+09:00') == ('2026-12-01T23:55:00+09:00', 'FOUND')
    # a stamp far after the fetch (would be >12h back after rollover) is not guessed
    assert ms.parse_as_of('09:00現在', '2026-12-02T08:00:00+09:00') == (None, 'INCONSISTENT')
    assert ms.parse_as_of(None, f) == (None, 'UNKNOWN')


def test_identity_fields_and_odds_status():
    runners = [{'win_odds': 2.4, 'popularity': 1}, {'win_odds': 8.0, 'popularity': 2}, {'win_odds': None}]
    e = ms.identity('202612022218150501', '2026-12-02T14:05:30+09:00', 'ab' * 32, '2026-12-02T14:50:00+09:00',
                    runners, '<p>14時03分現在</p>', 1234)
    assert e['source'] == 'RAKUTEN_RACE_CARD' and e['odds_type'] == 'WIN'
    assert e['snapshot_id'] == 'RKT:202612022218150501:WIN:20261202140530:abababababab'
    assert e['odds_as_of'] == '2026-12-02T14:03:00+09:00' and e['lag_s'] == 150
    assert e['min_to_post_from_fetch'] == 44.5 and e['min_to_post_from_as_of'] == 47.0
    assert e['odds_status'] == 'PARTIAL' and e['with_odds'] == 2 and e['with_popularity'] == 2
    assert ms.identity('x', '2026-12-01T21:00:00+09:00', None, None, [{'win': None}])['odds_status'] == 'NO_ODDS'


def test_day_rebuilds_old_revisions_and_flags_same_snapshot(tmp_path):
    rd = tmp_path / '2026-12-01' / 'rev'
    rd.mkdir(parents=True)

    def rev(rid, ed, at, sha, wins):
        return {'race_id': '1', 'race_key': 'OHI_01', 'revision_id': rid, 'edition': ed, 'source_fetched_at': at,
                'source_snapshot_sha256': sha, 'post_time': '2026-12-01T15:00:00+09:00', 'ticket_sha256': 't',
                'prediction': {'ranking': [{'no': i + 1, 'win': w} for i, w in enumerate(wins)]}}
    (rd / 'OHI_01.r1.json').write_text(json.dumps(rev('OHI_01.r1', '朝版', '2026-11-30T21:00:00+09:00', 'a' * 64, [None, None])))
    (rd / 'OHI_01.r2.json').write_text(json.dumps(rev('OHI_01.r2', '直前版', '2026-12-01T14:15:00+09:00', 'b' * 64, [2.0, 5.0])))
    stored = rev('OHI_01.r3', '直前版', '2026-12-01T14:40:00+09:00', 'b' * 64, [2.0, 5.0])
    stored['market_snapshot'] = ms.identity('1', '2026-12-01T14:40:00+09:00', 'b' * 64, '2026-12-01T15:00:00+09:00',
                                            [{'win_odds': 2.0}, {'win_odds': 5.0}], '14:38現在')
    (rd / 'OHI_01.r3.json').write_text(json.dumps(stored))
    s = ms.write_daily(tmp_path / '2026-12-01')
    assert s['revisions'] == 3 and s['rebuilt'] == 2 and s['same_snapshot_as_previous'] == 1
    assert s['by_edition']['朝版']['odds_status'] == {'NO_ODDS': 1}
    assert s['by_edition']['直前版']['min_to_post_min'] == 20.0 and s['lag_s_median'] == 120
    assert s['as_of_status'] == {'UNKNOWN': 2, 'FOUND': 1} and s['duplicate_snapshot_ids'] == 0
    md = (tmp_path / '2026-12-01' / 'review' / 'market_snapshot.md').read_text()
    assert 'RAKUTEN_RACE_CARD' in md and '| 直前版 | 2 |' in md
    assert ms.period(tmp_path)['revisions'] == 3
