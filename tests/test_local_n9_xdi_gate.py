"""n9 XDI-G（外部指数上位3頭×内部下位半分の再点検フラグ、B5・証拠のみ）。"""
import json

from runtime.local_autopilot import xdi_gate as X


def pred(rows):
    return {'prediction': {'ranking': rows}}


def RK():
    # internal order 1..8; VMI puts 8 and 7 high; TMI only 3 runners (under MIN_N -> ignored)
    vmi = {1: 60, 2: 58, 3: 50, 4: 49, 5: 48, 6: 47, 7: 59, 8: 70}
    rows = [{'no': n, 'VMI': vmi[n]} for n in range(1, 9)]
    for r in rows[:3]:
        r['TMI'] = 50
    return rows


def test_race_flags_bottom_half_external_top3():
    o = X.race_flags({'ranking': RK()})
    assert o['columns'] == ['VMI'] and o['half'] == 4
    assert [(f['no'], f['internal_rank'], f['external_ranks']) for f in o['flags']] == [(7, 7, {'VMI': 3}), (8, 8, {'VMI': 1})]
    assert o['bottom_half'] == [5, 6, 7, 8]


def test_missing_external_is_not_flagged_and_small_field():
    rows = [{'no': n} for n in range(1, 9)]
    assert X.race_flags({'ranking': rows})['flags'] == []
    assert X.race_flags({'ranking': rows[:3]})['columns'] == []


def test_day_and_summary_with_results(tmp_path):
    d = tmp_path / '2026-12-16'
    d.mkdir()
    (d / 'OHI_01.json').write_text(json.dumps(pred(RK())))
    (d / 'OHI_01.result.json').write_text(json.dumps({'order': [8, 1, 5]}))
    (d / 'OHI_02.json').write_text(json.dumps(pred(RK())))   # no result
    o = X.write_daily(d, tmp_path / 'none')
    s = o['day']
    assert s['races'] == 2 and s['flags'] == 4 and s['settled_races'] == 1
    assert s['flagged_result']['runners'] == 2 and s['flagged_result']['win'] == 1 and s['flagged_result']['top3'] == 1
    assert s['other_bottom_half_result']['runners'] == 2 and s['other_bottom_half_result']['top3'] == 1
    assert s['production_effect'].startswith('NONE')
    assert (d / 'review' / 'xdi_gate.md').read_text().count('XDI-G') == 2
