"""B10 n461 時刻差集計（Drive HQ3_LOCAL_CP057 Astra 依頼）：組合せオッズ証拠の要求・受信と T-10・締切・発走の時刻差（証拠のみ）."""
import json

from runtime.local_autopilot import combo_timing as ct

POST = '2026-12-28T16:35:00+09:00'


def race(**kw):
    r = {'post_current': POST, 'check10': {'started_at': '2026-12-28T16:25:20+09:00',
                                           'finished_at': '2026-12-28T16:26:36+09:00'}}
    r.update(kw)
    return r


def combo(rq, rc):
    return {'audit': {'sanrentan': {'requested_at': rq, 'received_at': rc}}}


def test_states():
    assert ct.state(None) == 'NO_RECORD'
    assert ct.state({'kinds': {'sanrentan': 'OK', 'sanrenfuku': 'OK', 'umatan': 'OK'}}) == 'COMPLETE'
    assert ct.state({'kinds': {'sanrentan': 'OK', 'sanrenfuku': 'MISSING'}}) == 'PARTIAL'
    assert ct.state({'kinds': {'sanrentan': 'INVALID'}}) == 'INVALID'
    assert ct.state({'kinds': {}, 'stopped': 'TICK_BUDGET'}) == 'MISSING'
    assert ct.state({'kinds': {}, 'not_started': True}) == 'NOT_STARTED'
    assert ct.state({'error': 'x'}) == 'ERROR'


def test_time_differences_and_after_cutoff():
    row = ct.race_row('OHI_03', race(combo_odds={'kinds': {'sanrentan': 'OK'}, 'stopped': None}),
                      combo('2026-12-28T16:30:00+09:00', '2026-12-28T16:32:10+09:00'))
    assert row['check10_end_to_first_request_s'] == 204.0
    assert row['last_receive_to_cutoff_s'] == -10.0 and row['received_after_cutoff']
    assert row['last_receive_to_post_s'] == 170.0 and row['kinds']['sanrentan']['request_to_receive_s'] == 130.0


def test_missing_times_are_not_guessed():
    row = ct.race_row('K', race(), None)
    assert row['state'] == 'NO_RECORD' and row['check10_end_to_first_request_s'] is None
    assert row['last_receive_to_post_s'] is None and not row['received_after_cutoff']
    row = ct.race_row('K', race(), combo('bad', None))
    assert row['check10_end_to_first_request_s'] is None


def test_write_daily_only_races_after_check10(tmp_path):
    d = tmp_path / '2026-12-28'
    (d / 'odds').mkdir(parents=True)
    q = {'races': {'A': race(combo_odds={'kinds': {}, 'stopped': 'TICK_BUDGET', 'previous': [{}]}),
                   'B': race(), 'C': {'post_current': POST}}}
    (d / 'queue.json').write_text(json.dumps(q))
    (d / 'odds' / 'A.combo.json').write_text('{broken')
    o = ct.write_daily(d)
    assert o['races_with_check10'] == 2 and o['by_state'] == {'MISSING': 1, 'NO_RECORD': 1}
    assert o['by_stop_reason'] == {'TICK_BUDGET': 1} and o['races'][0]['tries'] == 2
    assert (d / 'review' / 'combo_timing.md').read_text().startswith('# 2026-12-28')
