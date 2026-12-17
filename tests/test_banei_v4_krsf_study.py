"""KRSF-BAN の事後研究（記録のみ）：構造のフラグは重なってよく、判定できないものは None（作らない）。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import krsf_study as k  # noqa: E402


def _rows(scores, bta=None, w=3, p2=4):
    return [{'no': i + 1, 'win_score': s, 'bta': (bta or [0] * len(scores))[i],
             'role_w': 'S' if i < w else None, 'role_p2': 'B' if i < p2 else None, 'role_p3': None}
            for i, s in enumerate(scores)]


def test_flags_overlap_and_restate_kdp():
    f = k.shape_flags(_rows([30, 20, 10, 9, 8, 7]))          # 段差2段 → PYRAMID かつ KDP は ONE
    assert f['kdp'] == 'ONE' and f['PYRAMID'] and not f['RADIAL']
    f = k.shape_flags(_rows([30, 20, 19.5, 19, 18.5, 10]))   # 1頭が抜けて相手が平ら
    assert f['RADIAL'] and f['kdp'] == 'ONE'
    f = k.shape_flags(_rows([20, 19, 10, 9, 8, 7]))
    assert f['TWO_PILLARS'] and f['kdp'] == 'TWO'


def test_unknowns_are_not_invented():
    f = k.shape_flags(_rows([20, 19, 18, 17, 16, 10], bta=[None] * 6))
    assert f['NETWORK'] is None and f['SCENARIO'] is None
    assert k.shape_flags(_rows([20, 19, 18])) is None        # 頭数不足は判定しない


def test_scenario_proxy_from_barrier_split():
    f = k.shape_flags(_rows([20, 19, 18, 17, 16, 10], bta=[3, -3, 0, 3, 0, 0]))
    assert f['SCENARIO'] is True


def _cal_row(g0, win_rank, ranks=None, fav=None):
    return {'gaps': [g0, 1.0, 1.0, 1.0], 'winner_win_rank': win_rank,
            'top3_win_ranks': ranks or [win_rank, 9, 10], 'top3_pops': [fav, None, None]}


def test_gap_calibration_bins_use_kdp_threshold():
    rows = [_cal_row(1.0, 1, [1, 2, 3], 1), _cal_row(5.0, 4, [4, 1, 2]), _cal_row(9.0, 1, [1, 5, 2], 2)]
    cal = k.gap_calibration(rows)
    g12 = {(b['lo'], b['hi']): b for b in cal['g12']}
    assert g12[(0.0, 2.0)]['top1_wins'] == 1 and g12[(0.0, 2.0)]['top3_exact_set'] == 1 and g12[(0.0, 2.0)]['fav_wins'] == 1
    assert g12[(2.0, k.GAP)]['n'] == 0
    assert g12[(k.GAP, 2 * k.GAP)]['top1_wins'] == 0 and g12[(k.GAP, 2 * k.GAP)]['top2_both_in3'] == 1
    assert g12[(2 * k.GAP, float('inf'))]['top1_in3'] == 1
    assert sum(b['n'] for b in cal['g23']) == 3                 # 2位−3位は全て 1.0 の幅に入る


def test_gap_win_test_direction_and_degenerate():
    sep = [_cal_row(10.0 + i, 1) for i in range(15)] + [_cal_row(0.5, 3) for _ in range(15)]
    t = k.gap_win_test(sep, n_perm=500)
    assert t['diff'] > 0 and t['p_one_sided'] < 0.01
    assert k.gap_win_test([_cal_row(1.0, 2) for _ in range(5)]) is None   # 1位が一度も勝たない → 判定しない
    md = k.calibration_md(sep)
    assert '並べ替え検定' in md and '1位−2位' in md


def test_forward_md_marks_missing_candidates():
    md = k.forward_md({'AXIS2_CLOSE': None, 'EXACT_2HEAD': {'registered': '2026-12-12T20:13+09:00', 'strata': {
        'SPLIT': {'n': 2, 'differs': 1, 'base_stake': 6000, 'base_return': 0, 'cand_stake': 6000,
                  'cand_return': 9000, 'base_trio': 0, 'cand_trio': 1}}}})
    assert '比較中でない' in md and '+3,000円' in md and '割れる' in md
