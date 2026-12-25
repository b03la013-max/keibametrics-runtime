import json

from runtime.local_autopilot import daily_audit as da


def test_settle_orders_sets_refunds_and_dead_heats():
    t = lambda b, *n: {'bet_type': b, 'selection': list(n)}
    pay = {'EXACTA': {'9-4': 4910, '9-8': 360}, 'TRIO': {'4-8-9': 700}, 'TRIFECTA': {'9-8-4': 3480}}
    assert da.settle([t('EXACTA', 9, 8), t('EXACTA', 8, 9), t('TRIO', 9, 4, 8), t('TRIFECTA', 9, 8, 4)], pay, set()) == (400, 4540)
    assert da.settle([t('EXACTA', 9, 8), t('EXACTA', 9, 6)], pay, {6}) == (100, 360)


def _day(tmp_path, paid, log, check10=True, sent='2026-12-22T10:30:00Z'):
    d = tmp_path / '2026-12-22'
    (d / 'formal').mkdir(parents=True)
    r = {'status': 'POSTRESULT_DIAGNOSTIC', 'post_current': '2026-12-22T20:50:00+09:00', 'review': {'x': 1},
         'formal': {'status': 'SIGNED_FINAL', 'delivery': {'USER_DELIVERY_SENT': sent, 'READBACK_VERIFIED': True}},
         'formal_settlement': {'effective_invest': 100, 'payout': paid}}
    if check10:
        r['check10'] = {'started_at': '2026-12-22T20:40:05+09:00', 'decision': 'KEEP_REVISION_1'}
    (d / 'queue.json').write_text(json.dumps({'races': {'NGY_12': r}}))
    (d / 'NGY_12.result.json').write_text(json.dumps({'payouts': {'EXACTA': {'7-8': 500}}, 'corners': [['4', '7,8']]}))
    (d / 'formal' / 'NGY_12.summary.json').write_text(json.dumps({'tickets': [{'bet_type': 'EXACTA', 'selection': [7, 8]}]}))
    (d / 'autopilot_log.txt').write_text(log)
    return d


def test_clean_day_has_no_p0(tmp_path):
    a = da.audit(_day(tmp_path, 500, '20:39:00 TICK\n20:55:00 TICK\n'))
    assert a['p0'] == [] and a['total']['pfs'] == 500.0


def test_worker_gap_missing_check_and_wrong_settlement_are_p0(tmp_path):
    a = da.audit(_day(tmp_path, 400, '20:19:00 KRS\n22:48:02 TICK\n', check10=False))
    kinds = {x['kind'] for x in a['p0']}
    assert kinds == {'発走10分前の確認なし', '自動実行の空白', '精算の不一致'}
    assert '（149分）' in da.md(a)


def test_late_delivery_is_p0(tmp_path):
    a = da.audit(_day(tmp_path, 500, '', sent='2026-12-22T11:51:00Z'))
    assert [x['kind'] for x in a['p0']] == ['発走後の配信']


def test_payout_row_without_horse_numbers_is_skipped():      # 12/23: stopped the first live audit
    t = [{'bet_type': 'EXACTA', 'selection': [1, 2]}]
    assert da.settle(t, {'TRIO': {'': 70}, 'EXACTA': {'1-2': 300}}, set()) == (100, 300)


def test_formal_eval_names_the_delivered_points(tmp_path):      # 12/23: 30-point tickets were headed R54_60
    from runtime.local_autopilot import formal_eval as fe
    f = tmp_path / 'formal'
    (f / 'rev2').mkdir(parents=True)
    t = [{'bet_type': 'EXACTA', 'selection': [1, 2]}]
    sm = lambda n, **kw: json.dumps({'status': 'SIGNED_FINAL', 'tickets': t * n, **kw})
    (f / 'URW_06.summary.json').write_text(sm(30, budget_policy={'series': 'B6_ALL30'}))
    (f / 'NGY_05.summary.json').write_text(sm(60))
    (f / 'rev2' / 'NGY_05.summary.json').write_text(sm(30, budget_policy={'series': 'B6_ALL30'}, auto_promotion={'candidate': 'C38'}))
    (tmp_path / 'queue.json').write_text(json.dumps({'races': {'URW_06': {}, 'NGY_05': {'formal_effective': 'rev2'}}}))
    assert fe.delivered_actual(tmp_path) == [['C38', 'B6_ALL30', 30, 1], ['R54', 'B6_ALL30', 30, 1]]


def test_running_queue_wins_over_the_older_file(tmp_path):      # 12/24 大井11R
    d = _day(tmp_path, 500, '')
    q = json.loads((d / 'queue.json').read_text())
    live = json.loads(json.dumps(q['races']))
    q['races']['NGY_12']['review'] = None
    (d / 'queue.json').write_text(json.dumps(q))
    assert [x['kind'] for x in da.audit(d)['p0']] == ['反省なし'] and da.audit(d, live)['p0'] == []


def test_corner_labels_are_counted_as_present(tmp_path):      # 12/24-25: 「4コーナー」 was reported as missing
    d = _day(tmp_path, 500, '')
    p = d / 'NGY_12.result.json'
    p.write_text(json.dumps({**json.loads(p.read_text()), 'corners': [['4コーナー', '7,8']]}))
    a = da.audit(d)
    assert a['last_corner_labels'] == {'4コーナー': 1} and '通過順 1/1R 取得済み（最終コーナーの表記：4コーナー 1R）' in da.md(a)


def test_check10_records_a_corrected_carried_weight(monkeypatch):
    from runtime.local_autopilot import checkpoint10 as c, rakuten as rk
    card = lambda kg: [{'horse_no': n, 'current_jockey': 'J', 'current_body_weight': 400, 'current_load': kg if n == 1 else 54.0} for n in (1, 2, 3)]
    monkeypatch.setattr(c, '_rev1_card', lambda f, k: ('old', 'sha', {}))
    monkeypatch.setattr(rk, 'parse_header', lambda h: {})
    monkeypatch.setattr(rk, 'parse_card', lambda h: (card(54.0 if h == 'old' else 52.0), []))
    monkeypatch.setattr(c, '_consumer_ranking', lambda *a: (['1', '2', '3'], 'h'))
    out = c.compare({}, None, 'URW_09', 'new', None, ['1', '2', '3'])
    assert out['observed']['load_changed'] == {'1': [54.0, 52.0]} and out['material'] is False
