import copy
import json

from runtime.local_autopilot import role_ae as ra


def test_harville_probabilities_sum_correctly():
    p = {1: 0.5, 2: 0.3, 3: 0.2}
    assert abs(sum(ra.p_in_top(p, (h,), 1) for h in p) - 1.0) < 1e-12
    assert abs(sum(ra.p_in_top(p, (h,), 3) for h in p) - 3.0) < 1e-12        # 3 runners: everyone is top 3
    p4 = {1: 0.4, 2: 0.3, 3: 0.2, 4: 0.1}
    assert abs(sum(ra.p_in_top(p4, (h,), 3) for h in p4) - 3.0) < 1e-9
    trios = [(1, 2, 3), (1, 2, 4), (1, 3, 4), (2, 3, 4)]
    assert abs(sum(ra.combo_prob('三連複', c, p4) for c in trios) - 1.0) < 1e-9
    assert abs(ra.combo_prob('馬単', (1, 2), p4) - 0.4 * 0.3 / 0.6) < 1e-12
    assert abs(sum(ra.combo_prob('馬連', c, p4) for c in [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]) - 1.0) < 1e-9


def test_hits():
    order = [3, 1, 2, 4]
    assert ra.combo_hit('ワイド', (1, 3), order) and not ra.combo_hit('ワイド', (1, 4), order)
    assert ra.combo_hit('三連複', (2, 1, 3), order) and ra.combo_hit('馬単', (3, 1), order)
    assert not ra.combo_hit('馬単', (1, 3), order) and ra.combo_hit('馬連', (1, 3), order)
    assert ra.combo_hit('単勝', (3,), order) and ra.combo_hit('三連単', (3, 1, 2), order)


def _pred():
    roles = ['1着候補', '1着候補', '2着候補', '2着候補', '3着候補', '3着候補', '×']
    rk = [{'no': i + 1, 'win': 2.0 + i, 'p_win': (8 - i) / 28, 'role': r} for i, r in enumerate(roles)]
    return {'ranking': rk, 'tickets': [{'k': 'ワイド', 'b': '1-2 / 1-3'}, {'k': '三連複', 'b': '1-2-3 / 1-2-4'}]}


def test_race_rows_input_untouched_and_boundary():
    pred = _pred()
    before = copy.deepcopy(pred)
    runners, tickets, b = ra.race_rows(pred, [1, 7, 2, 3])
    assert pred == before
    assert [r['role'] for r in runners][:2] == ['W', 'W'] and runners[6]['role'] == 'X'
    assert len(tickets) == 4 and sum(t['hit'] for t in tickets) == 1          # only ワイド 1-2
    assert b['ticket_in_last'] is False and b['ticket_out_first'] is False     # 4 out, 5 first outside
    assert b['rank6'] is False and b['rank7'] is True


def test_daily_files_and_no_production_effect(tmp_path):
    dd = tmp_path / '2026-12-03'
    dd.mkdir()
    bf = tmp_path / 'backfill' / 'results' / '2026-12-03'
    bf.mkdir(parents=True)
    (dd / 'OHI_01.json').write_text(json.dumps({'prediction': _pred()}))
    (bf / 'OHI_01.json').write_text(json.dumps({'result': {'order': [1, 2, 3]}}))
    (dd / 'OHI_02.json').write_text(json.dumps({'prediction': _pred()}))           # no result -> skipped
    (dd / 'OHI_03.json').write_text(json.dumps({'race': {}}))                       # no prediction -> skipped
    o = ra.write_daily(dd)[0]['day']
    assert o['races'] == 1 and o['by_role']['W']['wins'] == 1 and o['by_role']['W']['top3'] == 2
    assert o['tickets_all']['hits'] == 3 and o['tickets_all']['hits_over_harville'] > 1
    assert 'NONE' in o['production_effect']
    assert '買った域' in (dd / 'review' / 'role_ae.md').read_text()
