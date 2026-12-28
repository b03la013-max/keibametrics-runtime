"""Drive HQ3_BAN_CP044（2026-12-28）：同着で成立着順が複数あるとき、三連単の買い目を払戻表の各成立着順で分類する
（review.exact_set_all、証拠のみ。従来の exact_set は表示着順のまま残す）。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import review  # noqa: E402

ROWS = [{'no': n} for n in (1, 2, 3, 4, 5, 6, 7)]


def run(exact, payouts, order):
    return review.exact_set_all({'exact': exact}, {'payouts': {'TRIFECTA': payouts}, 'order': order}, ROWS,
                                review.exact_set_path)


def test_single_order_matches_legacy():
    r = run([[7, 2, 5]], {'7-2-5': 12340}, [7, 2, 5, 1])
    assert r['status'] == 'CHECKED' and r['best'] == 'HIT' and r['any_hit'] and r['orders'] == 1
    assert r['legacy_order'] == '7-2-5' and r['scope'] == 'ISSUED_EXACT_ONLY'


def test_dead_heat_other_order_only_hits():
    # CP044 の反例：表示順（7-2-5）では順違い、同着の別の成立順（7-5-2）では的中
    r = run([[7, 5, 2]], {'7-2-5': 5000, '7-5-2': 5200}, [7, 2, 5, 1])
    assert r['status'] == 'CHECKED' and r['orders'] == 2
    assert r['by_order'] == {'7-2-5': 'SET_WRONG_ORDER', '7-5-2': 'HIT'}
    assert r['best'] == 'HIT' and r['counts'] == {'HIT': 1, 'SET_WRONG_ORDER': 1, 'NO_SET': 0}
    assert review.exact_set_path([('7', '5', '2')], (7, 2, 5)) == 'SET_WRONG_ORDER'   # 従来値は不変


def test_no_exact_tickets_is_not_a_miss():
    assert run([], {'7-2-5': 100}, [7, 2, 5]) == {'status': 'NO_EXACT_TICKETS', 'best': None}


def test_hold_on_bad_inputs():
    assert run([[7, 2, 5]], {}, [7, 2, 5])['status'] == 'HOLD'                       # 払戻表なし
    assert run([[7, 2, 5]], {'7-2-5': 0}, [7, 2, 5])['reason'] == 'PAID_ORDER'       # 払戻0
    assert run([[7, 2, 9]], {'7-2-5': 100}, [7, 2, 5])['reason'] == 'TICKET_EVIDENCE'  # 出走表にない馬番
    assert run([[7, 2, 5]], {'7-2-5': 100}, [7, 5, 2])['reason'] == 'ORDER_CONFLICT'  # 表示着順が払戻にない
    r = run([[7, 2, 5]], {'7-2-5': 100, '2-7-5': 100}, [7, 2, 5])                   # 1・2着同着は2通りとも成立
    assert r['status'] == 'CHECKED' and r['by_order'] == {'2-7-5': 'SET_WRONG_ORDER', '7-2-5': 'HIT'}
    assert review.exact_set_all(None, {}, ROWS, review.exact_set_path)['status'] == 'HOLD'
    assert review.exact_set_all({'exact': []}, {}, [], review.exact_set_path)['reason'] == 'ROSTER'


def test_incomplete_tie_is_hold():
    # 2・3着同着で3通りの片方だけが払戻表にある形は確認不能
    r = run([[7, 2, 5]], {'7-2-5': 100, '7-5-2': 100, '7-2-6': 100}, [7, 2, 5])
    assert r['status'] == 'HOLD'
