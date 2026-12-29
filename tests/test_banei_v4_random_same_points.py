"""Drive HQ3_BAN_CP064（生成候補から同数を一様に抜く対照）・HQ3_LOCAL_CP099（全合法券からの同数抽出）の読み替え：
同じ点数を全組合せから無作為に選んだときの期待払戻（ヌルモデル、記録のみ、券面・点数は不変）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime' / 'banei_autopilot'))

import review  # noqa: E402


def _tk(trio=(), exact=(), exacta=None):
    d = {'trio': [list(x) for x in trio], 'exact': [list(x) for x in exact]}
    if exacta is not None:
        d['exacta'] = [list(x) for x in exacta]
    return d


def test_expected_is_points_over_combos_times_payout():
    # 10頭：三連複 120通り・三連単 720通り。三連複6点・三連単12点
    tk = _tk(trio=[(1, 2, k) for k in range(3, 9)], exact=[(1, 2, k) for k in range(3, 9)] + [(2, 1, k) for k in range(3, 9)])
    pay = {'TRIO': {'1-2-3': 1200}, 'TRIFECTA': {'2-1-3': 7200}}
    r = review.random_same_points(tk, pay, 10)
    assert r['by_kind']['trio'] == {'points': 6, 'combos': 120, 'expected': 60.0, 'actual': 1200}
    assert r['by_kind']['exact'] == {'points': 12, 'combos': 720, 'expected': 120.0, 'actual': 7200}
    assert r['expected_payout'] == 180 and r['actual_payout'] == 8400 and r['stake'] == 1800


def test_dead_heat_sums_all_paid_combinations_and_exacta():
    tk = _tk(exact=[(1, 2, 3)], exacta=[(1, 2), (2, 1)])
    pay = {'TRIFECTA': {'1-2-3': 6000, '1-2-4': 6000}, 'EXACTA': {'1-2': 900}}
    r = review.random_same_points(tk, pay, 6)            # 三連単 120通り・馬単 30通り
    assert r['by_kind']['exact']['expected'] == 100.0    # 1/120 × 12,000
    assert r['by_kind']['exacta']['expected'] == 60.0    # 2/30 × 900
    assert r['expected_payout'] == 160


def test_missing_or_broken_payout_table_is_none_not_zero():
    tk = _tk(trio=[(1, 2, 3)], exact=[(1, 2, 3)])
    r = review.random_same_points(tk, {'TRIO': {'1-2-3': 500}}, 8)
    assert r['expected_payout'] is None and r['by_kind']['exact']['expected'] is None
    r = review.random_same_points(tk, {'TRIO': {'4-5-6': 'x'}, 'TRIFECTA': {}}, 8)
    assert r['expected_payout'] is None
    assert review.random_same_points(tk, {'TRIO': {}}, 2) is None
    assert review.random_same_points(_tk(), {'TRIO': {}}, 8) is None


def test_summary_uses_only_computable_races():
    revs = [{'random_same_points': {'stake': 3000, 'expected_payout': 2400, 'actual_payout': 6000}},
            {'random_same_points': {'stake': 3000, 'expected_payout': None, 'actual_payout': 0}},
            {'random_same_points': None}, {}]
    s = review.random_same_points_summary(revs)
    assert s == {'races': 1, 'stake': 3000, 'expected_payout': 2400, 'actual_payout': 6000,
                 'expected_pfs': 80.0, 'actual_pfs': 200.0, 'races_missing': 1}
    assert review.random_same_points_summary([{}]) is None
