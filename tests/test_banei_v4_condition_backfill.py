"""2026-11-30 反省会（P0）: 11/29 の review.json は #535 より前のコードで書かれ（condition・primary なし）、
反省会が card.md だけを作り直したため run.review_stale が働かず、個別条件の成績から 11/29 の 12R が抜けた。
(1) card.md があっても review.json に primary・condition が無ければやり直す、(2) 累計の集計で旧い反省の条件を補う。"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import review  # noqa: E402
import run  # noqa: E402


def test_review_stale_when_card_exists_but_review_is_old(tmp_path):
    q = {'races': {'01': {'state': 'SETTLED'}}}
    rd = tmp_path / 'review'
    rd.mkdir()
    (rd / 'R01.card.md').write_text('# R1\n')
    (rd / 'R01.review.json').write_text(json.dumps({'key': '01', 'proposals': []}))   # 旧コードの反省
    assert run.review_stale(tmp_path, q)
    (rd / 'R01.review.json').write_text(json.dumps({'key': '01', 'primary': 'OK', 'condition': {'class': 'B'}}))
    assert not run.review_stale(tmp_path, q)


def test_backfill_condition_from_race_header(tmp_path):
    (tmp_path / 'R03.json').write_text(json.dumps({'header': {'race_name': '築花菜生誕杯 2歳 D-1', 'post': '15:00'}}))
    rv = {'key': '03', 'moisture_band': 'WET', 'field': 10, 'pfs': 0.0,
          'proposals': [{'id': 'P1:ROLE_P2_MISS', 'level': 'P1'}]}
    out = review.backfill_condition(rv, tmp_path)
    assert out['condition']['class'] == 'D' and out['condition']['age'] == '2歳'
    assert out['condition']['slot'] == 'EARLY' and out['condition']['field_band'] == '10'
    assert out['primary'] == 'P1:ROLE_P2_MISS'
    assert 'condition' not in rv                                     # 元の記録は書き換えない


def test_backfill_keeps_new_reviews_untouched(tmp_path):
    rv = {'key': '01', 'condition': {'class': 'B'}, 'primary': 'OK'}
    assert review.backfill_condition(rv, tmp_path) is rv
    assert review.backfill_condition(None, tmp_path) is None


def test_condition_ledger_counts_backfilled_reviews(tmp_path):
    fin = {str(i): {'in_role': True} for i in (1, 2, 3)}
    base = {'moisture_band': 'WET', 'field': 9, 'pfs': 0.0, 'proposals': [], 'finishers': fin,
            'trio_hit': False, 'exact_hit': False, 'honmei_finish': 1, 'stake': 3000, 'return': 0}
    (tmp_path / 'R01.json').write_text(json.dumps({'header': {'race_name': '特別 B2-1', 'post': '18:30'}}))
    led = review.condition_ledger([review.backfill_condition(dict(base, key='01'), tmp_path)])
    assert led['class']['B']['races'] == 1 and led['slot']['MID']['races'] == 1
