import json

from runtime.local_autopilot import delivery_ledger as dl, formal_mix, jra_transfer as jt
from runtime.local_nar_evidence_candidate import _class_score


def test_rakuten_jra_abbreviations_are_unresolved_in_production():
    # P0-03 root cause: the formal class table reads only the full 「2勝クラス」; Rakuten prints 「2勝ク」 -> neutral 52 (= C3)
    assert _class_score('3歳上2勝ク 1900右ダ 12人') == (52.0, 'CLASS_UNRESOLVED_CANONICAL_NEUTRAL')
    assert _class_score('C2一')[0] == 58.0


def test_jra_level_reads_rakuten_short_names():
    assert jt.jra_level('3歳未勝利') == 0 and jt.jra_level('2歳新馬') == 0 and jt.jra_level('障害3歳未勝') == 0
    assert jt.jra_level('3歳上1勝ク 1900右ダ 12人') == 1 and jt.jra_level('3歳1勝クラ') == 1
    assert jt.jra_level('4歳上2勝ク') == 2 and jt.jra_level('松戸特別 2400右ダ 8人') == 2
    assert jt.jra_level('欅S 4歳') == 3 and jt.jra_level('ラジオ日本賞') == 3
    assert jt.jra_level('第18回カペ') == 4
    assert jt.jra_level('バレンタイン') is None


def test_inject_only_jra_starts_and_shrinks_heavy_defeats():
    rows = [{'horse_no': 1, 'starts': [
        {'venue': 'J京都', 'race_name': '3歳上2勝ク 1900右ダ 12人', 'finish': 11, 'field_size': 12, 'margin': 3.8},
        {'venue': '名古屋', 'race_name': '名古屋CCヴ A', 'finish': 1, 'field_size': 11, 'margin': 0.0}]}]
    out, n = jt.inject(rows, {'c0': 70, 'step': 8, 'f': 50})
    s0, s1 = out[0]['starts']
    assert n == 1 and s0['class_score'] == 86.0 and s0['class_parse_state'] == 'JRA_CLASS_CONVERTED'
    base = 100 * 1 / 11
    assert abs(s0['finish_score'] - (52 + 0.5 * (base - 52))) < 1e-9 and s0['margin'] == 1.9
    assert 'class_score' not in s1 and 'class_score' not in rows[0]['starts'][0]   # input untouched


def test_jracls_variant_without_data_is_the_champion_rule():
    summ = {'ranking': ['1', '2', '3', '4', '5', '6', '7'], 'roles': {str(i): ['W', 'P2', 'P3'] if i <= 3 else ['P2', 'P3'] if i <= 6 else ['P3'] for i in range(1, 8)},
            'tickets': [{'bet_type': 'EXACTA', 'selection': [1, 2]}], '_market_order': [7, 1, 2, 3]}
    name = formal_mix.gen_name('JRACLS', c0=70, step=8, f=50)
    assert formal_mix.variant_of(summ, name) == formal_mix.variant_of(summ, 'GEN:WPLUS:add=3')
    jc = {'ranking': ['7', '1', '2', '3', '4', '5', '6'], 'roles': {'7': ['W', 'P2', 'P3'], '1': ['W', 'P2', 'P3'], '2': ['W', 'P2', 'P3'],
                                                                   '3': ['P2', 'P3'], '4': ['P2', 'P3'], '5': ['P2', 'P3'], '6': ['P3']},
          'r54': [['EXACTA', [7, 1]]]}
    v = formal_mix.variant_of(dict(summ, _jracls={name: jc}), name)
    assert ('EXACTA', [7, 1]) in v and jt.params_of(name) == {'c0': 70, 'step': 8, 'f': 50}


def test_user_reached_is_record_only_not_a_failure(tmp_path):
    q = {'race_date': '2026-12-01', 'discovered_at': '2026-12-01T07:07:00+09:00', 'races': {'OHI_10': {
        'venue_name': '大井', 'race_no': 10, 'post_current': '2026-12-01T19:30:00+09:00', 'status': 'POSTRESULT_DIAGNOSTIC',
        'source_fetched_at': '2026-12-01T18:40:00+09:00', 'delivered_rev': 'OHI_10.r2',
        'editions': [{'rev': 'OHI_10.r2', 'frozen_at': '2026-12-01T18:45:00+09:00',
                      'delivery': {'COMMITTED': 'x', 'PUSH_VERIFIED': 'x', 'USER_DELIVERY_SENT': '2026-12-01T09:50:00Z',
                                   'DELIVERY_READBACK_VERIFIED': True}}]}}}
    L = dl.build(q, tmp_path)
    r = L['races'][0]
    assert r['paper']['first_failed_stage'] is None and r['first_stop'] is None
    assert r['paper']['states']['USER_REACHED']['required'] is False
    assert L['summary']['paper']['user_reached_owner_confirmed'] == 0      # still recorded
    assert '本人確認 0' not in dl.md(L) and L['owner_receipt_policy'].startswith('OWNER_20261120')


def test_kiep_excludes_static_v11_ordinal_races(tmp_path):
    from runtime.local_autopilot import kiep
    d = tmp_path / '2026-11-16' / 'formal'
    d.mkdir(parents=True)
    for k, cons in (('OHI_10', False), ('OHI_11', True)):
        (d / f'{k}.summary.json').write_text(json.dumps({'ranking': ['1', '2', '3', '4', '5']}))
        (d / f'{k}.result.json').write_text(json.dumps({'order': [1, 2, 3, 4, 5]}))
        (d / f'{k}.full29.json').write_text(json.dumps({'runners': []}))
        (d / f'{k}.static_ledger.json').write_text(json.dumps({'numerical_prediction_consumption': cons}))
    R = kiep.races(tmp_path)
    assert [r['key'] for r in R] == ['OHI_11'] and kiep.EXCLUDED[0][1] == 'OHI_10'
