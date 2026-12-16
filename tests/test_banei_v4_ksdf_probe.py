"""KSDF-BAN の探索（記録のみ）：基準は単勝オッズの Plackett-Luce、組の属性は発走前の値だけ。"""
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import ksdf_probe as k  # noqa: E402


def test_expected_pairs_sum_to_three_and_favour_strong():
    rows = [{'no': i, 'odds': o} for i, o in enumerate([1.5, 3.0, 6.0, 20.0, 50.0], 1)]
    ep = k.expected_pairs(rows, random.Random(0))
    assert abs(sum(ep.values()) - 3.0) < 1e-9
    assert ep[(1, 2)] > ep[(4, 5)]


def test_pair_features_use_only_prerace_values():
    a = {'front_type': 'F', 'load': 600, 'bta': 3, 'win_rank': 1, 'pop': 1}
    b = {'front_type': 'F', 'load': 625, 'bta': -3, 'win_rank': 5, 'pop': 8}
    f = k.pair_features(a, b)
    assert f == {'same_front_type': True, 'load_gap_ge20': True, 'bta_both_pos': False, 'bta_opposite': True,
                 'both_top3_rank': False, 'fav_with_longshot': True}
    assert k.pair_features({}, {}) == {}
