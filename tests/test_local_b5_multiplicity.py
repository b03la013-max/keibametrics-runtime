"""B5 n254/n255: bootstrap / power / multiplicity evidence on the automatic promotion (never changes a decision)."""
import copy

import pytest

from runtime.local_autopilot import auto_promote as ap
from runtime.local_autopilot import multiplicity as mp


@pytest.fixture(autouse=True)
def _no_owner_promotions(monkeypatch):
    monkeypatch.setattr(ap, 'OWNER_PROMOTIONS', [])


def _rows(n, champ_pay, cand_pay, venues=('OHI', 'KSM')):
    out = []
    for i in range(n):
        v = venues[i % len(venues)]
        cp, kp = champ_pay[i % len(champ_pay)], cand_pay[i % len(cand_pay)]
        r = {'day': '2026-11-22', 'key': f'{v}_{i % 12 + 1:02d}', 'R54_60': (6000, cp, cp > 0, 60)}
        for name in ('MIX_P2BOX20', 'MIX_WAXIS_TRIO', 'KEEP_MEC_TRIO20', 'W_PLUS_TOP2POP_60'):
            r[name] = (0, 0, False, 60)
        r['MIX_P2BOX20'] = (6000, kp, kp > 0, 60)
        out.append(r)
    return out


def test_paired_bootstrap_is_deterministic_and_sane():
    rows = _rows(120, [0, 3000, 9000], [0, 4000, 9500])
    a = mp.paired(rows, 'MIX_P2BOX20', 'R54_60', seed='2026-12-02')
    b = mp.paired(rows, 'MIX_P2BOX20', 'R54_60', seed='2026-12-02')
    assert a == b and a['races'] == 120
    assert a['diff'] > 0 and a['ci90'][0] <= a['diff'] <= a['ci90'][1]
    assert 0 <= a['p_one_sided'] <= 1 and a['mde_100'] > 0
    assert mp.paired(rows[:1], 'MIX_P2BOX20', 'R54_60')['diff'] is None


def test_summarize_bonferroni_and_holm():
    s = {'A': {'p_one_sided': 0.01, 'diff': 5}, 'B': {'p_one_sided': 0.03, 'diff': 9}, 'C': {'p_one_sided': 0.2, 'diff': 1}}
    m = mp.summarize(s)
    assert m['k'] == 3 and m['bonferroni_threshold'] == round(0.05 / 3, 5)
    assert m['per_candidate']['A'] == {'raw_5pct': True, 'bonferroni': True, 'holm': True}
    assert m['per_candidate']['B']['raw_5pct'] and not m['per_candidate']['B']['bonferroni']
    assert not m['per_candidate']['B']['holm']  # 0.03 >= 0.05/2
    assert mp.summarize({'A': {'p_one_sided': 0.01, 'diff': 1}, 'B': {'p_one_sided': 0.02, 'diff': 2}})['per_candidate']['B']['holm']
    assert not m['per_candidate']['C']['holm'] and m['best_observed'] == 'B'


def test_decision_unchanged_by_evidence(tmp_path, monkeypatch):
    good = _rows(120, [0, 3000, 9000], [0, 4000, 9500])
    (tmp_path / 'x').mkdir()
    rec = ap.decide(tmp_path / 'x', '2026-11-21', rows_fn=lambda r, s: copy.deepcopy(good))
    monkeypatch.setattr(mp, 'paired', lambda *a, **k: (_ for _ in ()).throw(RuntimeError('off')))
    p = tmp_path / 'y'
    p.mkdir()
    off = ap.decide(p, '2026-11-21', rows_fn=lambda r, s: copy.deepcopy(good))
    assert rec['action'] == off['action'] == 'PROMOTE' and rec['candidate'] == off['candidate']
    for cid in rec['evaluated']:
        assert rec['evaluated'][cid]['passes'] == off['evaluated'][cid]['passes']
        assert rec['evaluated'][cid]['checks'] == off['evaluated'][cid]['checks']
    assert rec['multiplicity']['k'] == len(rec['evaluated'])
    assert 'stats' in rec['evaluated']['C13-FORMAL-MIX-P2BOX20']
    assert '多重比較と検出力' in ap.md(rec)
    st = ap.load_state(tmp_path / 'x')
    assert 'multiplicity' not in st['history'][-1]


def test_day_block_keeps_a_day_together_and_counts_looks():
    # 4 days x 40 races: the candidate wins a lot on one day and loses a little on the other three
    rows = []
    for d, (c, h) in enumerate([(9000, 3000), (2900, 3000), (2900, 3000), (2900, 3000)]):
        rows += [{'day': f'2026-12-{d + 1:02d}', 'key': f'OHI_{i % 12 + 1:02d}', 'R54_60': (6000, h, True, 60),
                  'V': (6000, c, True, 60)} for i in range(40)]
    race, b = mp.paired(rows, 'V', 'R54_60', seed='x'), mp.day_block(rows, 'V', 'R54_60', seed='x')
    assert race['ci90'][0] > 0 > b['ci90'][0]          # the race-level interval hides that one day carries the lead
    assert b == mp.day_block(rows, 'V', 'R54_60', seed='x')
    assert (b['days'], b['looks'], b['few_days']) == (4, 2, True)   # 40, 80, 120, 160 races -> judged twice
    assert b['lower_at_looks'] <= b['ci90'][0]
    assert mp.day_block(rows[:40], 'V', 'R54_60')['ci90'] is None
    assert '判定 2回目' in mp._day_md(b)


def test_day_block_never_changes_a_decision_before_looks_from(tmp_path, monkeypatch):
    good = _rows(120, [0, 3000, 9000], [0, 4000, 9500])
    acts = []
    for name, lo in (('a', None), ('b', -999.0)):
        if lo is not None:
            monkeypatch.setattr(mp, 'day_block', lambda *a, **k: {'ci90': [lo, lo], 'days': 1, 'looks': 1, 'lower_at_looks': lo})
        (tmp_path / name).mkdir()
        rec = ap.decide(tmp_path / name, '2026-12-19', rows_fn=lambda r, s: copy.deepcopy(good))
        acts.append((rec['action'], rec.get('candidate'), {c: e['passes'] for c, e in rec['evaluated'].items()}))
    assert acts[0] == acts[1]
