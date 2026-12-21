import json

from runtime.local_autopilot import data_coverage as dc


def _doc(n=6, newcomers=0, prior_have=6, bw_have=6, edition='直前版', dup=False):
    nos = list(range(1, n + 1))
    if dup:
        nos[-1] = 1
    rk = [{'no': x, 'bw': (450 if i < bw_have else None)} for i, x in enumerate(nos)]
    prior = {str(x): ([{'finish': 1}] if i < prior_have else []) for i, x in enumerate(range(1, n + 1))}
    return {'edition': edition, 'active_runners': n, 'newcomers': newcomers,
            'prediction': {'ranking': rk, 'prior_runs': prior, 'kametani': {'by_horse': {'1': {'sire': 'X'}}}}}


def _full(n, have):
    return {'production_numerical_summary': {'bloodline_bvi_research': [
        {'runner_id': str(i), 'sire': ('S' if i <= have else None)} for i in range(1, n + 1)]}}


def test_clean_race_has_no_flags():
    c = dc.race_coverage(_doc(), _full(6, 6))
    assert c['prior_rate'] == 1.0 and c['blood_rate'] == 1.0 and c['bw_rate'] == 1.0
    assert c['flags'] == []
    # Kametani dictionary coverage is shown but never flagged
    assert c['kametani_rate'] == round(1 / 6, 4)


def test_newcomers_excluded_from_prior_denominator():
    c = dc.race_coverage(_doc(newcomers=2, prior_have=4), _full(6, 6))
    assert c['prior_rate'] == 1.0 and 'PRIOR_LOW' not in c['flags']
    c = dc.race_coverage(_doc(newcomers=0, prior_have=4), _full(6, 6))
    assert c['prior_rate'] == round(4 / 6, 4) and 'PRIOR_LOW' in c['flags']


def test_missing_sources_stay_unknown_not_zero():
    c = dc.race_coverage(_doc(), None)
    assert c['blood_rate'] is None and 'BLOOD_LOW' not in c['flags']
    d = _doc()
    del d['prediction']['prior_runs']
    assert dc.race_coverage(d, _full(6, 6))['prior_rate'] is None


def test_bw_only_flagged_on_chokuzen_and_dup_no():
    assert 'BW_LOW' in dc.race_coverage(_doc(bw_have=0), _full(6, 6))['flags']
    assert 'BW_LOW' not in dc.race_coverage(_doc(bw_have=0, edition='前日版'), _full(6, 6))['flags']
    assert 'BLOOD_LOW' in dc.race_coverage(_doc(), _full(6, 2))['flags']
    assert 'DUP_NO' in dc.race_coverage(_doc(dup=True), _full(6, 6))['flags']


def test_write_daily_splits_settled_with_and_without_thin(tmp_path):
    d = tmp_path / '2026-12-01'
    (d / 'formal').mkdir(parents=True)
    (d / 'OHI_01.json').write_text(json.dumps(_doc()))
    (d / 'formal' / 'OHI_01.full29.json').write_text(json.dumps(_full(6, 6)))
    (d / 'OHI_01.result.json').write_text(json.dumps({'order': [1, 2, 3], 'pfs': 80.0, 'win_hit': True}))
    (d / 'OHI_02.json').write_text(json.dumps(_doc(bw_have=0)))
    (d / 'formal' / 'OHI_02.full29.json').write_text(json.dumps(_full(6, 6)))
    (d / 'OHI_02.result.json').write_text(json.dumps({'order': [4, 5, 6], 'pfs': 20.0, 'win_hit': False}))
    (d / 'OHI_03.json').write_text(json.dumps(_doc()))          # not settled
    (d / 'queue.json').write_text('{}')                           # not a race file
    o = dc.write_daily(d)
    assert o['races_total'] == 3 and o['flag_counts'] == {'BW_LOW': 1}
    assert o['settled_all'] == {'races': 2, 'pfs_mean': 50.0, 'pfs_n': 2, 'win_rate': 0.5}
    assert o['settled_without_thin']['pfs_mean'] == 80.0
    assert o['settled_thin_only']['win_rate'] == 0.0
    assert o['production_effect'].startswith('NONE')
    assert (d / 'review' / 'data_coverage.md').read_text().count('OHI_02') == 1
    # the race files are not modified
    assert json.loads((d / 'OHI_02.json').read_text()) == _doc(bw_have=0)


