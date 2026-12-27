"""HQ3 BAN035（2026-12-27）：exact_cond_study.evaluate の分母を票種ごとに明示（記録のみ）。"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import exact_cond_study  # noqa: E402


def _race(day, key, exact):
    nos = [1, 2, 3, 4]
    X = np.array([[0.0, 1.0], [0.0, 0.5], [0.0, 0.2], [0.0, 0.1]])
    return {'day': day, 'key': key, 'nos': nos, 'X': X, 'order': [1, 2, 3],
            'exact': exact, 'universe': [(1, 2, 3), (1, 3, 2)], 'pool': [(1, 2, 3), (1, 3, 2)],
            'grid_pair': [(1, 2)]}


def test_exacta_counts_zero_point_races_with_own_denominator():
    cfg = exact_cond_study.shared_config()
    races = [_race('2026-12-21', 'R01', [(1, 2, 3)]), _race('2026-12-21', 'R02', [])]
    acc = exact_cond_study.evaluate(races, cfg, {})
    assert acc['races'] == 1                     # 三連単の分母（0点を除く）
    assert acc['exacta_races'] == 2              # 馬単の分母（0点も含む）
    assert acc['exact_zero_point_races'] == 1
    assert acc['exacta_races'] == acc['races'] + acc['exact_zero_point_races']
    assert acc['exacta_hit_grid'] <= acc['exacta_races']
    assert acc['exact_hit_base'] == 1
