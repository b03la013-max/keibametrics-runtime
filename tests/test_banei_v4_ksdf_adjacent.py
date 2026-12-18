"""KSDF-BAN (p) 隣どうしの馬番の組（記録のみ）：点数不変・三連単を支える三連複の閉包・役割・穴印を守る・配当の集計。"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import ksdf_adjacent as a  # noqa: E402
import tickets  # noqa: E402


def _rc(order=(3, 1, 4, 2, 5, 6, 7, 8, 9), top=(0, 1, 2)):
    return {'key': ('20260101', 1), 'rows': [{'no': i + 1, 'pop': p} for i, p in enumerate(order)], 'top': list(top)}


def test_swap_keeps_points_closure_roles_and_adjacency():
    for asi in (85, 70, 55, 40):
        ev = a._pop_eval(_rc(), asi, 30)
        tk = tickets.compile_race(ev)
        rows = {r['no']: r for r in ev['rows']}
        trio, exact, ea = a.adjacent_exacta(tk['trio'], tk['exact'], rows)
        assert len(trio) + len(exact) + len(ea) == tk['points'] <= 30 and 0 < len(ea) <= a.K
        assert all(abs(x - y) == 1 for x, y in ea)
        assert 'FAIL' not in tickets.exacta_gates(trio, exact, ea, rows).values()


def test_hole_mark_horse_is_not_dropped():
    rows = {n: {'win_rank': n, 'place_rank': n, 'role_w': n <= 2, 'role_p2': n <= 4} for n in range(1, 10)}
    trio = [(1, 2, 3), (1, 2, 4), (1, 2, 9)]
    assert (1, 2, 9) in a.adjacent_exacta(trio, [], rows, (9,), 1)[0]
    assert (1, 2, 9) not in a.adjacent_exacta(trio, [], rows, (), 1)[0]


def test_payout_study_is_return_per_100_yen():
    pb = {('20260101', 1): {'馬複払戻金（円）': '800', '馬単払戻金（円）': '1600', '３連複払戻金（円）': '', '３連単払戻金（円）': ''}}
    out = a.payout_study([_rc()], pb)
    assert out['馬複'] == (100.0, 0.0) and out['馬単'] == (100.0, 0.0) and out['３連複'] is None


def test_adjacent_ratio_counts_neighbours_after_scratch():
    rows = [{'no': n, 'odds': 5.0} for n in (1, 2, 4, 5, 8, 9)]
    obs, exp, var = a.adjacent_ratio(rows, {2, 4, 9})
    assert obs == 1 and abs(exp - 5 * 3 / 15) < 1e-9 and var > 0        # 同じ強さなら隣5組×（3組/15組）


def test_definition_frozen_before_next_meeting():
    assert a.K == 6 and a.DEFINED_AT < a.FORWARD_FROM and np.isfinite(a.boot90({'d': 1.0})[0])
