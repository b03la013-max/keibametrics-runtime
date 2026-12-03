import copy
import json

from runtime.capture.keibabook_local_ingest import page_bands
from runtime.local_autopilot import condition_receipt as cr


def test_codes_from_stable_comment_are_codes_only():
    assert cr.codes('○【某師】距離延長はプラスになる。先行できれば。') == ['DIST_LONG']
    assert cr.codes('○（距離短縮） 某師――今回は１２３０メートル戦を使ってみる。') == ['DIST_SHORT']
    assert cr.codes('○【某師】調子は変わりない。ここも良馬場でうまく流れが向いてくれれば。') == ['GOING_DRY?']
    assert cr.codes('○【某師】渋った馬場は苦手なので良馬場で。') == ['GOING_DRY']          # 苦手 flips the going
    assert cr.codes('○【某師】砂を被ると嫌がるので、外め枠が当たってくれたことは好材料。') == ['FRAME_OUTER']
    assert cr.codes('○【某師】内枠では前半の折り合いが難しいので、外枠替わりは好材料だね。') == ['FRAME_OUTER']
    assert cr.codes('○（内枠が…） 某師――この馬もまた内枠の捌きがカギだね。') == []      # concern, not a wanted condition
    assert cr.codes('○【某師】状態は良く楽しみ。') == [] and cr.codes(None) == []
    for t in ('○【某師】外枠歓迎。距離が延びるのはプラス。脚抜きのいい馬場なら。',):
        assert all(c.rstrip('?') in cr.CODES for c in cr.codes(t))


def test_page_bands_carries_codes_not_text():
    race = {'pages': {'厩舎の話': {'tables': [{'cls': 'default danwa', 'rows': [
        ['枠番', '馬番', '馬 名厩舎の話'], ['1', '1', 'A'], ['○【某師】距離短縮は歓迎。良馬場なら。'],
        ['2', '2', 'B'], ['○【某師】状態は良く楽しみ。']]}]}}}
    b = page_bands(race)
    assert b[1]['cond'] == ['DIST_SHORT', 'GOING_DRY?'] and 'cond' not in b[2]
    assert '某師' not in json.dumps(b, ensure_ascii=False)


def _runner(no, dists):
    return {'horse_no': no, 'starts': [{'distance': d} for d in dists]}


def test_receipt_met_not_met_unknown_and_trigger():
    race = {'going': '重', 'distance': 1200}
    runners = [_runner(1, [1400, 1200]), _runner(2, [1200]), _runner(3, []), _runner(4, [1600, 1400, 1200]),
               _runner(5, [1000]), _runner(6, [1200])]
    kb = {1: {'cci': 'STRONG', 'cond': ['DIST_SHORT', 'GOING_DRY?']}, 3: {'cond': ['DIST_LONG']},
          4: {'cond': ['DIST_BACK']}, 6: {'cond': ['FRAME_OUTER', 'GOING_WET?']}}
    before = copy.deepcopy((race, runners, kb))
    o = cr.race_receipt(race, runners, kb, roles=[2, 5, 1])
    assert (race, runners, kb) == before                                   # inputs untouched
    h = o['horses']
    assert [i['status'] for i in h['1']['items']] == ['MET', 'NOT_MET'] and h['1']['reaudit_trigger'] is False
    assert h['3']['items'][0]['status'] == 'UNKNOWN'                       # no prior run: never guessed
    assert h['4']['items'][0]['status'] == 'MET'                           # 1600 -> 1200 seen 3 starts ago
    assert all(i['status'] == 'MET' for i in h['6']['items']) and h['6']['items'][1]['conditional'] is True
    assert o['reaudit_triggers'] == [4, 6]                                 # met and outside W/P2/P3
    assert cr.race_receipt(race, runners, None)['status'] == 'NOT_PROVIDED'
    assert cr.race_receipt(race, runners, {1: {'cci': 'STRONG'}})['status'] == 'NO_COND_CODES'


def test_daily_review_counts_outcomes(tmp_path):
    d = tmp_path / '2026-12-02'
    d.mkdir()
    rc = cr.race_receipt({'going': '良', 'distance': 1400}, [_runner(1, [1200]), _runner(2, [1600]), _runner(3, [1400])],
                         {1: {'cond': ['DIST_LONG']}, 2: {'cond': ['DIST_LONG', 'GOING_DRY']}}, roles=[3, 2, 1])
    (d / 'OHI_01.json').write_text(json.dumps({'prediction': {'ranking': [{'no': 3}, {'no': 1}, {'no': 2}],
                                                              'condition_receipt': rc}}))
    (d / 'OHI_01.result.json').write_text(json.dumps({'order': [1, 3, 5, 2]}))
    (d / 'OHI_02.json').write_text(json.dumps({'prediction': {'ranking': []}}))
    o = cr.write_one(d)
    assert o['races_with_codes'] == 1 and o['races_without_codes'] == 1 and o['items'] == 3
    assert o['by_code']['DIST_LONG']['MET'] == {'n': 1, 'with_result': 1, 'in3': 1}
    assert o['by_code']['DIST_LONG']['NOT_MET'] == {'n': 1, 'with_result': 1, 'in3': 0}
    assert o['met_all']['n'] == 2 and (d / 'review' / 'condition_receipt.md').exists()
