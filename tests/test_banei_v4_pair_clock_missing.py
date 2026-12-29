"""GUARD03（Drive HQ3_FAMILY_GUARD03 2026-12-27）：pair_clock_audit は発走・凍結が空の対を飛ばしていた
（11/22・23・28・29 の MKT50・BASE 両側の凍結なし48件が時刻不明に入らない）。空を clock_missing として別に数える（記録のみ）。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import registry  # noqa: E402


def _rev(post, fz_b, fz_c, day='2026-11-22'):
    side = lambda fz: {'winner_win_rank': 1, 'top3_in_place5': 1, 'stake': 100, 'return': 0, 'frozen_at': fz}
    return {'day': day, 'post': post, 'shadow': {'BASE': side(fz_b), 'C1': side(fz_c)}}


P, F = '2026-11-22T14:55:00+09:00', '2026-11-22T14:30:00+09:00'


def test_missing_freeze_or_post_is_counted_once_per_pair():
    a = registry.pair_clock_audit([_rev(P, None, None), _rev(P, F, None), _rev(None, F, F), _rev(P, F, F)], 'C1', None)
    assert a['eligible'] == 4
    assert a['clock_missing'] == 3
    assert a['clock_unknown'] == 0 and a['string_vs_instant_diff'] == 0


def test_compare_carries_clock_missing_and_judgement_unchanged():
    revs = [_rev(P, None, None)] * 3
    before = registry._pairs(revs, 'C1', None)
    res = registry.compare(revs, 'C1', None, 1)
    assert res['pair_clock_audit']['clock_missing'] == 3
    assert registry._pairs(revs, 'C1', None) == before
