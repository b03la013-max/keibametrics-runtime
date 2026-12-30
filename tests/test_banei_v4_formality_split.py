"""正式（FORMAL）と参考（REFERENCE）を分けた集計（司令部 12/30 P0-08・P0-10、記録のみ）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime' / 'banei_autopilot'))
import registry as R  # noqa: E402


def _rev(day, key, formality, stake, ret):
    return {'day': day, 'key': key, 'formality': formality, 'stake': stake, 'return': ret, 'trio_hit': ret > 0, 'exact_hit': False}


REVS = [_rev('2026-12-12', '01', 'FORMAL', 3000, 9000),               # 昇格した日＝前の本番
        _rev('2026-12-29', '01', 'FORMAL', 3000, 1500),
        _rev('2026-12-30', '01', 'REFERENCE-RENDERED', 2000, 0),
        _rev('2026-12-30', '02', 'REFERENCE-RENDERED', 2000, 1000)]


def test_production_is_split_by_formality(monkeypatch):
    seen = {}

    def fake(revs, cid, since, n_active, cand=None, base_cfg=None):
        seen[cid] = [x['formality'] for x in revs]
        return {'n': len(revs), 'mean_rank_diff': 0.1, 'promote': False, 'other': 1}
    monkeypatch.setattr(R, 'compare', fake)
    s = R.formality_split(REVS, {'A': {}}, '2026-12-12', {})
    assert s['production']['FORMAL'] == {'races': 1, 'stake': 3000, 'return': 1500, 'trio_hit': 1, 'exact_hit': 0, 'pfs': 50.0}
    assert s['production']['REFERENCE-RENDERED']['races'] == 2 and s['production']['REFERENCE-RENDERED']['pfs'] == 25.0
    assert set(seen['A']) == {'FORMAL'}                                # 候補の比較は正式だけ
    assert s['candidates']['A']['n'] == 2 and 'other' not in s['candidates']['A']


def test_step_decisions_do_not_depend_on_the_split(tmp_path, monkeypatch):
    def boom(*a, **k):
        raise RuntimeError('x')
    a, b = tmp_path / 'a', tmp_path / 'b'
    a.mkdir(), b.mkdir()
    ev_a = R.step(a)
    monkeypatch.setattr(R, 'formality_split', boom)                    # 集計が壊れても判定は同じ
    ev_b = R.step(b)
    assert [(e, c) for e, c, _ in ev_a] == [(e, c) for e, c, _ in ev_b]
    ra, rb = R.load(a), R.load(b)
    assert {k: v['status'] for k, v in ra['candidates'].items()} == {k: v['status'] for k, v in rb['candidates'].items()}
    assert ra['production']['id'] == rb['production']['id'] and 'error' in rb['formality_split']
