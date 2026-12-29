"""n521 (Drive HQ3_LOCAL_CP087 / L102): the same forecast on both sides must score 0 after a scratch."""
import json
import math

from research.hq22_20261226 import hist_eval as E, hist_eval_sym as S, roles as R

PRE = {'id': 'HQ22-F02', 'forward_from': '2026-12-29'}


def _setup(tmp_path, monkeypatch, A, p, gone=frozenset()):
    row = {'day': '2026-12-29', 'key': 'X_01', 'A': A, 'o3': [1, 2, 3], 'pay': {'EXACTA': {'1-2': 500}}, 'gone': set(gone),
           'r54': [('EXACTA', [2, 1])]}
    monkeypatch.setattr(R, 'load', lambda root, drops, since='': [dict(row)])
    fz = {'X_01': {'post': '2026-12-29T12:00:00+09:00', 'status': 'FROZEN', 'p': p, 'tickets': [['EXACTA', [1, 2]]]}}
    (tmp_path / '2026-12-29.json').write_text(json.dumps({'frozen_at': '2026-12-29T06:00:00+09:00', 'races': fz}))


def test_identical_forecast_after_scratch_scores_zero_only_in_symmetric(tmp_path, monkeypatch):
    full = {1: .4, 2: .2, 3: .1, 4: .3}                       # horse 4 scratched; roles.load drops it without renormalising
    A = {h: v for h, v in full.items() if h != 4}
    _setup(tmp_path, monkeypatch, A, {str(h): v for h, v in full.items()}, gone={4})
    o = S.evaluate(tmp_path / 'none', tmp_path, PRE)
    assert math.isclose(o['original']['logloss_gain'], -math.log(.7), rel_tol=1e-9)      # false gain of the frozen scorer
    assert abs(o['symmetric']['logloss_gain']) < 1e-12
    assert o['a_mass_below_1'] == 1 and math.isclose(o['false_gain_mean'], -math.log(.7), rel_tol=1e-9)
    assert math.isclose(o['original_recomputed'], o['original']['logloss_gain'], rel_tol=1e-12)


def test_no_scratch_both_agree_and_frozen_scorer_unchanged(tmp_path, monkeypatch):
    A = {1: .5, 2: .3, 3: .1, 4: .1}
    _setup(tmp_path, monkeypatch, A, {'1': .7, '2': .1, '3': .1, '4': .1})
    o = S.evaluate(tmp_path / 'none', tmp_path, PRE)
    assert o['a_mass_below_1'] == 0
    assert math.isclose(o['symmetric']['logloss_gain'], o['original']['logloss_gain'], rel_tol=1e-12)
    assert o['original']['status'] == E.evaluate(tmp_path / 'none', tmp_path, PRE)['status'] == 'MEASURING'


def test_nothing_settled(tmp_path, monkeypatch):
    monkeypatch.setattr(R, 'load', lambda root, drops, since='': [])
    o = S.evaluate(tmp_path / 'none', tmp_path, PRE)
    assert o['symmetric'] is None and o['settled'] == 0
