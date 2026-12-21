"""n421 (#819 follow-up, LOCAL CP020): a dead heat pays every winner on the close side and leaves the frozen side
unknown; an empty WIN table is unknown, never a 0 return. Research diagnostic only (no PAPER/formal change)."""
from runtime.local_autopilot import odds_drift as od


def _pred(odds):
    return {'prediction': {'ranking': [{'no': n, 'win': w} for n, w in odds]}}


def _bf(pop):
    return {'rows': [{'number': str(n), 'rank': str(p)} for n, p in pop.items()]}


def _res(order, win):
    return {'order': list(order), 'payouts': {'WIN': win}}


PRED = _pred([(1, 1.5), (2, 3.0), (3, 6.0)])
BF = _bf({1: 1, 2: 2, 3: 3})


def test_dead_heat_counts_the_real_dividend_and_frozen_side_unknown():
    e = od.race_drift(PRED, _res([1, 2, 3], {'1': 110, '2': 170}), BF)
    assert e['w_win'] == {'no': 1, 'hit': True, 'frozen_odds': 1.5, 'return_at_frozen': None,
                          'return_at_close': 110, 'dead_heat': True}
    assert e['winner'] is None   # the single-winner price ratio is not defined for a dead heat
    s = od.summarize([e])
    assert s['w_win']['hits'] == 1 and s['w_win']['dead_heat_n'] == 1
    assert s['w_win']['return_rate_at_close'] == 1.1
    assert s['w_win']['paired_n'] == 0 and s['w_win']['return_rate_at_frozen'] is None


def test_dead_heat_without_w_is_a_miss():
    e = od.race_drift(PRED, _res([2, 3, 1], {'2': 170, '3': 300}), BF)
    assert e['w_win']['hit'] is False and e['w_win']['return_at_close'] == 0 and e['w_win']['return_at_frozen'] == 0


def test_empty_or_invalid_win_table_stays_unknown():
    for win in ({}, {'1': None}, {'x': 120}, {'1': float('nan')}, {'1': 0}):
        e = od.race_drift(PRED, _res([1, 2, 3], win), BF)
        assert e['w_win']['hit'] is None and e['w_win']['return_at_close'] is None, win
    ok = od.race_drift(PRED, _res([2, 1, 3], {'2': 300}), BF)
    s = od.summarize([od.race_drift(PRED, _res([1, 2, 3], {}), BF), ok])
    assert s['w_win']['bets'] == 2 and s['w_win']['hits'] == 0 and s['w_win']['close_unknown_n'] == 1
    assert s['w_win']['return_rate_at_close'] is None and s['w_win']['paired_n'] == 1
    assert s['w_win']['paired_close'] == 0.0