def _kb(doc, status='USED', kba=0, tmi=0):
    doc['prediction']['sbo'] = {'keibabook': {'status': status}}
    for i, r in enumerate(doc['prediction']['ranking']):
        r['KBA'] = 55.0 if i < kba else None
        r['TMI'] = 60.0 if i < tmi else None
    return doc


def test_kba_rate_reported_only_when_bands_used_and_never_a_flag():
    c = dc.race_coverage(_kb(_doc(), kba=0, tmi=3), _full(6, 6))
    assert c['kb_status'] == 'USED' and c['kba_rate'] == 0.0 and c['tmi_rate'] == 0.5
    assert c['flags'] == []
    c = dc.race_coverage(_kb(_doc(), status='NOT_PROVIDED', kba=6), _full(6, 6))
    assert c['kb_status'] == 'NOT_PROVIDED' and c['kba_rate'] is None
    assert dc.race_coverage(_doc(), _full(6, 6))['kb_status'] == 'UNKNOWN'


def test_keibabook_summary_detects_all_missing_kba(tmp_path):
    d = tmp_path / '2026-12-01'
    d.mkdir()
    (d / 'OHI_01.json').write_text(json.dumps(_kb(_doc(), kba=0, tmi=6)))
    (d / 'OHI_02.json').write_text(json.dumps(_kb(_doc(), kba=0, tmi=6)))
    (d / 'MIZ_01.json').write_text(json.dumps(_kb(_doc(), status='NOT_PROVIDED')))
    o = dc.write_daily(d)
    kb = o['keibabook']
    assert kb['status_counts'] == {'USED': 2, 'NOT_PROVIDED': 1} and kb['used_races'] == 2
    assert kb['kba_rate_mean'] == 0.0 and kb['tmi_rate_mean'] == 1.0 and kb['kba_all_missing'] is True
    assert 'KBA 全件欠落' in (d / 'review' / 'data_coverage.md').read_text()
    (d / 'OHI_02.json').write_text(json.dumps(_kb(_doc(), kba=3, tmi=6)))
    kb = dc.day(d)['keibabook']
    assert kb['kba_all_missing'] is False and kb['races_with_any_kba'] == 1 and kb['kba_rate_mean'] == 0.25


def test_class_read_labels_unread_and_misread_names():
    assert dc.class_read('猪突猛進(ち B3') == 'OK'
    assert dc.class_read('東京記念 S1') == 'OK'
    for n in ('A-3 A A', 'B-4組 B B', 'C級サバイバ C級', '金シャチ最終 C', 'AB混合 A AB', '神無月特別 A一組'):
        assert dc.class_read(n) == 'LETTER_MISS', n
    assert dc.class_read('2歳-4 2 2歳') == 'AGE_ONLY'
    assert dc.class_read('大井記念競走 4上') == 'NO_CLASS'
    for n in ('鎌倉記念(S 2歳', '佐渡S 3 外1800左芝 13人'):
        assert dc.class_read(n) == 'GRADE_MISREAD', n
    assert dc.class_read('') == 'EMPTY'


def test_class_reads_are_day_level_evidence_and_never_flags(tmp_path):
    doc = _doc()
    doc['prediction']['prior_runs'] = {str(i): [{'race_name': 'A-3 A A', 'venue': '高知'},
                                                {'race_name': '佐渡S 3 外1800', 'venue': 'J新潟'}] for i in range(1, 7)}
    c = dc.race_coverage(doc, _full(6, 6))
    assert c['flags'] == []
    assert c['class_reads'] == {'nar': {'LETTER_MISS': 6}, 'jra': {'GRADE_MISREAD': 6}}
    d = tmp_path / '2026-12-18'
    d.mkdir()
    (d / 'KOC_01.json').write_text(json.dumps(doc))
    o = dc.write_daily(d)
    assert o['class_reading']['races_affected'] == 1 and o['class_reading']['by_venue']['KOC']['rate'] == 1.0
    assert o['flag_counts'] == {}
    assert '近走の格の読み取り' in (d / 'review' / 'data_coverage.md').read_text()


