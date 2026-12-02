"""B5 n307/n308/n309: same-day going split, counterexamples, position vs path axes (evidence only)."""
import json
from datetime import datetime, timedelta, timezone

from runtime.local_autopilot import day_trend, ext_connect

JST = timezone(timedelta(hours=9))


def _pred(going, n=8):
    rk = [{'no': i, 'win': float(i * 2), 'frame': (i + 1) // 2} for i in range(1, n + 1)]
    # 奇数番＝先行（FRONT）、偶数番＝差し（CLOSER）
    prior = {str(i): [{'content_positions': [1 if i % 2 else 10], 'field_size': 12}] for i in range(1, n + 1)}
    return {'ranking': rk, 'prior_runs': prior, 'race_cond': {'going': going}}


def _setup(tmp_path, races):
    (tmp_path / 'rev').mkdir()
    q = {'races': {}}
    for key, settled, order, pred, corners in races:
        q['races'][key] = {'venue_id': 'OHI', 'settlement': {'order': order, 'settled_at': settled,
                                                             'revision': f'{key}.r1'}}
        (tmp_path / 'rev' / f'{key}.r1.json').write_text(json.dumps({'prediction': pred}))
        if corners:
            (tmp_path / f'{key}.result.json').write_text(json.dumps({'corners': corners}))
    (tmp_path / 'queue.json').write_text(json.dumps(q))


AT = datetime(2026, 12, 2, 20, 0, tzinfo=JST)


def test_going_split_and_recency(tmp_path):
    _setup(tmp_path, [('OHI_01', '2026-12-02T15:00:00+09:00', [1, 3, 2], _pred('良'), None),
                      ('OHI_02', '2026-12-02T15:40:00+09:00', [3, 5, 2], _pred('良'), None),
                      ('OHI_03', '2026-12-02T16:20:00+09:00', [2, 4, 1], _pred('稍重'), None)])
    t = day_trend.build(tmp_path, 'OHI', AT, current_going='稍重')
    g = t['going_split']
    assert g['goings_seen'] == ['良', '稍重'] and g['changed'] is True
    assert g['since_last_change'] == {'n': 1, 'races': ['OHI_03'], 'winner_front_share': 0.0}
    assert g['same_going_as_current'] == {'n': 1, 'winner_front_share': 0.0}
    assert g['current_differs_from_last'] is False
    # 重み 1,2,3：先行の勝ち 1R目・2R目 → (1+2)/6
    assert g['recency_weighted_winner_front_share'] == 0.5
    # 既存キーは不変（全体の比率）
    assert t['winner_front_share'] == round(2 / 3, 2)
    assert ext_connect.day_bias(tmp_path, 'OHI', AT) == 'FRONT'


def test_counterexamples_counted_against_front_trend(tmp_path):
    # 3R とも先行（奇数番）が勝つ → 向き FRONT。2R目は1番人気(1, 先行)が4着以下、差し(2,4)が3着内
    _setup(tmp_path, [('OHI_01', '2026-12-02T15:00:00+09:00', [1, 3, 5], _pred('良'), None),
                      ('OHI_02', '2026-12-02T15:40:00+09:00', [3, 2, 4], _pred('良'), None),
                      ('OHI_03', '2026-12-02T16:20:00+09:00', [5, 1, 3], _pred('良'), None)])
    c = day_trend.build(tmp_path, 'OHI', AT)['counterexamples']
    assert c['direction'] == 'FRONT' and c['favored_style'] == 'FRONT'
    # 上位人気（1〜3番人気＝1,2,3番）の先行は 1番・3番 × 3R = 6頭、うち3着外は 2R目の1番 1頭
    assert c['favored_style_top_pop_n'] == 6 and c['favored_style_top_pop_out_of_3'] == 1
    assert c['unfavored_style_n'] == 12 and c['unfavored_style_in_3'] == 2
    assert c['favored_style_in_3'] == 7 and c['support_share'] == round(7 / 10, 2)


def test_no_direction_and_axes_from_corners(tmp_path):
    _setup(tmp_path, [('OHI_01', '2026-12-02T15:00:00+09:00', [2, 1, 6], _pred('良'),
                       [['3コーナー', '1,2,3'], ['4コーナー', '(2,1),3,4-5,(6,7),8']])])
    t = day_trend.build(tmp_path, 'OHI', AT)
    assert t['counterexamples']['status'] == 'NO_DIRECTION'
    ax = t['axes']
    # 4角：2,1 は 1番手（8頭の 1/8）、6 は 6番手（6/8 > 0.34）→ 3着内の前3分の1 = 2/3
    assert ax['position_this_race_corner'] == {'n_races': 1, 'top3_front_third_share': round(2 / 3, 2)}
    assert ax['path'] == 'UNAVAILABLE' and ax['frame_is_path'] is False
    assert day_trend._corner_rank({'corners': [['4コーナー', '(6,8),1,3,10,9,(2,4,5)-7']]}) == \
        {6: 1, 8: 1, 1: 3, 3: 4, 10: 5, 9: 6, 2: 7, 4: 7, 5: 7, 7: 10}
    assert t['going_split']['current_going'] is None and t['going_split']['same_going_as_current'] is None
