"""Drive 精読 HQ3_LOCAL_CP037 P0（2026-12-27）の接続：統計順位の学習の収束記録と、学習の選択肢に残る取消・版の食い違いの記録（架空データのみ、係数・順位は不変）。"""
import json
import numpy as np
from runtime.local_autopilot import stat_rank as sr, kiep


def _race(n=8, seed=0):
    rng = np.random.default_rng(seed)
    runners = []
    for h in range(1, n + 1):
        ind = {i: float(rng.normal(50, 10)) for i in kiep.INDEX_IDS}
        ind[kiep.INDEX_IDS[0]] = 100.0 - 8 * h
        runners.append({'no': str(h), 'indices': ind})
    return {'runners': runners}


def _races(k=30):
    out = []
    for s in range(k):
        f = _race(seed=s)
        hs, X, mk = sr.features(f, {})
        out.append(('2026-12-01', f'K_{s}', hs, X, mk, [1, 2, 3]))
    return out


def test_fit_info_does_not_change_coefficients():
    races = _races()
    info = {}
    w1 = sr.fit(races, 'OWN')
    w2 = sr.fit(races, 'OWN', info)
    assert np.array_equal(w1, w2)
    assert info['stop'] in ('LOSS_DELTA', 'MAX_ITER') and 1 <= info['iterations'] <= 400
    assert info['max_abs_gradient'] >= 0 and isinstance(info['converged_1e_4'], bool)


def _write(dd, key, f, order, gone=(), rev2=False, effective=False):
    fd = dd / 'formal'
    (fd / 'rev2').mkdir(parents=True, exist_ok=True)
    (fd / f'{key}.summary.json').write_text('{}')
    rec = {'artifact': {'declared_runner_universe': {'runners': []}}}
    tgt = fd / 'rev2' if rev2 else fd
    (tgt / f'{key}.full29.json').write_text(json.dumps(f))
    (tgt / f'{key}.source_receipt.json').write_text(json.dumps(rec))
    if rev2:
        (tgt / f'{key}.summary.json').write_text('{}')
    (dd / f'{key}.result.json').write_text(json.dumps({'order': order, 'non_starters': list(gone)}))
    q = json.loads((dd / 'queue.json').read_text()) if (dd / 'queue.json').exists() else {'races': {}}
    q['races'][key] = {'formal_effective': 'rev2' if effective else 'rev1'}
    (dd / 'queue.json').write_text(json.dumps(q))


def test_training_audit_counts(tmp_path):
    dd = tmp_path / '2026-12-22'
    _write(dd, 'KNZ_09', _race(seed=1), [1, 2, 3], gone=[5])
    _write(dd, 'NGY_01', _race(seed=2), [2, 1, 3], rev2=True, effective=False)
    _write(dd, 'SNO_01', _race(seed=3), [3, 1, 2], effective=True)
    a = sr.training_audit(tmp_path, before='2026-12-23')
    assert a == {'races': 3, 'races_with_non_starters_in_choice_set': 1, 'non_starters_in_choice_set': 1,
                 'rev2_read_not_effective': 1, 'effective_rev2_not_read': 1}
    assert len(sr.dataset(tmp_path, before='2026-12-23')) == 3       # the training set itself is unchanged
    assert sr.training_audit(tmp_path, before='2026-12-22')['races'] == 0
