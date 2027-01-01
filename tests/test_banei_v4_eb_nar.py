"""(j) EB-BAN（記録のみ）：相対着順・前走の値が厳密に前の日だけから作られること・積率法の事前分布・縮小の向き・次の出走の誤差。"""
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import eb_nar as E  # noqa: E402


def _h(day, race, no, name, fin, pop, age='4'):
    return {'競馬場': '帯広', '競走年月日': day, 'レース番号': str(race), '馬番': str(no), '馬名': name, '着順': str(fin),
            '人気': str(pop), '負担重量': '700', '騎手名': 'J', '調教師': 'T', '性': '牡', '齢': age,
            '馬体重': '1000', '馬体重増減': '+0', 'タイム': '1583'}


def _race(day, race, names, fins, age='4'):
    return [_h(day, race, i + 1, n, f, i + 1, age=age) for i, (n, f) in enumerate(zip(names, fins))]


def test_rel_y():
    assert E.rel_y(1, 5) == 0.5
    assert E.rel_y(5, 5) == -0.5
    assert E.rel_y(3, 5) == 0.0
    assert E.rel_y(None, 5) is None
    assert E.rel_y(1, 1) is None


def test_history_uses_only_earlier_days():
    hl = (_race('20240101', 1, ['A', 'B', 'C'], [1, 2, 3]) + _race('20240101', 2, ['D', 'A', 'E'], [1, 2, 3])
          + _race('20240102', 1, ['A', 'B', 'C'], [3, 2, 1]))
    ent = E.history(hl)
    # 同じ日の前のレース（1R）は 2R の A の前走に入らない
    assert ent[('20240101', 2, 2)]['prev'] == []
    assert [d for d, _ in ent[('20240102', 1, 1)]['prev']] == ['20240101', '20240101']
    assert ent[('20240102', 1, 1)]['y'] == -0.5


def _entries(horses, runs, day0='20240101'):
    """各馬に runs 回、同じ y を持たせた合成の出走。"""
    ent = {}
    for i, (name, y, age) in enumerate(horses):
        prev = []
        for k in range(runs):
            day = f'2024{1 + k // 28:02d}{1 + k % 28:02d}'
            ent[(day, i, k)] = {'name': name, 'age': age, 'prev': list(prev), 'y': y + (0.1 if k % 2 else -0.1), 'day': day}
            prev.append((day, y + (0.1 if k % 2 else -0.1)))
    return ent


def test_fit_prior_moments():
    ent = _entries([('A', 0.3, 4), ('B', -0.3, 4), ('C', 0.0, 2)], runs=6)
    p = E.fit_prior(ent, '20240101', '20250101')
    assert p['sigma2'] == pytest.approx(0.012, abs=1e-3)       # 馬の中の ±0.1（不偏分散 6/5×0.01）
    assert p['tau2'] > 0.05                                    # 馬の間の差 ±0.3 が残る
    assert set(p['_mu']) == {(0, 1), (0, 0), (1, 1), (1, 0)}


def test_posterior_shrinks_and_narrows():
    prior = {'_mu': {(0, 0): 0.0, (0, 1): 0.0}, 'sigma2': 0.1, 'tau2': 0.01}
    few = {'age': 4, 'day': '20240301', 'prev': [('20240220', 0.5)]}
    many = {'age': 4, 'day': '20240301', 'prev': [('20240220', 0.5)] * 20}
    none = {'age': 4, 'day': '20240301', 'prev': []}
    m1, s1, r1 = E.posterior(few, prior)
    m2, s2, r2 = E.posterior(many, prior)
    m0, s0, r0 = E.posterior(none, prior)
    assert r1 == r2 == 0.5 and r0 == 0.0
    assert 0 < m1 < m2 < 0.5            # 出走が多いほど過去の平均に近づく
    assert s0 > s1 > s2                 # 出走が多いほど幅が狭い
    assert m0 == 0.0 and s0 == pytest.approx(0.1)


def test_half_life_discounts_old_runs():
    prior = {'_mu': {(0, 0): 0.0}, 'sigma2': 0.1, 'tau2': 0.01}
    recent = {'age': 4, 'day': '20240301', 'prev': [('20240229', 0.5)]}
    old = {'age': 4, 'day': '20240301', 'prev': [('20230301', 0.5)]}
    assert E.posterior(recent, prior)[0] > E.posterior(old, prior)[0]


def test_next_run_errors_buckets():
    prior = {'_mu': {(0, 0): 0.0, (0, 1): 0.0}, 'sigma2': 0.1, 'tau2': 0.01}
    ent = {('20240301', 1, 1): {'name': 'A', 'age': 4, 'prev': [], 'y': 0.5, 'day': '20240301'},
           ('20240301', 1, 2): {'name': 'B', 'age': 4, 'prev': [('20240201', -0.5)], 'y': -0.5, 'day': '20240301'}}
    races = [{'key': ('20240301', 1), 'rows': [{'no': 1, 'x': []}, {'no': 2, 'x': []}]}]
    E.attach(races, ent, prior)
    assert races[0]['rows'][1]['xe'][0] == races[0]['rows'][1]['eb_m']
    out = E.next_run_errors(races, ent, prior)
    assert out['0-0']['n'] == 1 and out['0-0']['rmse_prior'] == 0.5
    assert out['1-2']['n'] == 1 and out['1-2']['rmse_raw'] == 0.0
    assert out['1-2']['rmse_eb'] < out['1-2']['rmse_prior']


def test_definition_fixed():
    assert E.DEFINED_AT.startswith('2027-01-01')
    assert E.HALF_LIFE == 180.0
    assert E.EB_FEATURES == ('eb_m', 'eb_logsd')
