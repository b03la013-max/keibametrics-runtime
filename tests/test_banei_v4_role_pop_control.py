"""役割と同じ頭数を人気順に選んだ対照（ChatGPT 司令部 ばんえい 12/29 全12R独立反省、証拠のみ）。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import review  # noqa: E402

ROWS = [{'no': 1, 'role_w': 'STRONG', 'role_p2': True, 'role_p3': True, 'pop': 3},
        {'no': 2, 'role_w': 'STRONG', 'role_p2': True, 'role_p3': True, 'pop': 1},
        {'no': 3, 'role_w': None, 'role_p2': True, 'role_p3': True, 'pop': 4},
        {'no': 4, 'role_w': None, 'role_p2': False, 'role_p3': False, 'pop': 2}]


def test_pop_control_same_size():
    c = review.role_set_coverage(ROWS, [4, 3, 1])
    # W は2頭 {1,2}、人気順の2頭は {2,4} → 勝ち馬4は人気順だけが捕捉
    assert c['role_w']['hit'] is False and c['role_w']['pop_hit'] is True
    # P2 は3頭 {1,2,3}、人気順3頭 {2,4,1} → 2着3は役割だけが捕捉
    assert c['role_p2']['hit'] is True and c['role_p2']['pop_hit'] is False
    assert c['role_p3']['hit'] is True and c['role_p3']['pop_hit'] is True


def test_no_pop_keeps_old_shape():
    rows = [{k: v for k, v in r.items() if k != 'pop'} for r in ROWS]
    c = review.role_set_coverage(rows, [4, 3, 1])
    assert 'pop_hit' not in c['role_w']


def test_missing_pop_ranked_last():
    rows = [dict(r) for r in ROWS]
    rows[3]['pop'] = None
    c = review.role_set_coverage(rows, [4, 3, 1])
    assert c['role_w']['pop_hit'] is False   # 人気不明の4は人気順の2頭 {2,1} に入らない


def test_summary_counts_pop_races_only():
    revs = [{'role_coverage': review.role_set_coverage(ROWS, [4, 3, 1]), 'top2_gap': None, 'honmei_finish': None},
            {'role_coverage': review.role_set_coverage([{k: v for k, v in r.items() if k != 'pop'} for r in ROWS],
                                                       [1, 2, 3]), 'top2_gap': None, 'honmei_finish': None}]
    s = review.coverage_summary(revs)
    assert s['role_w']['races'] == 2 and s['role_w']['pop_races'] == 1
    assert s['role_w']['pop_hit_rate'] == 1.0 and s['role_w']['role_hit_on_pop_races'] == 0.0
