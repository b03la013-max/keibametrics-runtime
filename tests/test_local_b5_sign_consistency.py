"""B5 n260: sign consistency of the candidate-vs-champion PFS difference by day and venue (evidence only)."""
from runtime.local_autopilot import multiplicity as mp


def _r(day, key, champ, cand):
    return {'day': day, 'key': key, 'R54_60': (6000, champ, champ > 0, 60), 'C': (6000, cand, cand > 0, 60)}


def test_sign_by_day_and_venue():
    rows = []
    for i in range(4):          # day1: candidate ahead at OHI
        rows.append(_r('2026-11-01', f'OHI_{i + 1:02d}', 0, 9000))
    for i in range(4):          # day2: candidate behind at KSM
        rows.append(_r('2026-11-02', f'KSM_{i + 1:02d}', 9000, 0))
    rows.append(_r('2026-11-03', 'URA_01', 0, 9000))      # too small to judge
    s = mp.sign_consistency(rows, 'C', 'R54_60')
    assert s['day']['groups'] == 2 and s['day']['ahead'] == 1 and s['day']['behind'] == 1
    assert s['day']['share_ahead'] == 0.5 and s['day']['small_groups'] == 1
    assert s['venue']['by'] == {'OHI': 150.0, 'KSM': -150.0}


def test_sign_empty_and_markdown():
    s = mp.sign_consistency([], 'C', 'R54_60')
    assert s['day']['groups'] == 0 and s['day']['share_ahead'] is None
    rec = {'multiplicity': {'k': 1, 'bonferroni_threshold': 0.05, 'per_candidate': {'C': {'bonferroni': False}}},
           'evaluated': {'C': {'stats': {'diff': 5.0, 'ci90': [-1, 9], 'p_one_sided': 0.2, 'mde_100': 20.0,
                                         'sign': {'day': {'groups': 3, 'ahead': 2}, 'venue': {'groups': 0}}}}}}
    assert '符号一致 開催日 2/3 で上' in mp.md(rec)