def test_unknown_going_is_listed_for_the_last_edition_only_and_never_a_flag(tmp_path):
    d = tmp_path / '2026-12-18'
    d.mkdir()
    for key, going, bw, ed in (('SON_01', None, 0, '直前版'), ('SON_08', '稍重', 6, '直前版'), ('KSM_01', '不明', 6, '直前版'),
                               ('KAW_01', None, 0, '朝版')):
        doc = _doc(bw_have=bw, edition=ed)
        doc['race'] = {'going': going}
        (d / f'{key}.json').write_text(json.dumps(doc))
    o = dc.day(d)
    g = o['going']
    assert g['unknown_races'] == ['KSM_01', 'SON_01'] and g['races_last_edition'] == 3
    assert g['unknown_without_body_weight'] == 1 and g['unknown_by_venue'] == {'KSM': 1, 'SON': 1}
    assert o['flag_counts'] == {'BW_LOW': 1}                       # the going never becomes a flag
    assert '不明 2R（KSM_01、SON_01）' in dc.md(o)


def _nh_race(root, day, key, newcomers=1, new=(9,), order=(9, 1, 2), odds=None, non_starters=()):
    dd = root / day
    (dd / 'formal').mkdir(parents=True, exist_ok=True)
    nos = list(range(1, 10))
    odds = odds or {n: 10.0 + n for n in nos}
    (dd / f'{key}.json').write_text(json.dumps({'newcomers': newcomers, 'prediction': {
        'ranking': [{'no': n, 'win': odds.get(n)} for n in nos]}}))
    (dd / 'formal' / f'{key}.full29.json').write_text(json.dumps({'runners': [
        {'no': n, 'indices': {k: 52.0 if n in new else 40.0 + n for k in dc.NO_HISTORY_IDX}} for n in nos]}))
    (dd / 'formal' / f'{key}.summary.json').write_text(json.dumps({
        'ranking': [str(n) for n in nos], 'roles': {str(n): ['W', 'P2', 'P3'] if n < 4 else ['P3'] for n in nos}}))
    if order:
        (dd / f'{key}.result.json').write_text(json.dumps({'order': list(order), 'non_starters': list(non_starters)}))


def test_no_history_runner_is_listed_with_rank_odds_and_finish(tmp_path):
    _nh_race(tmp_path, '2026-12-11', 'FNB_01', odds={**{n: 10.0 + n for n in range(1, 9)}, 9: 2.5})
    rows = dc.no_history_scan(tmp_path, '2026-12-11')
    assert [(r['no'], r['formal_rank'], r['odds_rank'], r['finish'], r['roles']) for r in rows] == [(9, 9, 1, 1, ['P3'])]
    s = dc.no_history_summary(rows)
    assert (s['runners'], s['races'], s['lower_third'], s['wins'], s['wins_field_average']) == (1, 1, 1, 1, 0.11)
    assert s['odds_favourites'] == {'runners': 1, 'wins': 1, 'in_W': 0}


def test_no_history_skips_all_new_fields_non_starters_and_later_days(tmp_path):
    _nh_race(tmp_path, '2026-12-10', 'SON_01', newcomers=9, new=tuple(range(1, 10)))      # nobody has a start
    _nh_race(tmp_path, '2026-12-10', 'SON_02', order=(1, 2, 3), non_starters=(9,))          # scratched
    _nh_race(tmp_path, '2026-12-12', 'SAG_01')                                            # after the day asked for
    assert dc.no_history_scan(tmp_path, '2026-12-10') == []


def test_no_history_unknown_odds_and_unsettled_stay_unknown(tmp_path):
    _nh_race(tmp_path, '2026-12-10', 'SON_01', order=(), odds={9: 0.0})
    r, = dc.no_history_scan(tmp_path, '2026-12-10')
    assert r['odds_rank'] is None and r['finish'] is None and r['settled'] is False
    assert dc.no_history_summary([r])['runners'] == 0


