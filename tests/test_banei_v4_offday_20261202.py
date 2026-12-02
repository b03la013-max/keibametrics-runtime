"""2026-12-02 開催の無い日の作業: 新しい影の候補（MKT50_CLOSE・MKT_PLACE50）、結果既知の参考値の再計算、圧縮の記録、
EXACT_BY_W_FILL の Purple 自動裁定。本番の値・券面は変えない。"""
import copy
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import challengers  # noqa: E402
import engine  # noqa: E402
import intel  # noqa: E402
import registry  # noqa: E402
import review  # noqa: E402
import tickets  # noqa: E402
from test_banei_v4_engine import _race  # noqa: E402

QUEUE = Path(tickets.__file__).with_name('candidates_queue.json')


def _ev(cfg=None):
    with challengers.applied(cfg or {}):
        ev = engine.evaluate(_race())
        return ev, tickets.compile_race(ev)


def _orders(ev):
    return ([r['no'] for r in sorted(ev['rows'], key=lambda r: r['win_rank'])],
            [r['no'] for r in sorted(ev['rows'], key=lambda r: r['place_rank'])])


def test_production_defaults_off():
    assert engine.MARKET_W_PLACE == 0.0 and engine.MARKET_W_CLOSE == 0.0 and engine.MARKET_W == 0.0
    assert engine.MARKET_CLOSE_STRUCTS == ('MIXED', 'THREE')


def test_place_blend_keeps_win_order_and_30_points():
    ev0, tk0 = _ev()
    ev1, tk1 = _ev({'patch': {'MARKET_W_PLACE': 0.5}})
    assert _orders(ev1)[0] == _orders(ev0)[0]                    # 勝ちの順位（◎・W）は本番のまま
    assert ev1['honmei'] == ev0['honmei']
    assert tk1['points'] <= tickets.CAP_TOTAL and tk1['points'] > 0   # 同じ30点上限・毎レース購入
    assert not tk1.get('exacta')                                 # 券種は三連複・三連単のまま


def test_close_blend_only_in_close_structures():
    ev0, _ = _ev()
    struct = intel.race_structure(ev0['rows'])
    ev1, tk1 = _ev({'patch': {'MARKET_W_CLOSE': 0.5}})
    evm, _ = _ev({'patch': {'MARKET_W': 0.5}})
    if struct in engine.MARKET_CLOSE_STRUCTS:
        assert _orders(ev1) == _orders(evm)                      # 混戦・三強では MKT50 と同じ順位
    else:
        assert _orders(ev1) == _orders(ev0)                      # 一強・二強では本番のまま
    every = _ev({'patch': {'MARKET_W_CLOSE': 0.5, 'MARKET_CLOSE_STRUCTS': ('ONE', 'TWO', 'THREE', 'MIXED')}})[0]
    none = _ev({'patch': {'MARKET_W_CLOSE': 0.5, 'MARKET_CLOSE_STRUCTS': ()}})[0]
    assert _orders(every) == _orders(evm) and _orders(none) == _orders(ev0)
    assert tk1['points'] <= tickets.CAP_TOTAL


def _write_day(root, day='2026-11-30', key='01', with_result=True):
    ev, tk = _ev()
    d = Path(root) / day
    d.mkdir(parents=True, exist_ok=True)
    rec = {'race': {}, 'moisture': 2.0, 'pace': 'M', 'evaluation': ev, 'tickets': tk}
    (d / f'R{key}.json').write_text(json.dumps(rec, ensure_ascii=False, default=list))
    win = _orders(ev)[0]
    order = win[:3]
    pay = {'TRIO': {'-'.join(map(str, sorted(order))): 1230}, 'TRIFECTA': {'-'.join(map(str, order)): 5670}}
    if with_result:
        (d / f'R{key}.result.json').write_text(json.dumps({'order': order, 'payouts': pay}))
    (d / 'queue.json').write_text(json.dumps({'day': day, 'races': {key: {'state': 'SETTLED'}}}))
    return rec, order, pay


def test_replay_base_reproduces_frozen_tickets(tmp_path):
    rec, _, _ = _write_day(tmp_path)
    rec = json.loads((tmp_path / '2026-11-30' / 'R01.json').read_text())
    ev, tk = challengers.replay(rec, {})
    assert sorted(map(tuple, tk['trio'])) == sorted(map(tuple, rec['tickets']['trio']))
    assert [tuple(e) for e in tk['exact']] == [tuple(e) for e in rec['tickets']['exact']]
    assert ev['honmei'] == rec['evaluation']['honmei']


