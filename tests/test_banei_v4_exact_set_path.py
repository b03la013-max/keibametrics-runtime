"""Drive HQ3_BAN_CP042・043（2026-12-28）：三連単の外れを「正解の3頭を1点も買っていない」と「同じ3頭の順違い」に分ける
（review.failure_chain の exact_set、証拠のみ）。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import review  # noqa: E402

ROWS = [{'no': 7, 'role_w': True}, {'no': 2, 'role_p2': True}, {'no': 5, 'role_p3': True}, {'no': 1, 'role_p3': True}]
MARKS = {'7': '◎', '2': '○', '5': '▲', '1': '△'}


def test_hit():
    tk = {'trio': [[2, 5, 7]], 'exact': [[7, 2, 5], [7, 2, 1]]}
    assert review.failure_chain(ROWS, MARKS, tk, [7, 2, 5])['exact_set'] == 'HIT'


def test_same_set_wrong_order():
    tk = {'trio': [[2, 5, 7]], 'exact': [[7, 5, 2], [2, 7, 1]]}
    c = review.failure_chain(ROWS, MARKS, tk, [7, 2, 5])
    assert c['exact_set'] == 'SET_WRONG_ORDER' and c['layers']['TRIO'] and not c['layers']['THIRD']


def test_no_set_even_when_trio_hits():
    # CP043：三連複は当たっていても三連単に3頭の並びが無い例（12/21 10R 型）を分けて数える
    tk = {'trio': [[2, 5, 7]], 'exact': [[7, 2, 1], [7, 1, 2]]}
    c = review.failure_chain(ROWS, MARKS, tk, [7, 2, 5])
    assert c['exact_set'] == 'NO_SET' and c['layers']['TRIO']


def test_no_exact_tickets_and_string_numbers():
    assert review.failure_chain(ROWS, MARKS, {'trio': [[2, 5, 7]], 'exact': []}, [7, 2, 5])['exact_set'] is None
    assert review.exact_set_path([('7', '2', '5')], ('7', '2', '5')) == 'HIT'
    assert review.exact_set_path([('5', '7', '2')], (7, 2, 5)) == 'SET_WRONG_ORDER'
    assert review.exact_set_path([], (7, 2, 5)) is None


def test_existing_layers_unchanged():
    tk = {'trio': [[2, 5, 7]], 'exact': [[7, 2, 5]]}
    c = review.failure_chain(ROWS, MARKS, tk, [7, 2, 1])
    assert c['failed'] == ['TRIO', 'THIRD'] and c['first'] == 'TRIO' and c['exact_set'] == 'NO_SET'
