"""ばんえい司令部3 2026-12-07 非開催日検収 §4（Drive q-1121）: P3 が空のとき券面の組み立ては全馬で代え G-FREEZE は PASS するが、
厳密な役割の組（W×P2×P3）は空になる境界を tickets.compile_race の 'strict_structure' に記録する（記録のみ）。"""
import copy
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import run  # noqa: E402
import tickets  # noqa: E402
from test_banei_v4_owner_20261207 import REAL  # noqa: E402


def _no_p3(ev):
    ev = copy.deepcopy(ev)
    for r in ev['rows']:
        r['role_p3'] = None
    return ev


def test_real_races_pass_structure_only_and_sha_unchanged():
    for d in REAL.values():
        tk = tickets.compile_race(d['ev'])
        s = tk['strict_structure']
        assert run.ticket_sha(tk) == d['sha']
        assert s['status'] == 'PASS-STRUCTURE-ONLY' and not s['p3_fallback_all'] and not s['mismatch']
        assert s['strict_exact'] == s['compiler_exact'] == tk['universe']['exact'] and s['record_only']


def test_p3_empty_is_unresolved_but_g_freeze_and_tickets_unchanged():
    ev = REAL['2026-11-21/R06']['ev']
    base = tickets.compile_race(_no_p3(ev))
    s = base['strict_structure']
    assert s['status'] == 'UNRESOLVED' and s['p3_fallback_all'] and s['strict_exact'] == 0
    assert s['compiler_exact'] > 0 and s['mismatch']
    assert base['gates']['G-FREEZE'] == 'PASS'           # 既存のゲートは変えない（境界を記録するだけ）
    assert base['points'] <= tickets.CAP_TOTAL


def test_minimal_boundaries():
    rows = {1: {'role_p3': None}, 2: {'role_p3': None}, 3: {'role_p3': None}}
    s = tickets.strict_structure(rows, [1], [2], [1, 2, 3], [(1, 2, 3)])
    assert s['status'] == 'UNRESOLVED' and s['mismatch']
    rows[3]['role_p3'] = 'BUY'
    assert tickets.strict_structure(rows, [1], [2], [1, 2, 3], [(1, 2, 3)])['status'] == 'PASS-STRUCTURE-ONLY'
    assert tickets.strict_structure(rows, [1], [1], [1, 2, 3], [])['status'] == 'UNRESOLVED'     # 同じ馬の重複
    assert tickets.strict_structure(rows, [], [2], [1, 2, 3], [])['mismatch'] is False           # W 空は両方空
    assert tickets.strict_structure(rows, [1], [], [1, 2, 3], [])['status'] == 'UNRESOLVED'      # P2 空
