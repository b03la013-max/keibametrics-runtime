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