def _card_row(no, rider, changed=False):
    cls, extra, pre = ('profile change', '\n class="attention"', '<span>') if changed else ('profile', '', '')
    return (f'<tr class="box{no:02d} "><td class="number">{no}</td><td rowspan="3" class="{cls}">牡4<br>栗毛<br>56.0<br>{pre}'
            f'<a target="_blank" href="https://keiba.rakuten.co.jp/jockey/detail/JOCKEYID/31200"{extra}>{rider}</a>'
            f'<br>【<span class="hot">0.5%</span>】<br>東眞市<br></td></tr>')


def test_jockey_blank_lists_the_rider_the_card_shows():
    html = '<table>' + _card_row(6, '金山昇') + _card_row(7, '山下裕', True) + _card_row(8, '石川倭') + '</table>'
    doc = {'prediction': {'ranking': [{'no': 6, 'jockey': '金山昇'}, {'no': 7, 'jockey': None}, {'no': 8, 'jockey': '石川倭'}]}}
    assert dc.jockey_blank_race(doc, html) == [{'no': 7, 'card_jockey': '山下裕'}]
    assert dc.jockey_blank_race(doc) == [{'no': 7, 'card_jockey': None}]                  # no stored card: unknown stays unknown
    assert dc.jockey_blank_race({'prediction': {'ranking': [{'no': 1, 'win': 3.0}]}}, html) == []   # old record without the column


def test_jockey_blank_is_reported_per_day_and_is_not_a_flag(tmp_path):
    (tmp_path / 'SAG_08.json').write_text(json.dumps({'prediction': {'ranking': [{'no': 7, 'jockey': None}, {'no': 8, 'jockey': '石川倭'}]}}))
    o = dc.day(tmp_path)
    assert o['jockey_blank'] == [{'no': 7, 'card_jockey': None, 'race': 'SAG_08'}]
    assert '騎手が空のまま計算した馬 1頭（1R）' in dc.md(o)
    assert not any('JOCKEY' in k for k in o['flag_counts'])


def test_market_blank_lists_an_idle_market_rule():
    doc = {'prediction': {'ranking': [{'no': 1, 'win': None}, {'no': 2, 'win': None}]}}
    sm = {'revision': 2, 'auto_promotion': {'variant': 'GEN:WPLUS:add=1'}}
    assert dc.market_blank_race(doc, sm) == {'rule': 'GEN:WPLUS:add=1', 'uses_market': True, 'revision': 2,
                                             'card_priced': None, 'active': None}
    assert dc.market_blank_race(doc, {'auto_promotion': None})['uses_market'] is False
    for rule, reads in (('GEN:JRACLS:v=0', True), ('GEN:STATRANK:v=0', True), ('GEN:EXCL:k=3', True),   # n389
                        ('GEN:KRSW:m=2,n=1,p=20', True), ('GEN:KRSCAP:mode=1', False), ('GEN:PYR:v=0', False)):
        assert dc.market_blank_race(doc, {'auto_promotion': {'variant': rule}})['uses_market'] is reads
    assert dc.market_blank_race({'prediction': {'ranking': [{'no': 1, 'win': 2.0}, {'no': 2, 'win': None}]}}, sm) is None
    assert dc.market_blank_race({'prediction': {'ranking': [{'no': 1}]}}, sm) is None      # old record without the column
    assert dc.market_blank_race(doc, None) is None                                         # no formal prediction


def test_market_blank_is_reported_per_day_and_is_not_a_flag(tmp_path):
    (tmp_path / 'MIZ_01.json').write_text(json.dumps({'prediction': {'ranking': [{'no': 1, 'win': None}]}}))
    (tmp_path / 'formal').mkdir()
    (tmp_path / 'formal' / 'MIZ_01.summary.json').write_text(json.dumps({'auto_promotion': {'variant': 'GEN:WPLUS:add=1'}}))
    o = dc.day(tmp_path)
    assert [x['race'] for x in o['market_blank']] == ['MIZ_01'] and o['market_blank'][0]['uses_market']
    assert '人気順が空のまま作った正式版 1R（MIZ_01）' in dc.md(o)
    assert not any('MARKET' in k for k in o['flag_counts'])
