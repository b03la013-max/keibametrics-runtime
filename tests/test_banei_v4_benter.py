"""2026-12-26 開催の無い日の作業 (h)：市場との統合（Benter 型、benter_study.py）と影の候補 BENTER_CL・BENTER_CL_RIDGE。
本番は engine.BENTER_CL＝None（人気の混ぜ方は MKT50 のまま）。候補は勝ちの順位だけを付け直し、同じ30点・毎レースで本番と比べられる。"""
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import benter_study  # noqa: E402
import challengers  # noqa: E402
import engine  # noqa: E402
import registry  # noqa: E402
import tickets  # noqa: E402
from test_banei_v4_engine import _race  # noqa: E402
from test_banei_v4_offday_20261202 import _write_day  # noqa: E402

PROD = {'patch': {'MARKET_W': 0.5}}


def _queue():
    return json.loads(registry.QUEUE.read_text())['candidates']


def _rows():
    return [{'no': i + 1, 'win_score': s, 'odds': o, 'win_rank': i + 1}
            for i, (s, o) in enumerate(((10.0, 8.0), (9.0, 2.0), (5.0, 3.5), (1.0, 20.0)))]


def test_production_is_none():
    assert engine.BENTER_CL is None
    assert 'BENTER_CL' in challengers.REPLAYABLE['patch']


def test_benter_rank_orders_by_utility():
    rows = _rows()
    engine.BENTER_CL = {'own': 0.0, 'mkt': 1.0}
    try:
        engine._benter_rank(rows)
    finally:
        engine.BENTER_CL = None
    assert [r['no'] for r in sorted(rows, key=lambda r: r['win_rank'])] == [2, 3, 1, 4]   # 市場だけ＝オッズの順
    rows = _rows()
    engine.BENTER_CL = {'own': 1.0, 'mkt': 0.0}
    try:
        engine._benter_rank(rows)
    finally:
        engine.BENTER_CL = None
    assert [r['no'] for r in sorted(rows, key=lambda r: r['win_rank'])] == [1, 2, 3, 4]   # 独自だけ＝点数の順


def test_missing_odds_keeps_production_rank():
    race = _race()
    base = {r['no']: r['win_rank'] for r in engine.evaluate(race)['rows']}
    q = _queue()['BENTER_CL']
    race2 = _race()
    for h in race2['horses'] if 'horses' in race2 else []:
        h['odds'] = None
    with challengers.applied(challengers.effective_config({'config': q['config']}, {})):
        rows = engine.evaluate(race2)['rows']
    if not all(r.get('odds') for r in rows):
        assert {r['no']: r['win_rank'] for r in rows} == base


def test_queue_candidates_replayable_same_cap():
    q = _queue()
    for cid in ('BENTER_CL', 'BENTER_CL_RIDGE'):
        c = q[cid]
        b = c['config']['patch']['BENTER_CL']
        assert set(b) == {'own', 'mkt'} and b['own'] > 0 and b['mkt'] > 0
        assert challengers.replayable(c['config'])
        assert '前向きに数えない' in c['why']
        with challengers.applied(challengers.effective_config({'config': c['config']}, PROD)):
            ev = engine.evaluate(_race())
            tk = tickets.compile_race(ev)
        assert 0 < tk['points'] <= tickets.CAP_TOTAL
        assert engine.BENTER_CL is None                     # 適用の後に本番へ戻る
    assert q['BENTER_CL_RIDGE']['config']['patch']['COMP_W'] == q['COMP_W_RIDGE']['config']['patch']['COMP_W']


def test_features_normalized_and_fit():
    f = benter_study.race_features(_rows())
    assert abs(sum(math.exp(m) for _, _, m in f) - 1) < 1e-9
    assert abs(sum(o for _, o, _ in f)) < 1e-9
    assert benter_study.race_features([{'no': 1, 'win_score': 1.0, 'odds': None}]) is None
    cfg = benter_study.config_from_beta(np.array([0.204, 0.694]))
    assert cfg == {'own': 0.2, 'mkt': 0.69}


def test_study_time_ordered(tmp_path):
    for d in ('2026-11-21', '2026-11-22', '2026-11-23'):
        _write_day(tmp_path, day=d)
    s = benter_study.study(str(tmp_path), PROD)
    assert '前向きの比較・昇格には数えない' in s['note']
    for v in ('PROD', 'RIDGE'):
        x = s[v]
        if x['races'] >= 3 and 'split' in x and all(n for n, _ in x['split'].values()):
            assert x['split']['train'][1][0] < x['split']['val'][1][0] < x['split']['hold'][1][0]
            assert x['picked'] in ('CL1', 'PL3')
