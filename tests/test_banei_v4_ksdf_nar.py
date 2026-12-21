"""KSDF-BAN (p)（記録のみ）：全列挙の確率・前走の時間順・差の無い合成データで誤検出しないこと・依存を入れたら検出すること。"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import ksdf_nar as k  # noqa: E402


def _rows(rng, n=9):
    pops = rng.permutation(n) + 1
    return [{'no': i + 1, 'pop': int(pops[i]), 'load': int(600 + 10 * rng.integers(0, 4)), 'trainer': int(rng.integers(0, 12)),
             'owner': i, 'sire': i, 'changed': bool(rng.random() < .3), 'light': False, 'prev': None, 'x': [0.0] * len(k.SOLO)}
            for i in range(n)]


def _draw(rng, rows, boost=0.0):
    u = np.array([-0.3 * r['pop'] for r in rows])
    left, top = list(range(len(rows))), []
    for _ in range(3):
        v = u.copy()
        if top:
            v += boost * np.array([r['trainer'] == rows[top[0]]['trainer'] for r in rows])
        p = np.exp(v[left])
        c = left[rng.choice(len(left), p=p / p.sum())]
        top.append(c)
        left.remove(c)
    return top


def _races(n, boost=0.0, seed=0):
    rng = np.random.default_rng(seed)
    out = []
    for i in range(n):
        rows = _rows(rng)
        out.append({'key': (f'{20230401 + i:08d}', 1), 'rows': rows, 'top': _draw(rng, rows, boost)})
    return out


MODEL = {'beta': np.array([-0.3 * (p - 1) for p in range(2, k.POP_MAX + 1)]), 'lam': (1.0, 1.0, 1.0), 'solo': False}


def test_triple_probs_sum_to_one_without_repeats():
    T = k.triple_probs(_races(1)[0], MODEL)
    assert abs(T.sum() - 1) < 1e-9 and T[2, 2, 1] == 0 and T[1, 2, 2] == 0


def test_null_is_calibrated_and_planted_dependence_is_found():
    null = k.tally(_races(900), MODEL)
    assert all(abs(v['z']) < 3.5 for v in null.values())
    assert k.tally(_races(900, boost=1.0, seed=1), MODEL)['same_trainer']['z'] > 4


def test_fit_recovers_popularity_slope():
    b = k.fit(_races(900), False)['beta']
    assert abs(b[4] + 1.5) < 0.45


def test_build_uses_only_earlier_days_and_drops_scratches_and_dead_heats():
    def h(day, no, name, fin, pop=None, jockey='a', race='1'):
        return {'競走年月日': day, 'レース番号': race, '馬番': str(no), '馬名': name, '着順': str(fin or ''), '人気': str(pop or no),
                '負担重量': '600', '騎手名': jockey, '調教師': 't', '馬主氏名': 'o', '父馬名': 's', '性': '牡'}
    d1 = [h('20230401', i, f'H{i}', i) for i in range(1, 7)]
    d2 = [h('20230402', i, f'H{i}', 7 - i, jockey='b') for i in range(1, 7)]
    d2.append({**h('20230402', 7, 'H7', None), '人気': ''})
    d3 = [h('20230403', i, f'H{i}', min(i, 2) if i < 4 else i) for i in range(1, 7)]
    rs = k.build(d3 + d2 + d1)
    assert [r['key'][0] for r in rs] == ['20230401', '20230402']
    assert all(r['prev'] is None for r in rs[0]['rows'])
    assert [r['prev']['fin'] for r in rs[1]['rows']] == [1, 2, 3, 4, 5, 6] and all(r['changed'] for r in rs[1]['rows'])


def test_judge_needs_confirm_and_hold_same_direction():
    def t(z):
        return {n: {'z': z if n == 'same_trainer' else 0.0} for n in k.PAIR + k.DIRECTED}
    assert k.judge({'explore': t(2), 'confirm': t(4), 'hold': t(3)}) == {'confirmed': ['same_trainer'], 'reproduced': ['same_trainer']}
    assert k.judge({'explore': t(2), 'confirm': t(4), 'hold': t(-3)})['reproduced'] == []
    assert k.judge({'explore': t(-2), 'confirm': t(4), 'hold': t(4)})['confirmed'] == []
    assert k.N_TESTS == 15
