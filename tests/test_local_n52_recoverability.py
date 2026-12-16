"""n52 Recoverability Q_j（KM-Ticket-Constructor Shadow v0.1 第13節、B5・証拠のみ）。"""
from runtime.local_autopilot import robustness as R


def T(bt, sel, stake=100):
    return {'bet_type': bt, 'selection': sel, 'stake': stake}


def test_win_only_tickets_computed_with_pre_race_win_odds():
    r = R.recoverability([T('WIN', [3], 200), T('WIN', [5])], [3, 5, 1, 7], win_odds={3: 2.5, 5: 4.0, 1: 9.0, 7: 20.0})
    assert r['status'] == 'COMPUTED' and r['outcomes'] == 24 and r['known'] == 24
    # 3 が1着: R = 2.5*200 = 500, total 300 → 1.667 ; 5 が1着: 4.0*100 / 300 = 1.333 ; 1 or 7 が1着: 0
    q = {tuple(x['outcome']): x['q'] for x in r['ledger']}
    assert q[(3, 5, 1)] == 1.667 and q[(5, 3, 1)] == 1.333 and q[(1, 3, 5)] == 0.0
    assert r['q_min'] == 0.0 and r['fail_outcomes'] == 12


def test_exotic_without_odds_is_unknown_not_zero():
    r = R.recoverability([T('TRIO', [3, 5, 1])], [3, 5, 1, 7], win_odds={3: 2.5})
    assert r['status'] == 'PARTIAL'        # TRIO が当たらない決着は R=0 で計算できる
    hit = [x for x in r['ledger'] if set(x['outcome']) == {3, 5, 1}]
    assert len(hit) == 6 and all(x['q'] is None for x in hit)
    assert r['q_min'] is None and r['missing'] == {'NO_PRE_RACE_ODDS_TRIO': 6}


def test_exotic_with_odds_and_ordered_types():
    odds = {'TRIO': {'1-3-5': 12.0}, 'EXACTA': {'3-5': 8.0}}
    r = R.recoverability([T('TRIO', [3, 5, 1]), T('EXACTA', [3, 5])], [3, 5, 1, 7], odds=odds)
    q = {tuple(x['outcome']): x['q'] for x in r['ledger']}
    assert r['status'] == 'COMPUTED'
    assert q[(3, 5, 1)] == round((1200 + 800) / 200, 3) and q[(5, 3, 1)] == 6.0 and q[(3, 5, 7)] == 4.0


def test_short_model_order_and_summary_and_race_hook():
    assert R.recoverability([T('WIN', [1])], [1, 2])['reason'] == 'MODEL_ORDER_UNDER_3'
    assert R.recoverability([], [1, 2, 3]) is None
    rec = {'model_order': [3, 5, 1, 7], 'win_odds': {3: 2.5, 5: 4.0}, 'field': 10}
    a = R.race([T('WIN', [3])], [3, 5, 1], {'WIN': {'3': 250}}, recover=rec)
    b = R.race([T('TRIO', [3, 5, 1])], [3, 5, 1], {'TRIO': {'1-3-5': 1200}}, recover=rec)
    assert a['recoverability']['status'] == 'COMPUTED' and b['recoverability']['status'] == 'PARTIAL'
    agg = R.aggregate([a, b], keys=['X1', 'X2'])
    s = agg['recoverability']
    assert s['races'] == 2 and s['status'] == {'COMPUTED': 1, 'PARTIAL': 1}
    assert s['missing_reasons_races'] == {'NO_PRE_RACE_ODDS_TRIO': 1}
    assert 'Recoverability Q（n52' in R.line(agg)
    # 券面・精算の列は recover の有無で変わらない
    c = R.race([T('WIN', [3])], [3, 5, 1], {'WIN': {'3': 250}})
    assert c['recoverability'] is None
    assert {k: v for k, v in a.items() if k != 'recoverability'} == {k: v for k, v in c.items() if k != 'recoverability'}


def test_place_depends_on_field():
    r = R.recoverability([T('PLACE', [1])], [3, 5, 1, 7], field=None)
    assert r['status'] == 'UNKNOWN' and 'UNJUDGEABLE_PLACE' in r['missing']
