import copy
import json
from datetime import datetime, timedelta, timezone

import numpy as np
import pytest

from research.hq22_20261226 import hist_eval as E, hist_freeze as Z, hist_live as L, hist_model as H, roles as R

JST = timezone(timedelta(hours=9))


def _race(day, no, seed):
    g = np.random.default_rng(seed)
    fin = list(g.permutation(8) + 1)
    return {'day': day, 'venue': 'OHI', 'no': no, 'distance': 1200, 'going': '良', 'prize': 1000000.0, 'early': {i + 1: i + 1 for i in range(8)},
            'late': {i + 1: i + 1 for i in range(8)},
            'runners': [{'no': i + 1, 'frame': i + 1, 'name': f'h{(i + no) % 12}', 'sex': '牡', 'age': 4, 'jockey': f'j{i}', 'trainer': 't', 'load': 55.0, 'bw': 480.0,
                         'fin': int(fin[i]), 'time': 74 + .2 * fin[i], 'l3f': 38 + .1 * fin[i], 'pop': i + 1} for i in range(8)]}


def test_same_day_and_later_results_never_reach_a_feature():
    races = [_race(f'2026-01-{d:02d}', n, d * 10 + n) for d in range(1, 9) for n in (1, 2)]
    a = H.featurise(copy.deepcopy(races), '2026-01-06')
    other = copy.deepcopy(races)
    for r in other:
        if r['day'] >= '2026-01-06':
            for x in r['runners']:
                x.update(fin=9 - x['fin'], time=80.0, l3f=45.0, pop=9 - x['pop'])
    b = H.featurise(other, '2026-01-06')
    first = [i for i, (r, _) in enumerate(a) if r['day'] == '2026-01-06']
    assert len(first) == 2 and all(np.array_equal(a[i][1], b[i][1], equal_nan=True) for i in first)
    assert not all(np.array_equal(x[1], y[1], equal_nan=True) for x, y in zip(a[2:], b[2:]))     # it does learn afterwards


def test_clock_and_objective():
    assert H.clock('1040') == 64.0 and H.clock('540') == 54.0 and H.clock('') is None
    f = H.pl_objective(np.array([3]), np.array([1.0, 2.0, 3.0]), w=(1.0, 0, 0))
    g, h = f(np.zeros(3))
    assert np.allclose(g, [1 / 3 - 1, 1 / 3, 1 / 3]) and (h > 0).all()


def test_blind_card_has_no_late_information():
    c = {'going': '不良', 'runners': [{'no': 1, 'load': 55, 'bw': 480}]}
    assert L.blind(c) == {'going': '', 'runners': [{'no': 1, 'load': None, 'bw': None}]} and c['going'] == '不良'


class _Flat:
    def predict(self, x):
        return np.zeros(len(x))


def test_freeze_is_written_once_and_never_after_the_start(tmp_path, monkeypatch):
    d = tmp_path / 'o' / '2026-12-29'; d.mkdir(parents=True)
    now = datetime(2026, 12, 29, 6, 0, tzinfo=JST)
    (d / 'queue.json').write_text(json.dumps({'races': {k: {'post_current': (now + timedelta(hours=h)).isoformat()} for k, h in (('OHI_01', -1), ('OHI_02', 5))}}))
    for n in (1, 2):
        (d / f'OHI_{n:02d}.json').write_text(json.dumps({'saved_at': 'x', 'race': {'surface': 'DIRT', 'race_date': '2026-12-29', 'venue_id': 'OHI', 'race_no': n, 'distance': 1200},
                                                      'prediction': {'ranking': [{'no': i, 'name': f'h{i}', 'jockey': 'j', 'frame': i} for i in range(1, 9)]}}))
    monkeypatch.setattr(H, 'nar_races', lambda root: [_race('2026-01-01', 1, 1)])
    o = Z.freeze('x', tmp_path / 'o', '2026-12-29', now=now, out_dir=tmp_path / 'f', booster=_Flat())
    assert o['races']['OHI_01']['status'] == 'AFTER_START' and 'tickets' not in o['races']['OHI_01']
    assert len(o['races']['OHI_02']['tickets']) == 60
    with pytest.raises(FileExistsError):
        Z.freeze('x', tmp_path / 'o', '2026-12-29', now=now, out_dir=tmp_path / 'f', booster=_Flat())


def test_scorer_counts_only_true_prestart_freezes(tmp_path, monkeypatch):
    A = {1: .5, 2: .3, 3: .1, 4: .1}
    row = lambda k: {'day': '2026-12-29', 'key': k, 'A': A, 'o3': [1, 2, 3], 'pay': {'EXACTA': {'1-2': 500}}, 'gone': set(), 'r54': [('EXACTA', [2, 1])]}
    monkeypatch.setattr(R, 'load', lambda root, drops: [row('X_01'), row('X_02'), row('X_03')])
    p = {'1': .7, '2': .1, '3': .1, '4': .1}
    fz = {k: {'post': f'2026-12-29T{t}:00:00+09:00', 'status': 'FROZEN', 'p': q, 'tickets': [['EXACTA', [1, 2]]]} for k, t, q in
          (('X_01', '12', p), ('X_02', '05', p), ('X_03', '12', {'1': .9, '9': .1}))}
    (tmp_path / '2026-12-29.json').write_text(json.dumps({'frozen_at': '2026-12-29T06:00:00+09:00', 'races': fz}))
    o = E.evaluate('x', tmp_path, {'id': 'HQ22-F02', 'forward_from': '2026-12-29'})
    assert o['settled'] == 1 and o['logloss_gain'] > 0 and o['H60']['pay'] == 500 and o['status'] == 'MEASURING'
    assert o['left_out'] == {'2026-12-29 X_03': 'FIELD_CHANGED'}
