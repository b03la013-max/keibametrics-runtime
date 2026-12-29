"""BAN023 P0（2026-12-27）：ltr_nar.production_compare の対応の不一致を理由別に記録する（比較・推論・昇格は不変）。"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import ltr_nar as L  # noqa: E402


def _rc(nos, names=None, loads=None):
    return {'key': ('20261121', 1), 'top': [0, 1, 2],
            'rows': [{'no': n, 'pop': i + 1, 'load': (loads or {}).get(n, 700), 'fin': i + 1,
                      'name': (names or {}).get(n, f'H{n}'), 'x': [0.0]} for i, n in enumerate(nos)]}


def _rec(nos, names=None, loads=None):
    return {'evaluation': {'rows': [{'no': n, 'name': (names or {}).get(n, f'H{n}'), 'load': (loads or {}).get(n, 700),
                                     'win_rank': i + 1, 'place_rank': i + 1} for i, n in enumerate(nos)]}}


def test_symmetric_pair_has_no_reasons():
    assert L.pair_audit_reasons(_rc([1, 2, 3, 4, 5]), _rec([1, 2, 3, 4, 5])) == []


def test_extra_in_prediction_is_flagged():
    assert L.pair_audit_reasons(_rc([1, 2, 3, 4, 5]), _rec([1, 2, 3, 4, 5, 6])) == ['extra_in_prediction']


def test_missing_dup_name_load_flags():
    why = L.pair_audit_reasons(_rc([1, 2, 3, 4, 5], names={2: 'ア'}, loads={3: 690}),
                               _rec([1, 1, 2, 3, 4], names={2: 'イ'}, loads={3: 700}))
    assert set(why) == {'dup_no_prediction', 'missing_in_prediction', 'name_mismatch', 'load_mismatch'}


def test_nfc_equal_names_not_flagged():
    nfd = '\u30cf\u309a'  # パ（NFD）
    nfc = '\u30d1'
    assert L.pair_audit_reasons(_rc([1, 2, 3, 4, 5], names={1: nfd}), _rec([1, 2, 3, 4, 5], names={1: nfc})) == []


def test_production_compare_records_audit_without_changing_comparison(tmp_path, monkeypatch):
    import challengers
    races = [_rc([1, 2, 3, 4, 5]), dict(_rc([1, 2, 3, 4, 5]), key=('20261122', 1))]
    recs = [('2026-11-21', '1', _rec([1, 2, 3, 4, 5]), {}), ('2026-11-22', '1', _rec([1, 2, 3, 4, 5, 6]), {})]
    monkeypatch.setattr(challengers, 'reference_races', lambda root: recs)
    calls = []
    monkeypatch.setattr(L, 'scores', lambda rc, kind, b: -np.arange(len(rc['rows']), dtype=float))
    monkeypatch.setattr(L, 'race_metrics', lambda rc, u: calls.append(rc['key']) or
                        {'winner_rank': 1, 'winner_top1': 1, 'top3_in_top5': 1, 'second_given_winner_top4': 1,
                         'ex2_bad': 0, 'ex2_clean': 1})
    tab = L.production_compare(races, {'FUND': None, 'MKT': None, 'NOT3': None}, str(tmp_path))
    assert tab['PROD_WIN']['races'] == 2          # 従来どおり片方向の包含で2件とも比較
    assert tab['_pair_audit'] == {'compared': 2, 'compared_with_flags': 1, 'extra_in_prediction': 1}
    json.dumps(tab)
