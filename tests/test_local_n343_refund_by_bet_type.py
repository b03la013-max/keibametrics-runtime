"""n343（Drive 精読 B5、2026-12-07 全48R反省）: 券種別の返還額と返還後の有効投資・PFS（証拠のみ）。"""
from runtime.local_autopilot import robustness as R


def T(bt, sel, stake=100):
    return {'bet_type': bt, 'selection': sel, 'stake': stake}


PAY = {'TRIO': {'2-4-9': 1190}, 'EXACTA': {'2-4': 900}}


def test_refund_is_removed_from_effective_stake_per_bet_type():
    r = R.race([T('EXACTA', [2, 4]), T('EXACTA', [2, 5]), T('TRIO', [2, 4, 9]), T('TRIO', [2, 5, 9])],
               [2, 4, 9], PAY, gone={5})
    ex, tr = r['by_bet_type']['EXACTA'], r['by_bet_type']['TRIO']
    assert ex['stake'] == 200 and ex['refund'] == 100 and ex['effective_stake'] == 100
    assert ex['pfs'] == 450.0 and ex['pfs_effective'] == 900.0
    assert tr['refund'] == 100 and tr['pfs_effective'] == 1190.0
    assert r['low_payout']['break_even_multiple'] == 2.0      # 返還後 200円


def test_refunded_ticket_is_never_counted_as_payout():
    pay = {'EXACTA': {'2-5': 3000}}
    r = R.race([T('EXACTA', [2, 5])], [2, 4, 9], pay, gone={5})
    assert r['by_bet_type']['EXACTA']['payout'] == 0
    assert r['by_bet_type']['EXACTA']['effective_stake'] == 0
    assert r['by_bet_type']['EXACTA']['pfs_effective'] is None


def test_without_gone_columns_match_previous_behaviour():
    r = R.race([T('EXACTA', [2, 4]), T('EXACTA', [2, 5])], [2, 4, 9], PAY)
    ex = r['by_bet_type']['EXACTA']
    assert ex['refund'] == 0 and ex['effective_stake'] == ex['stake'] and ex['pfs_effective'] == ex['pfs']


def test_aggregate_and_line_show_refund_only_when_present():
    a = R.aggregate([R.race([T('EXACTA', [2, 4]), T('EXACTA', [2, 5])], [2, 4, 9], PAY, gone={5}),
                     R.race([T('EXACTA', [2, 4])], [2, 4, 9], PAY)])
    ex = a['by_bet_type']['EXACTA']
    assert ex['stake'] == 300 and ex['refund'] == 100 and ex['refund_races'] == 1 and ex['effective_stake'] == 200
    assert ex['pfs_effective'] == 900.0
    assert '返還 100円・1R' in R.line(a)
    b = R.aggregate([R.race([T('EXACTA', [2, 4])], [2, 4, 9], PAY)])
    assert '返還' not in R.line(b)
