from runtime.local_autopilot import double_count as dc
from runtime.local_autopilot import venue_rule_gate as g


def _good():
    ev = [{'race_id': f'OHI_{i:02d}', 'date': f'2026-12-0{1 + i % 3}', 'fired': True} for i in range(6)]
    return {'id': 'OHI_OUTER_HEAVY', 'venue': 'OHI', 'inputs': ['frame_no', 'going', 'hist'],
            'mechanism': '大井外回りの重馬場で外枠の先行が残る', 'venue_effect': 0.10, 'other_venue_effect': 0.02,
            'common_failure': False, 'evidence': ev, 'positive_control': {'before': 10, 'after': 10},
            'registered_at': '2026-12-09', 'oos_plan': {'start_date': '2026-12-10', 'min_races': 100},
            'candidate_count_delta': 1, 'utility': {'metric': 'PFS', 'candidate': 1.05, 'production': 0.98,
                                                    'control_same_count': 1.00}}


def _fire(cur, hist):
    return cur['frame_no'] >= 7 and cur['going'] in ('重', '不良')


def test_all_pass_is_candidate_only():
    cases = [({'date': '2026-12-05', 'frame_no': 8, 'going': '重', 'finish': 1}, [{'date': '2026-11-01'}])]
    o = g.check(_good(), _fire, cases)
    assert o['verdict'] == 'CANDIDATE_FOR_OOS'
    assert all(c['status'] == 'PASS' for c in o['conditions'].values())
    assert o['production_effect'].startswith('NONE')
    assert '| V8 |' in g.md(o)


def test_result_input_is_history():
    p = _good()
    p['inputs'] = ['frame_no', 'finish']
    o = g.check(p)
    assert o['conditions']['V1']['status'] == 'FAIL' and o['verdict'] == 'HISTORY'


def test_hindsight_fire_fn_detected():
    def peek(cur, hist):
        return cur.get('finish') == 1
    cases = [({'date': '2026-12-05', 'frame_no': 8, 'going': '重', 'finish': 1}, [])]
    o = g.check(_good(), peek, cases)
    assert o['conditions']['H']['status'] == 'FAIL' and o['verdict'] == 'HISTORY'
    late = [({'date': '2026-12-05', 'frame_no': 8, 'going': '重'}, [{'date': '2026-12-05'}])]
    assert g.hindsight(_good(), _fire, late)[0] == 'FAIL'


def test_single_race_and_count_only_fail():
    p = _good()
    p['evidence'] = [{'date': '2026-12-01', 'fired': True}]
    assert g.v4(p)[0] == 'FAIL'
    p = _good()
    p['utility'].pop('control_same_count')
    assert g.v7(p)[0] == 'FAIL'
    p['candidate_count_delta'] = 0
    assert g.v7(p)[0] == 'PASS'


def test_other_conditions():
    p = _good()
    p['other_venue_effect'] = 0.09
    assert g.v2(p)[0] == 'FAIL'          # same effect elsewhere -> move to common
    p = _good()
    p['positive_control'] = {'before': 10, 'after': 8}
    assert g.v5(p)[0] == 'FAIL'
    p = _good()
    p['oos_plan']['start_date'] = '2026-12-02'
    assert g.v6(p)[0] == 'FAIL'
    p = _good()
    p['utility']['candidate'] = 0.98
    assert g.v8(p)[0] == 'FAIL'
    p = _good()
    p.pop('common_failure')
    assert g.check(p)['verdict'] == 'DIAGNOSTIC'


def _doc(rows):
    return {'prediction': {'ranking': rows}}


def test_ofoi_groups_join_correlated_indices():
    docs = []
    for k in range(6):
        rows = []
        for i in range(8):
            rows.append({'no': i + 1, 'mark': '', 'A': i, 'B': i * 2 + 0.1, 'C': (i * 5 + k) % 8, 'p_win': 0.1})
        docs.append(_doc(rows))
    o = dc.ofoi_groups(docs)
    assert o['nominal'] == 3
    assert o['groups'] == [['A', 'B']]
    assert o['effective'] == 2
    assert 'A-B' in o['linked_pairs']


def test_ofoi_needs_min_races():
    rows = [{'A': i, 'B': i} for i in range(8)]
    o = dc.ofoi_groups([_doc(rows)] * (dc.OFOI_MIN_RACES - 1))
    assert o['groups'] == [] and o['effective'] == 2
