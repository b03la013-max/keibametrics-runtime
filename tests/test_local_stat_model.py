import json
from pathlib import Path

import numpy as np

from runtime.local_autopilot import kiep, stat_model as sm


def _full29(n, seed):
    rng = np.random.default_rng(seed)
    runners = []
    for h in range(1, n + 1):
        ind = {i: float(rng.normal(50, 10)) for i in kiep.INDEX_IDS}
        ind[kiep.INDEX_IDS[0]] = 100.0 - 8 * h + float(rng.normal(0, 3))   # first index mostly decides the order
        runners.append({'no': str(h), 'indices': ind})
    return {'runners': runners}


def _receipt(n):
    return {'artifact': {'declared_runner_universe': {'runners': [
        {'runner_id': str(h), 'horse_no': h, 'win_odds': 1.5 + h} for h in range(1, n + 1)]}}}


def _paper(n, venue='OHI'):
    return {'race': {'venue_id': venue, 'distance': 1400, 'going': '良', 'race_name': 'C3'},
            'prediction': {'class_move': {'status': 'OK', 'by_horse': {str(h): {'label': 'SAME_CLASS'} for h in range(1, n + 1)}},
                           'ranking': [{'no': h, 'p_win': 1.0 / n} for h in range(1, n + 1)]},
            'saved_at': '2026-11-20T09:00:00+09:00'}


def _write_day(root, day, races=20, n=8, venue='OHI', post='2099-01-01T10:00:00+09:00'):
    dd = Path(root) / day
    (dd / 'formal').mkdir(parents=True, exist_ok=True)
    for i in range(races):
        key = f'{venue}_{i + 1:02d}'
        seed = hash((day, i)) % 10000
        (dd / 'formal' / f'{key}.full29.json').write_text(json.dumps(_full29(n, seed)))
        (dd / 'formal' / f'{key}.source_receipt.json').write_text(json.dumps(_receipt(n)))
        (dd / 'formal' / f'{key}.summary.json').write_text(json.dumps({'tickets': [{'bet_type': 'EXACTA', 'selection': [1, 2]}]}))
        (dd / 'formal' / f'{key}.numerical_prediction.json').write_text(json.dumps(
            {'runner_scores': [{'runner_id': str(h), 'w_score': 60.0 - h} for h in range(1, n + 1)]}))
        (dd / f'{key}.json').write_text(json.dumps(_paper(n, venue)))
        (dd / f'{key}.result.json').write_text(json.dumps({'order': [1, 2, 3, 4, 5, 6, 7, 8][:n],
                                                           'payouts': {'EXACTA': {'1-2': 500}, 'TRIFECTA': {'1-2-3': 2000}}}))


def test_inputs_do_not_read_results(tmp_path):
    """Changing the result after the fact must not change the features / probabilities of a race."""
    _write_day(tmp_path, '2026-11-20', races=1)
    r1 = sm.dataset(tmp_path)[0]
    res = tmp_path / '2026-11-20' / 'OHI_01.result.json'
    d = json.loads(res.read_text())
    d['order'] = [8, 7, 6, 5, 4, 3, 2, 1]
    res.write_text(json.dumps(d))
    r2 = sm.dataset(tmp_path)[0]
    assert np.allclose(r1.X, r2.X) and np.allclose(r1.lp, r2.lp) and r1.cls == r2.cls and r1.ctx == r2.ctx
    assert r1.top != r2.top


def test_train_uses_only_days_before_cutoff(tmp_path, monkeypatch):
    monkeypatch.setattr(sm, 'MIN_TRAIN_RACES', 40)
    for day in ('2026-11-17', '2026-11-18', '2026-11-19', '2026-11-20', '2026-11-23'):
        _write_day(tmp_path, day, races=12)
    m = sm.train(tmp_path, '2026-11-23')
    assert m['status'] == 'OK'
    assert max(m['train_days']) < '2026-11-23' and m['train_last_day'] == '2026-11-20'
    assert m['trained_races'] == 48
    assert m['coef'][0] > 0          # the informative index is learnt
    assert sm.monday('2026-11-26') == '2026-11-23' and sm.monday('2026-11-23') == '2026-11-23'


def test_freeze_is_written_once_and_never_after_start(tmp_path, monkeypatch):
    monkeypatch.setattr(sm, 'MIN_TRAIN_RACES', 40)
    for day in ('2026-11-17', '2026-11-18', '2026-11-19', '2026-11-20'):
        _write_day(tmp_path, day, races=12)
    _write_day(tmp_path, '2026-11-24', races=2)
    fd = tmp_path / '2026-11-24' / 'formal'
    late = sm.freeze(tmp_path, fd, 'OHI_02', '2026-11-24', '2000-01-01T10:00:00+09:00')
    assert late['status'] == 'AFTER_START_NOT_RECORDED' and 'tickets' not in late
    rec = sm.freeze(tmp_path, fd, 'OHI_01', '2026-11-24', '2099-01-01T10:00:00+09:00')
    assert rec['status'] == 'OK' and rec['version'] == 'KM-LOCAL-STATMODEL-v1@2026-11-23'
    raw = (fd / 'OHI_01.statmodel.json').read_bytes()
    again = sm.freeze(tmp_path, fd, 'OHI_01', '2026-11-24', '2099-01-01T10:00:00+09:00')
    assert again['written_at'] == rec['written_at'] and (fd / 'OHI_01.statmodel.json').read_bytes() == raw
    # the weekly version is not rewritten either
    mp = sm.model_path(tmp_path, '2026-11-23')
    before = mp.read_bytes()
    sm.ensure_model(tmp_path, '2026-11-25')
    assert mp.read_bytes() == before
    assert sm.frozen_tickets(tmp_path, '2026-11-24', 'OHI_01', 'B')[1] == 'FROZEN'


def test_tickets_same_points():
    p = np.array([0.3, 0.2, 0.15, 0.1, 0.1, 0.08, 0.05, 0.02])
    t = sm.tickets(p, list(range(1, 9)), (0.8, 0.7))
    assert len(t) == 60 and len({(b, tuple(s)) for b, s in t}) == 60
    assert sum(b == 'EXACTA' for b, _ in t) == 18 and sum(b == 'TRIFECTA' for b, _ in t) == 42
    assert t[0] == ('EXACTA', [1, 2])
    small = sm.tickets(np.array([0.4, 0.3, 0.2, 0.1]), [1, 2, 3, 4], (1.0, 1.0))
    assert len(small) == 36    # 12 exacta + 24 trifecta: every permutation


def test_gen_variant_statpl():
    from runtime.local_autopilot import formal_mix
    summ = {'ranking': ['1', '2'], 'roles': {}, '_statpl': {'A': [('EXACTA', [1, 2])], 'B': [('TRIFECTA', [3, 2, 1])]}}
    assert formal_mix.gen_variant(summ, 'GEN:STATPL:arm=1', [('EXACTA', [9, 8])]) == [('TRIFECTA', [3, 2, 1])]
    assert formal_mix.gen_variant(dict(summ, _statpl=None), 'GEN:STATPL:arm=0', [('EXACTA', [9, 8])]) == [('EXACTA', [9, 8])]
