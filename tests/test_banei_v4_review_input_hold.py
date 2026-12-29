"""Drive HQ3_BAN_CP065（B66_REVIEW_HOLD.patch）：反省会で買った券種の払戻表が無い・空・壊れているとき、
払戻0として扱ったり TypeError / AttributeError で日報全体を落としたりせず、その競走を入力保留にする。
保留中は日報・期間集計を確定しない（部分集合で上書きしない）。原本が直れば再実行で保留が解ける。
反省会の記録のみ：精算・配信状態・券面・点数には影響しない。"""
import json
import os
import sys
from datetime import datetime, timedelta

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
sys.path.insert(0, os.path.dirname(__file__))
import run  # noqa: E402
import review  # noqa: E402
from test_banei_v4_autopilot import FakeReader  # noqa: E402


def test_valid_review_table_rules():
    ok = review._valid_review_table
    assert ok({'1-2-3': 1500}, 'trio') and ok({'3-1-2': 9000}, 'exact') and ok({'2-1': 800}, 'exacta')
    assert not ok({}, 'trio')                       # 明示の空表は払戻0の証拠にならない
    assert not ok(None, 'exact')
    assert not ok({'1-2-3': '1500'}, 'trio')        # 文字列金額
    assert not ok({'1-2-3': 0}, 'trio') and not ok({'1-2-3': True}, 'trio')
    assert not ok({'1-1-3': 1500}, 'exact')         # 番号の重複
    assert not ok({'3-1-2': 1500}, 'trio')          # 三連複は昇順
    assert not ok({'1-2': 800}, 'exact')            # 桁数違い


def test_random_same_points_does_not_raise_on_string_or_null_table():
    tk = {'trio': [[1, 2, 3]], 'exact': [[1, 2, 3]]}
    r = review.random_same_points(tk, {'TRIO': {'1-2-3': 500}, 'TRIFECTA': {'1-2-3': '9000'}}, 8)
    assert r['expected_payout'] is None and r['actual_payout'] is None
    assert r['by_kind']['exact'] == {'points': 1, 'combos': 336, 'expected': None, 'actual': None}
    r = review.random_same_points(tk, {'TRIO': None, 'TRIFECTA': {'1-2-3': 9000}}, 8)
    assert r['expected_payout'] is None and r['by_kind']['exact']['actual'] == 9000


def _day(tmp_path, monkeypatch):
    day = '2026-11-21'
    out = tmp_path / day
    out.mkdir()
    rd = FakeReader(day)
    q = run.discover(rd, day, out)
    for key in ('01', '02'):
        post = datetime.fromisoformat(q['races'][key]['post'])
        monkeypatch.setattr(run, 'now_jst', lambda post=post: post - timedelta(minutes=20))
        q = run.tick(day, out, rd, {})
    order = list(json.loads((out / 'R01.json').read_text())['tickets']['trio'][0])
    return out, q, order


def _result(out, key, order, payouts):
    run.dump(out / f'R{key}.result.json', {'order': order, 'payouts': payouts, 'stake': 2800, 'return': 1500,
                                          'pfs': 53.6, 'first_failure_layer': 'EXACT', 'effective_revision': 1})


def test_broken_table_holds_the_day_then_clears_on_rerun(tmp_path, monkeypatch):
    out, q, order = _day(tmp_path, monkeypatch)
    good = {'TRIO': {'-'.join(map(str, sorted(order))): 1500}, 'TRIFECTA': {'-'.join(map(str, order)): 9000}}
    _result(out, '01', order, good)
    _result(out, '02', order, None)                 # 払戻表そのものが null（従来は AttributeError）
    for key in ('01', '02'):
        q['races'][key]['state'] = 'SETTLED'
    assert review.daily(out, q) is False
    hold = json.loads((out / 'review' / 'input_hold.json').read_text())
    assert set(hold['held']) == {'02'}
    assert (out / 'review' / 'R01.review.json').exists()          # 正常な競走の反省は続ける
    assert not (out / 'review' / 'daily_summary.json').exists()   # 部分集合の日報は確定しない
    assert review.period(tmp_path) is False
    _result(out, '02', order, good)                 # 原本が直れば再実行で解除
    assert review.daily(out, q)
    assert json.loads((out / 'review' / 'input_hold.json').read_text()) == {'held': {}}
    assert json.loads((out / 'review' / 'daily_summary.json').read_text())['races'] == 2


def test_empty_table_for_bought_kind_is_not_zero(tmp_path, monkeypatch):
    out, q, order = _day(tmp_path, monkeypatch)
    for key in ('01', '02'):
        _result(out, key, order, {'TRIO': {'-'.join(map(str, sorted(order))): 1500}, 'TRIFECTA': {}})
        q['races'][key]['state'] = 'SETTLED'
    assert review.daily(out, q) is False
    held = json.loads((out / 'review' / 'input_hold.json').read_text())['held']
    assert held == {'01': 'UNVERIFIED_TRIFECTA', '02': 'UNVERIFIED_TRIFECTA'}
