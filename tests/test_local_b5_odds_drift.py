import json

from runtime.local_autopilot import odds_drift as od


def _pred(odds):   # ranking order = W, P2, P3, ...
    return {'prediction': {'ranking': [{'no': n, 'win': w} for n, w in odds]}}


def _bf(close_pop):
    return {'rows': [{'number': str(n), 'rank': str(p), 'order': '1'} for n, p in close_pop.items()]}


def _res(order, win):
    return {'order': list(order), 'payouts': {'WIN': win}, 'pfs': 0}


def test_race_drift_roles_popularity_and_winner_ratio():
    pred = _pred([(3, 4.0), (1, 2.0), (5, 10.0), (2, 6.0)])
    e = od.race_drift(pred, _res([3, 2, 1, 5], {'3': 280}), _bf({1: 2, 2: 3, 3: 1, 5: 4}))
    assert e['status'] == 'OK'
    h = {x['no']: x for x in e['horses']}
    assert h[3]['role'] == 'W' and h[3]['frozen_pop'] == 2 and h[3]['close_pop'] == 1 and h[3]['pop_shift'] == 1
    assert h[2]['role'] == 'OTHER' and h[2]['in3'] is True and h[5]['in3'] is False
    assert e['winner'] == {'no': 3, 'role': 'W', 'frozen_odds': 4.0, 'close_odds': 2.8, 'ratio': 0.7, 'shortened_25': True}
    assert e['w_win'] == {'no': 3, 'hit': True, 'frozen_odds': 4.0, 'return_at_frozen': 400, 'return_at_close': 280}
    # missing backfill or a dead heat (two WIN keys): no guess
    assert od.race_drift(pred, _res([3], {'3': 280}), None)['status'] == 'UNKNOWN'
    assert od.race_drift(pred, _res([3, 1], {'3': 280, '1': 150}), _bf({1: 1, 3: 2}))['winner'] is None


def test_summary_shift_groups_and_w_return():
    a = od.race_drift(_pred([(1, 5.0), (2, 2.0), (3, 3.0), (4, 9.0)]), _res([1, 2, 3, 4], {'1': 250}),
                      _bf({1: 1, 2: 2, 3: 3, 4: 4}))
    b = od.race_drift(_pred([(1, 2.0), (2, 3.0), (3, 5.0), (4, 9.0)]), _res([4, 3, 2, 1], {'4': 300}),
                      _bf({1: 3, 2: 4, 3: 1, 4: 2}))
    s = od.summarize([a, b, {'status': 'UNKNOWN'}])
    assert s['compared'] == 2 and s['unknown'] == 1 and s['runners'] == 8
    assert s['w_win'] == {'bets': 2, 'hits': 1, 'return_rate_at_frozen': 2.5, 'return_rate_at_close': 1.25}
    assert s['winners']['n'] == 2 and s['winners']['shortened_25_rate'] == 1.0
    assert s['shift_groups']['backed(+2以上)']['n'] == 3 and s['shift_groups']['drifted(-2以下)']['n'] == 2
    assert s['band_moves']['1']['2-3'] == 2


def test_daily_files_previous_day_and_period(tmp_path):
    for d in ('2026-11-30', '2026-12-01'):
        dd = tmp_path / d
        dd.mkdir()
        (dd / 'OHI_01.json').write_text(json.dumps(_pred([(1, 4.0), (2, 2.0), (3, 6.0)])))
        (dd / 'OHI_01.result.json').write_text(json.dumps(_res([1, 2, 3], {'1': 300})))
    bd = tmp_path / 'backfill' / 'results' / '2026-11-30'
    bd.mkdir(parents=True)
    (bd / 'OHI_01.json').write_text(json.dumps(_bf({1: 1, 2: 2, 3: 3})))
    today, prev = od.write_daily(tmp_path / '2026-12-01', tmp_path / 'backfill' / 'results')
    assert today['unknown'] == 1 and prev['compared'] == 1 and prev['w_win']['return_rate_at_close'] == 3.0
    md = (tmp_path / '2026-11-30' / 'review' / 'odds_drift.md').read_text()
    assert '凍結時オッズで回収 4.0' in md and '確定配当で回収 3.0' in md
    p = od.period(tmp_path, tmp_path / 'backfill' / 'results')
    assert p['races'] == 2 and p['compared'] == 1
