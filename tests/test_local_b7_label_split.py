import copy
import json
from datetime import date

from runtime.local_autopilot import label_split as ls


def test_bands():
    assert [ls.gate_band(i, 12) for i in (1, 4, 5, 8, 9, 12)] == ['内', '内', '中', '中', '外', '外']
    assert [ls.gate_band(i, 7) for i in (1, 2, 3, 5, 6, 7)] == ['内', '内', '中', '中', '外', '外']
    assert ls.gate_band(13, 12) is None and ls.gate_band(None, 12) is None
    assert ls.early_band({'content_positions': [1, 2], 'field_size': 12}) == '前'
    assert ls.early_band({'content_positions': [10], 'field_size': 12}) == '後'
    assert ls.early_band(None) == 'NONE' and ls.early_band({'content_positions': []}) is None
    assert ls.dist_band(1400, {'distance': 1600}) == '短縮' and ls.dist_band(1450, {'distance': 1400}) == '同'
    assert ls.dist_band(1800, {'distance': 1500}) == '延長'
    lab = ls.horse_labels({'no': 1}, 10, [{'date': '26.11.20', 'distance': 1600}], date(2026, 12, 3), 1400)
    assert lab == {'GATE': '内', 'EARLY': None, 'INTV': '<=14', 'DIST': '短縮'}


def test_split_flag_needs_n_and_opposite_sides():
    assert ls.split_flag({'n': 40, 'ae_win': 0.8, 'ae_top3': 1.2}) == 'PARTNER_TYPE'
    assert ls.split_flag({'n': 40, 'ae_win': 1.3, 'ae_top3': 0.85}) == 'HEAD_TYPE'
    assert ls.split_flag({'n': 29, 'ae_win': 0.8, 'ae_top3': 1.2}) is None
    assert ls.split_flag({'n': 40, 'ae_win': 0.95, 'ae_top3': 1.2}) is None        # win gap < 0.10
    assert ls.split_flag({'n': 40, 'ae_win': 1.2, 'ae_top3': 1.2}) is None


def _pred():
    rk = [{'no': i + 1, 'p_win': (8 - i) / 28, 'role': '×'} for i in range(7)]
    prior = {str(i + 1): [{'date': '26.11.20', 'distance': 1600, 'field_size': 7, 'content_positions': [i + 1]}] for i in range(7)}
    return {'ranking': rk, 'prior_runs': prior, 'race_cond': {'distance': 1400}}


def test_race_rows_input_untouched_and_expectations_sum():
    pred = _pred()
    before = copy.deepcopy(pred)
    rows = ls.race_rows(pred, [7, 6, 5, 1], date(2026, 12, 3))
    assert pred == before
    assert abs(sum(r['p_win'] for r in rows) - 1) < 1e-9 and abs(sum(r['p_top3'] for r in rows) - 3) < 1e-9
    assert rows[6]['labels']['GATE'] == '外' and rows[6]['labels']['EARLY'] == '後' and rows[6]['won']


def test_daily_files_flags_and_no_production_effect(tmp_path):
    dd = tmp_path / '2026-12-03'
    dd.mkdir()
    bf = tmp_path / 'backfill' / 'results' / '2026-12-03'
    bf.mkdir(parents=True)
    for k in range(1, 9):   # outer gate (6, 7): always 2nd/3rd, never wins
        (dd / f'OHI_{k:02d}.json').write_text(json.dumps({'prediction': _pred()}))
        (bf / f'OHI_{k:02d}.json').write_text(json.dumps({'result': {'order': [1, 7, 6, 2]}}))
    (dd / 'OHI_99.json').write_text(json.dumps({'prediction': _pred()}))            # no result -> skipped
    o = ls.write_daily(dd)[0]['day']
    assert o['races'] == 8 and o['runners'] == 56
    g = o['labels']['GATE']['外']
    assert g['n'] == 16 and g['wins'] == 0 and g['top3'] == 16 and g['split'] is None   # n < 30
    assert 'NONE' in o['production_effect'] and o['prereg']['registered'] == '2026-12-04'
    assert '1着率と3着内率' in (dd / 'review' / 'label_split.md').read_text()
    for k in range(9, 17):   # 16 races -> n=32
        (dd / f'OHI_{k:02d}.json').write_text(json.dumps({'prediction': _pred()}))
        (bf / f'OHI_{k:02d}.json').write_text(json.dumps({'result': {'order': [1, 7, 6, 2]}}))
    o = ls.write_daily(dd)[0]['day']
    assert o['labels']['GATE']['外']['split'] == 'PARTNER_TYPE'
    assert any(f['label'] == 'GATE' and f['value'] == '外' for f in o['flags'])
