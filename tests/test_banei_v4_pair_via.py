"""Drive 精読 n347（地方 12/08 全47R反省、LOCAL 2a4bdb24）の ban 接続：
1-2着の組の被覆を、馬単券・三連単のみ・三連複のみに分けて記録する（証拠のみ、券面・点数は不変）。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import review  # noqa: E402


def test_pair_via_exacta_first():
    tk = {'exacta': [[3, 5]], 'exact': [[3, 5, 1]], 'trio': [[1, 3, 5]]}
    assert review.pair_via(tk, 3, 5) == 'EXACTA'


def test_pair_via_trifecta_only_is_not_exacta_hit():
    tk = {'exacta': [[5, 3]], 'exact': [[3, 5, 1]], 'trio': [[1, 3, 5]]}
    assert review.pair_via(tk, 3, 5) == 'TRIFECTA_ONLY'


def test_pair_via_trio_only_and_none():
    tk = {'exact': [[5, 3, 1]], 'trio': [[1, 3, 5]]}
    assert review.pair_via(tk, 3, 5) == 'TRIO_ONLY'
    assert review.pair_via({'exact': [], 'trio': [[1, 2, 4]]}, 3, 5) is None
    assert review.pair_via({'exact': [], 'trio': []}, 3, 5) is None
