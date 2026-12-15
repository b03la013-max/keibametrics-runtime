"""n350（Drive 精読 B5、司令部20 12/09・12/14・12/15 反省）：統計A/B と市場ミラーの母数の差を Race ID と理由で出す。
記録のみ：券面・本番の点数・評価の採否には触れない。"""
import json
from pathlib import Path

from runtime.local_autopilot import robustness, stat_model as sm
from tests.test_local_stat_model import _write_day


def test_dataset_lists_dropped_races_with_reason(tmp_path):
    _write_day(tmp_path, '2026-12-15', races=4)
    dd = tmp_path / '2026-12-15'
    (dd / 'OHI_02.result.json').write_text(json.dumps({'order': []}))            # 結果なし
    (dd / 'formal' / 'OHI_03.full29.json').unlink()                              # 29指数の凍結原本なし
    (dd / 'OHI_04.result.json').write_text(json.dumps({'order': [1], 'payouts': {}}))   # 完走1頭
    drops = []
    rows = sm.dataset(tmp_path, drops=drops)
    assert [r.key for r in rows] == ['OHI_01']
    got = {d['key']: d['reasons'] for d in drops}
    assert got['OHI_02'] == ['NO_RESULT_ORDER']
    assert got['OHI_04'] == ['TOO_FEW_FINISHERS']
    assert 'OHI_03' in got
    # 既定（drops なし）の呼び出しは従来どおり
    assert [r.key for r in sm.dataset(tmp_path)] == ['OHI_01']


def test_evaluate_reconciles_every_formal_race_by_id(tmp_path):
    _write_day(tmp_path, '2026-12-15', races=3)
    (tmp_path / '2026-12-15' / 'OHI_03.result.json').write_text(json.dumps({'order': []}))
    ev = sm.evaluate(tmp_path)
    rc = ev['reconcile']
    assert rc['formal_races_considered'] == 3
    assert rc['evaluated'] + rc['excluded_at_evaluation'] + rc['excluded_at_dataset'] == 3
    assert {d['key'] for d in ev['dataset_excluded']} == {'OHI_03'}
    # モデルが無いので評価時の除外に NO_MODEL として Race ID が残る（黙って落とさない）
    assert all('NO_MODEL' in x['reasons'] for x in ev['excluded'])
    text = sm.md(ev)
    assert '母数の照合' in text and '2026-12-15:OHI_03（NO_RESULT_ORDER）' in text


def test_market_mirror_missing_reason_and_ids():
    t = [{'bet_type': 'EXACTA', 'selection': [1, 2], 'stake': 100}]
    pay = {'EXACTA': {'1-2': 500}}
    ok = robustness.race(t, [1, 2, 3], pay, mirror={'model_order': [1, 2, 3], 'pop_order': [2, 1, 3]})
    no_pop = robustness.race(t, [1, 2, 3], pay, mirror=None)
    out_map = robustness.race([{'bet_type': 'EXACTA', 'selection': [1, 9], 'stake': 100}], [1, 2, 3], pay,
                              mirror={'model_order': [1, 2], 'pop_order': [2, 1]})
    assert ok['market_mirror'] and ok['market_mirror_missing'] is None
    assert no_pop['market_mirror_missing'] == 'NO_PREPOST_POPULARITY'
    assert out_map['market_mirror_missing'] == 'HORSE_NOT_IN_RANK_MAP'
    a = robustness.aggregate([ok, None, no_pop, out_map], keys=['d:A', 'd:B', 'd:C', 'd:D'])
    mm = a['market_mirror_missing']
    assert mm['races'] == 2 and mm['of'] == 3
    assert mm['list'] == [{'race': 'd:C', 'reason': 'NO_PREPOST_POPULARITY'},
                          {'race': 'd:D', 'reason': 'HORSE_NOT_IN_RANK_MAP'}]
    assert '市場ミラー対象外 2/3R' in robustness.line(a)
    # keys なしの従来呼び出しも動く
    assert robustness.aggregate([ok, no_pop])['market_mirror_missing']['races'] == 1


def test_tickets_unchanged_by_the_audit():
    t = [{'bet_type': 'EXACTA', 'selection': [1, 2], 'stake': 100}]
    before = json.dumps(t)
    robustness.race(t, [1, 2, 3], {'EXACTA': {'1-2': 500}}, mirror=None)
    assert json.dumps(t) == before
