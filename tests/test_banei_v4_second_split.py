"""2026-12-07 開催の無い日の作業 (k)：2着・3着の独立評価（PRED-SECOND・Head-local P2・Pair-local P3）の影の候補 SECOND_SPLIT。
本番（SECOND_EVAL=None）の順位・役割・券面は変えない。同じ30点上限・毎レース購入・三連複/三連単のまま。"""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import challengers  # noqa: E402
import engine  # noqa: E402
import tickets  # noqa: E402
from test_banei_v4_engine import _race  # noqa: E402
from test_banei_v4_offday_20261202 import _write_day  # noqa: E402

QUEUE = Path(tickets.__file__).with_name('candidates_queue.json')
SPLIT = {'patch': {'SECOND_EVAL': {'second': {'place': 1.0, 'pop': 1.0},
                                   'third': {'place': 1.0, 'pop': 0.5, 'picks': 0.5}}}}


def _ev(cfg=None, race=None):
    with challengers.applied(cfg or {}):
        ev = engine.evaluate(race or _race())
        return ev, tickets.compile_race(ev)


def _order(ev, key):
    return [r['no'] for r in sorted(ev['rows'], key=lambda r: r[key])]


def test_production_off_and_unchanged():
    assert engine.SECOND_EVAL is None
    ev, tk = _ev()
    assert all('second_rank' not in r and 'third_rank' not in r for r in ev['rows'])
    place = _order(ev, 'place_rank')
    assert [n for n in place if next(r for r in ev['rows'] if r['no'] == n)['role_p2']] == \
        [n for n in place if next(r for r in ev['rows'] if r['no'] == n)['place_rank'] <= 6]


def test_split_keeps_win_order_and_same_sizes_and_30_points():
    ev0, tk0 = _ev()
    ev1, tk1 = _ev(SPLIT)
    assert _order(ev1, 'win_rank') == _order(ev0, 'win_rank') and ev1['honmei'] == ev0['honmei']
    assert _order(ev1, 'place_rank') == _order(ev0, 'place_rank')            # 複勝順位そのものは変えない
    n = len(ev1['rows'])
    assert sorted(r['second_rank'] for r in ev1['rows']) == list(range(1, n + 1))
    assert sorted(r['third_rank'] for r in ev1['rows']) == list(range(1, n + 1))
    p2 = lambda ev: sum(1 for r in ev['rows'] if r['role_p2'])
    assert p2(ev1) == p2(ev0)                                                # 同じ人数の P2
    for r in ev1['rows']:
        assert bool(r['role_p2']) == (r['second_rank'] <= 6)
        assert (r['role_p3'] == 'BUY') == (r['third_rank'] <= min(6, n))
    assert 0 < tk1['points'] <= tickets.CAP_TOTAL
    assert not tk1.get('exacta')


def test_second_rank_is_rank_sum_of_place_and_pop():
    ev, _ = _ev(SPLIT)
    rows = ev['rows']
    pr = engine._avg_rank(rows, engine.SECOND_SOURCES['place'])
    pp = engine._avg_rank(rows, engine.SECOND_SOURCES['pop'])
    sc = {r['no']: pr[r['no']] + pp[r['no']] for r in rows}
    exp = [r['no'] for r in sorted(rows, key=lambda r: (sc[r['no']], r['place_rank']))]
    assert _order(ev, 'second_rank') == exp


def test_head_local_second_column_follows_second_order():
    ev, tk = _ev(SPLIT)
    sec = _order(ev, 'second_rank')
    if tk['exact']:
        heads = list(dict.fromkeys(e[0] for e in tk['exact']))
        for h in heads:                                   # 1着候補ごとの2着＝2着の順位から1着候補を除いた上位
            seconds = [e[1] for e in tk['exact'] if e[0] == h]
            best = [n for n in sec if n != h][0]
            assert best in seconds or not seconds


def test_missing_pop_falls_back_to_production():
    race = _race()
    race['horses'][0]['pop'] = None
    ev0, tk0 = _ev(None, race)
    race = _race()
    race['horses'][0]['pop'] = None
    ev1, tk1 = _ev(SPLIT, race)
    assert all('second_rank' not in r for r in ev1['rows'])
    assert tk1['trio'] == tk0['trio'] and tk1['exact'] == tk0['exact']


def test_queue_entry_and_reference(tmp_path):
    q = json.loads(QUEUE.read_text())['candidates']
    assert q['SECOND_SPLIT']['config'] == SPLIT
    assert challengers.replayable(SPLIT)
    _write_day(tmp_path)
    ref = challengers.reference(str(tmp_path), SPLIT)
    a = ref['all']
    assert a['races'] == 1 and '前向きの比較・昇格には数えない' in ref['note']
    assert len(a['third_in_p3']) == 2 and len(a['second_in_p2']) == 2
    assert a['max_points_cand'] <= tickets.CAP_TOTAL
