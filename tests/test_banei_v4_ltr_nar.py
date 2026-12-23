"""(f) LTR-BAN（記録のみ）：タイムの読み取り・前走の値が厳密に前の日だけから作られること・PL の推定・来ない馬の数え方。"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import ltr_nar as L  # noqa: E402


def _h(day, race, no, name, fin, pop, load=700, jockey='J', t='1583'):
    return {'競馬場': '帯広', '競走年月日': day, 'レース番号': str(race), '馬番': str(no), '馬名': name, '着順': str(fin),
            '人気': str(pop), '負担重量': str(load), '騎手名': jockey, '調教師': 'T', '性': '牡', '齢': '4',
            '馬体重': '1000', '馬体重増減': '+0', 'タイム': t}


def _race(day, race, names, fins, jockeys=None):
    return [_h(day, race, i + 1, n, f, i + 1, jockey=(jockeys or ['J'] * len(names))[i], t=str(1500 + 10 * f))
            for i, (n, f) in enumerate(zip(names, fins))]


def test_parse_time():
    assert L.parse_time('1583') == 118.3
    assert L.parse_time('2024') == 122.4
    assert L.parse_time('') is None


def test_features_use_only_previous_days():
    names = ['a', 'b', 'c', 'd', 'e']
    hl = _race('20240101', 1, names, [1, 2, 3, 4, 5])
    hl += _race('20240108', 1, names, [5, 4, 3, 2, 1])
    hl += _race('20240108', 2, names, [1, 2, 3, 4, 5])          # 同じ日の前のレースの結果は使わない
    rl = [{'競馬場': '帯広', '競走年月日': d, 'レース番号': str(r), '馬場': '1.8'} for d, r in (('20240101', 1), ('20240108', 1), ('20240108', 2))]
    rs = L.build(rl, hl, start='20240101', end='20241231')
    assert len(rs) == 3
    first = {r['name']: dict(zip(L.FEATURES, r['x'])) for r in rs[0]['rows']}
    assert all(v['first_run'] == 1.0 for v in first.values())
    r2 = {r['name']: dict(zip(L.FEATURES, r['x'])) for r in rs[2]['rows']}
    # 2レース目（同じ日）の 'a' の前走は 1/1 の1着（1/8 の1R の5着ではない）
    assert abs(r2['a']['prev_fin_rel'] - (1 / 5 - 0.5)) < 1e-9
    assert r2['a']['first_run'] == 0.0 and r2['a']['prev_behind10'] == 0.0
    assert abs(r2['e']['prev_behind10'] - 4.0 / 10) < 1e-9


def _synthetic(rng, n_races=400, beta=1.2):
    races = []
    for k in range(n_races):
        n = 8
        x = rng.normal(size=(n, L.NF))
        u = beta * x[:, 0]
        left, top = list(range(n)), []
        for _ in range(3):
            e = np.exp(u[left] - u[left].max())
            i = left[int(rng.choice(len(left), p=e / e.sum()))]
            top.append(i)
            left.remove(i)
        rows = [{'no': i + 1, 'pop': i + 1, 'x': list(x[i])} for i in range(n)]
        races.append({'key': (f'2024{k:04d}', 1), 'rows': rows, 'top': top})
    return races


def test_fit_pl_recovers_planted_feature():
    rng = np.random.default_rng(3)
    b = L.fit_pl(_synthetic(rng), 'FUND', 1.0)
    assert 0.9 < b[0] < 1.5
    assert np.abs(b[1:]).max() < 0.3


def test_metrics_and_exclusion_counts():
    rc = {'rows': [{'pop': i + 1} for i in range(6)], 'top': [0, 5, 4]}
    m = L.race_metrics(rc, np.array([6, 5, 4, 3, 2, 1], dtype=float))
    assert m['winner_rank'] == 1 and m['winner_top1']
    assert m['ex2_bad'] == 2 and not m['ex2_clean']           # 下から2頭（5・6番）が2着・3着
    assert m['ex3_bad'] == 2
    assert not m['second_given_winner_top4']                   # 1着を除いた残りの5位
    m2 = L.race_metrics({'rows': rc['rows'], 'top': [0, 1, 2]}, np.array([6, 5, 4, 3, 2, 1], dtype=float))
    assert m2['ex2_clean'] and m2['ex3_clean'] and m2['top3_in_top3'] == 3


def test_not3_logistic_orders_like_planted_effect():
    rng = np.random.default_rng(5)
    races = _synthetic(rng, 300)
    b = L.fit_not3(races, 1.0)
    assert b[0] < -0.3                                         # 強い馬ほど「来ない」が小さい
    s = L.summarize(races, 'NOT3', b)
    assert 0 <= s['ex2_false_rate'] < 0.375                    # 無作為（3/8）より少ない
