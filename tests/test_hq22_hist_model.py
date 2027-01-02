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
    monkeypatch.setattr(R, 'load', lambda root, drops, since='': [row('X_01'), row('X_02'), row('X_03')])
    p = {'1': .7, '2': .1, '3': .1, '4': .1}
    fz = {k: {'post': f'2026-12-29T{t}:00:00+09:00', 'status': 'FROZEN', 'p': q, 'tickets': [['EXACTA', [1, 2]]]} for k, t, q in
          (('X_01', '12', p), ('X_02', '05', p), ('X_03', '12', {'1': .9, '9': .1}))}
    (tmp_path / '2026-12-29.json').write_text(json.dumps({'frozen_at': '2026-12-29T06:00:00+09:00', 'races': fz}))
    o = E.evaluate(tmp_path / 'none', tmp_path, {'id': 'HQ22-F02', 'forward_from': '2026-12-29'})
    assert o['settled'] == 1 and o['logloss_gain'] > 0 and o['H60']['pay'] == 500 and o['status'] == 'MEASURING'
    assert o['left_out'] == {'2026-12-29 X_03': 'FIELD_CHANGED'}


def _day(root, day, posts, cards=True, **race):
    d = root / day; d.mkdir(parents=True)
    (d / 'queue.json').write_text(json.dumps({'races': {f'OHI_{i:02d}': dict(post_current=f'{day}T{t}:00+09:00', status='X', **race) for i, t in enumerate(posts, 1)}}))
    for i in range(1, len(posts) + (1 if cards else 0)):
        (d / f'OHI_{i:02d}.json').write_text('{}')


def test_due_waits_for_results_and_cards_and_freezes_once(tmp_path):
    at = lambda s: datetime.fromisoformat(s + ':00+09:00')
    _day(tmp_path, '2027-01-30', ['10:30', '16:00'])
    _day(tmp_path, '2027-01-31', ['10:30', '16:00'], cards=False)
    assert Z.due(tmp_path, at('2027-01-30T09:00')) == '2027-01-30'
    assert Z.due(tmp_path, at('2027-01-30T17:00')) is None                 # all started
    assert Z.due(tmp_path, at('2027-01-30T23:10')) is None                 # today not settled yet
    assert Z.due(tmp_path, at('2027-01-31T08:00')) is None                 # one card missing, still time
    assert Z.due(tmp_path, at('2027-01-31T09:40')) == '2027-01-31'
    q = json.loads((tmp_path / '2027-01-30' / 'queue.json').read_text())
    for r in q['races'].values():
        r['settlement'] = {'order': [1]}
    (tmp_path / '2027-01-30' / 'queue.json').write_text(json.dumps(q))
    (tmp_path / '2027-01-31' / 'OHI_02.json').write_text('{}')
    assert Z.due(tmp_path, at('2027-01-30T23:10')) == '2027-01-31'
    Z.path(tmp_path, '2027-01-31').parent.mkdir()
    Z.path(tmp_path, '2027-01-31').write_text('{}')
    assert Z.due(tmp_path, at('2027-01-31T08:00')) is None


def test_numpy_trees_equal_lightgbm():
    lgb = pytest.importorskip('lightgbm')
    import gzip
    from research.hq22_20261226.tree_np import Booster
    text = gzip.decompress(Z.MODEL.read_bytes()).decode()
    g = np.random.default_rng(1)
    n = len(H.FEATURES) + len(H.REL) + len(H.CONTEXT)
    X = g.normal(0, 20, (300, n)); X[g.random(X.shape) < .3] = np.nan
    X[:, len(H.FEATURES) + len(H.REL)] = g.integers(0, 16, 300)
    assert np.allclose(Booster(text).predict(X), lgb.Booster(model_str=text).predict(X), atol=1e-10)


def test_state_file_round_trip_gives_the_same_features(tmp_path):
    from research.hq22_20261226 import state_io
    races = [_race(f'2026-01-{d:02d}', n, d * 10 + n) for d in range(1, 25) for n in (1, 2)]
    st = L.learned(copy.deepcopy(races))
    state_io.dump(st, tmp_path / 's.gz')
    q = dict(_race('2026-02-01', 1, 5), prize=None)
    back = state_io.load(tmp_path / 's.gz')
    assert np.allclose(st.feats(q), back.feats(q), rtol=1e-12, equal_nan=True)   # sum() of numpy and Python floats rounds differently
    for s in (st, back):                                   # and it keeps learning identically
        s.learn([dict(_race('2026-02-01', 1, 5), prize=None)])
    assert np.allclose(st.feats(dict(q, day='2026-02-02')), back.feats(dict(q, day='2026-02-02')), rtol=1e-12, equal_nan=True)


def test_value_tickets_prefer_underrated_combinations_within_60_points():
    from research.hq22_20261226 import value_eval as V
    n = 10
    mkt = {h: (11 - h) / 55 for h in range(1, n + 1)}
    hh = dict(mkt); hh[9] = .5                                # the market underrates horse 9
    z = sum(hh.values())
    r = {'A': mkt, 'MKT': mkt, 'H': {h: v / z for h, v in hh.items()}}
    t = V.tickets(r)
    ids = {(b, tuple(s)) for b, s in t}
    assert len(t) == len(ids) == 60 and sum(b == 'EXACTA' for b, _ in t) == 18
    same = V.tickets(dict(r, H=mkt))
    c = lambda x: sum(9 in s for _, s in x)
    assert len(same) == 60 and c(t) > 40 and c(same) < 10     # moves to the horse the model rates above the market


def test_mec_selection_keeps_the_count_and_uses_only_the_races_own_candidates():
    from research.hq22_20261226 import mec_select as M
    p = {1: .1, 2: .2, 3: .3, 4: .4}
    r = {'A': p, 'H': p, 'MKT': p, 'r54': [('EXACTA', [4, 3]), ('TRIFECTA', [1, 2, 3])],
         'mec': [('TRIFECTA', [1, 2, 3]), ('TRIFECTA', [4, 3, 2]), ('TRIO', [2, 3, 4]), ('TRIFECTA', [9, 3, 2])]}
    assert M.select(r) == [('TRIFECTA', [4, 3, 2])] and M.formal(r) == [('TRIFECTA', [1, 2, 3])]
    assert len(M.pool(r)) == 2                                # no duplicate, no horse that did not run
