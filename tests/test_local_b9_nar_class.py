"""B9 (Drive 精読 n367): 地方の近走の格の読み取り補正 GEN:NARCLS（同予算の候補、本番の式は不変）."""
from runtime.local_autopilot import formal_mix, jra_transfer as jt, nar_class as nc
from runtime.local_nar_evidence_candidate import _class_score


def test_production_reader_is_unchanged():
    # the formal reader still scores these as 52 (= C3) or as an S grade: the candidate does not touch it
    assert _class_score('B-2 B B') == (52.0, 'CLASS_UNRESOLVED_CANONICAL_NEUTRAL')
    assert _class_score('金シャチ最終 C')[0] == 52.0
    assert _class_score('C1')[0] == 64.0


def test_fixed_class_rules():
    assert nc.fixed_class('B-2 B B') == (74.0, 'LETTER_MISS')
    assert nc.fixed_class('A-3 A A') == (80.0, 'LETTER_MISS')
    assert nc.fixed_class('A-4') == (80.0, 'LETTER_MISS')          # 4 and over -> the letter's lowest class
    assert nc.fixed_class('B-4組 B B') == (70.0, 'LETTER_MISS')
    assert nc.fixed_class('金シャチ最終 C') == (58.0, 'LETTER_MISS')  # letter only -> mean of C1..C3
    assert nc.fixed_class('師走特別 A A一組') == (84.0, 'LETTER_MISS')
    assert nc.fixed_class('C級サバイバ C級') == (58.0, 'LETTER_MISS')
    assert nc.fixed_class('AB混合 A AB') == (79.0, 'LETTER_MISS')    # mean of the letters A and B
    assert nc.fixed_class('鎌倉記念(S 2歳')[0] == nc.GRADE_UNKNOWN    # the age is no longer read as S2
    for kept in ('C1', 'B1二組 B B1二組', '3歳', 'ハヤテ特別 1200左ダ 3人', ''):
        assert nc.fixed_class(kept)[0] is None


def test_inject_only_misread_nar_starts():
    rows = [{'horse_no': 1, 'starts': [
        {'venue': '水沢', 'race_name': '師走特別 A A一組', 'finish': 3, 'field_size': 10},
        {'venue': 'J京都', 'race_name': 'B-2 B B', 'finish': 3, 'field_size': 10},   # JRA side: left to JRACLS
        {'venue': '盛岡', 'race_name': 'B1 B1 B1', 'finish': 1, 'field_size': 9}]}]
    out, n = nc.inject(rows)
    a, b, c = out[0]['starts']
    assert n == 1 and a['class_score'] == 84.0 and a['class_parse_state'] == 'NAR_CLASS_READ_CORRECTED'
    assert 'class_score' not in b and 'class_score' not in c
    assert 'class_score' not in rows[0]['starts'][0]   # input untouched


def test_narcls_variant_without_data_is_the_champion_rule():
    summ = {'ranking': ['1', '2', '3', '4', '5', '6', '7'],
            'roles': {str(i): ['W', 'P2', 'P3'] if i <= 3 else ['P2', 'P3'] if i <= 6 else ['P3'] for i in range(1, 8)},
            'tickets': [{'bet_type': 'EXACTA', 'selection': [1, 2]}], '_market_order': [7, 1, 2, 3]}
    name = formal_mix.gen_name('NARCLS', v=0)
    assert name == 'GEN:NARCLS:v=0' and nc.params_of(name) == {'v': 0}
    champion = formal_mix.variant_of(summ, 'GEN:WPLUS:add=3')
    assert formal_mix.variant_of(summ, name) == champion
    assert formal_mix.variant_of(dict(summ, _narcls={name: {'error': 'FileNotFoundError'}}), name) == champion
    data = {'ranking': ['7', '1', '2', '3', '4', '5', '6'],
            'roles': {'7': ['W', 'P2', 'P3'], '1': ['W', 'P2', 'P3'], '2': ['W', 'P2', 'P3'], '3': ['P2', 'P3'],
                      '4': ['P2', 'P3'], '5': ['P2', 'P3'], '6': ['P3']},
            'r54': [['EXACTA', [7, 1]]]}
    v = formal_mix.variant_of(dict(summ, _narcls={name: data}), name)
    assert ('EXACTA', [7, 1]) in v
    # the JRACLS slot is not read by NARCLS
    assert formal_mix.variant_of(dict(summ, _jracls={name: data}), name) == champion


def test_jra_transfer_default_injector_unchanged(monkeypatch):
    calls = []

    def fake_run(race, rows, html, fetched):
        calls.append(rows)
        return {'runners': [{'no': 1, 'indices': {'HPI-L': 60.0 if rows and rows[0].get('flag') else 50.0}}]}

    from runtime.local_autopilot import shadow29
    monkeypatch.setattr(shadow29, 'run_production', fake_run)
    stored = {'runners': [{'no': 1, 'indices': {'HPI-L': 55.0}}]}
    inj = lambda rows, p: ([dict(rows[0], flag=True)], 1)
    out, _, n = jt.corrected_full29({}, [{'no': 1}], '', '', stored, {}, injector=inj)
    assert n == 1 and out['runners'][0]['indices']['HPI-L'] == 65.0
    out, _, n = jt.corrected_full29({}, [{'no': 1, 'starts': []}], '', '', stored, {'c0': 70, 'step': 8})
    assert n == 0 and out is stored   # no JRA start -> the frozen Full29 as it was


def test_market_rules_list_includes_narcls():
    from runtime.local_autopilot import data_coverage
    assert 'GEN:NARCLS' in data_coverage.MARKET_RULES