def test_reference_values_same_yardstick(tmp_path):
    rec, order, pay = _write_day(tmp_path)
    _write_day(tmp_path, '2026-12-01', '02', with_result=False)  # 結果の無いレースは数えない
    r = challengers.reference(tmp_path, {'patch': {'MARKET_W_PLACE': 0.5}}, where=lambda rec, ev: True)
    assert '前向き' in r['note']                                  # 前向きの比較・昇格には数えない
    a = r['all']
    assert a['races'] == 1 and a['max_points_cand'] <= tickets.CAP_TOTAL
    assert a['winner_rank_base'] == a['winner_rank_cand'] == 1.0     # 勝ちの順位は変えない
    b = challengers.reference(tmp_path, {})
    assert b['all']['differs'] == 0 and b['all']['return'][0] == b['all']['return'][1]
    exp = sum(pay['TRIO'].get('-'.join(map(str, sorted(t))), 0) for t in rec['tickets']['trio']) \
        + sum(pay['TRIFECTA'].get('-'.join(map(str, e)), 0) for e in rec['tickets']['exact'])
    assert b['all']['return'][0] == exp
    assert challengers.reference(tmp_path, {'patch': {'SBO_SHARE': 0.6}}) is None    # 生の入力が要る候補は計算しない
    assert challengers.reference(tmp_path, {'nopos': True}) is None


def test_compression_ledger_counts_and_ticket_unchanged():
    ev, tk = _ev()
    c = tk['compression']
    assert c['cap'] == tickets.CAP_TOTAL
    for kind, name in (('trio', '三連複'), ('exact', '三連単')):
        x = c[kind]
        assert x['kept'] == len(tk[kind])
        assert x['removed'] == sum(1 for r in tk['removed'] if r[0] == name) == sum(x['removed_by_rule'].values())
        assert x['universe'] == tk['universe'][kind]
        assert x['universe_kept'] + x['universe_removed'] + x['universe_not_formed'] <= x['universe']
    # 券面（trio・exact）と点数は記録の追加で変わらない
    old = copy.deepcopy(tk)
    old.pop('compression')
    again = tickets.compile_race(ev)
    again.pop('compression')
    assert again == old


def test_compression_card_lines():
    rv = {'compression': {'cap': 30, 'trio': {'universe': 20, 'formed': 12, 'removed': 2, 'removed_by_rule': {'LOW-MATERIALITY': 2},
                                              'kept': 10, 'universe_kept': 9, 'universe_removed': 2, 'universe_not_formed': 9},
                          'exact': {'universe': 60, 'formed': 20, 'removed': 4, 'removed_by_rule': {'REDUNDANT-THIN-THIRD': 4},
                                    'kept': 16, 'universe_kept': 16, 'universe_removed': 4, 'universe_not_formed': 40}},
          'funnel': {'path_trio': 'REMOVED:LOW-MATERIALITY', 'path_exact': 'SELECTED'}}
    L = review.compression_md(rv)
    assert any('LOW-MATERIALITY 2' in x for x in L) and any('REMOVED:LOW-MATERIALITY' in x for x in L)
    assert review.compression_md({}) == []


def test_queue_new_candidates_and_purple_rejection(tmp_path):
    q = json.loads(QUEUE.read_text())['candidates']
    assert q['MKT50_CLOSE']['config'] == {'patch': {'MARKET_W_CLOSE': 0.5}}
    assert q['MKT_PLACE50']['config'] == {'patch': {'MARKET_W_PLACE': 0.5}}
    for cid in ('MKT50_CLOSE', 'MKT_PLACE50'):
        assert challengers.replayable(q[cid]['config']) and q[cid]['queued_at']
    reg = registry.load(tmp_path)
    assert reg['candidates']['MKT50_CLOSE']['status'] == 'SHADOW' and reg['candidates']['MKT_PLACE50']['status'] == 'SHADOW'
    assert reg['candidates']['EXACT_BY_W_FILL']['status'] == 'REJECTED'
    cfgs = [json.dumps(c['config'], sort_keys=True) for c in reg['candidates'].values()]
    assert len(cfgs) == len(set(cfgs))                           # 同じ設定の重複なし
    assert registry.PROMOTE['min_races'] == 100 and tickets.CAP_TOTAL == 30   # 昇格条件・30点上限は変えない
