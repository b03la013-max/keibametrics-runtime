"""2026-12-25 開催の無い日の作業 (g)：成分の多重共線性と正則化（comp_study.py）と影の候補 COMP_W_RIDGE。
本番の COMP_W（全成分 1.0）は不変。候補は同じ30点・毎レースで本番と比べられる（challengers.reference で再計算できる）。"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import challengers  # noqa: E402
import comp_study  # noqa: E402
import engine  # noqa: E402
import registry  # noqa: E402
import tickets  # noqa: E402
from test_banei_v4_engine import _race  # noqa: E402
from test_banei_v4_offday_20261202 import _write_day  # noqa: E402

PROD = {'patch': {'MARKET_W': 0.5}}


def _queue():
    return json.loads(registry.QUEUE.read_text())['candidates']


def test_production_weights_unchanged():
    assert all(v == 1.0 for v in engine.COMP_W.values())
    assert tuple(engine.COMP_W) == comp_study.COMP_KEYS


def test_bsi_part_reconstructs_tpi():
    rows = engine.evaluate(_race())['rows']
    for no, v in comp_study.race_matrix(rows):
        r = next(x for x in rows if x['no'] == no)
        if r['tpi'] is not None:
            assert abs(v['bsi_part'] + sum(v[k] for k in comp_study.COMP_KEYS) - r['tpi']) < 1e-6


def test_comp_w_from_beta_ratio_and_guard():
    sd = np.ones(len(comp_study.FEATURES))
    beta = np.array([2.0] + [1.0] * len(comp_study.COMP_KEYS))
    assert set(comp_study.comp_w_from_beta(beta, sd).values()) == {0.5}
    beta[0] = -1.0
    assert comp_study.comp_w_from_beta(beta, sd) is None


def test_queue_candidate_is_replayable_same_cap():
    c = _queue()['COMP_W_RIDGE']
    cw = c['config']['patch']['COMP_W']
    assert set(cw) == set(engine.COMP_W)
    assert challengers.replayable(c['config'])
    with challengers.applied(challengers.effective_config({'config': c['config']}, PROD)):
        ev = engine.evaluate(_race())
        tk = tickets.compile_race(ev)
    assert 0 < tk['points'] <= tickets.CAP_TOTAL
    assert all(v == 1.0 for v in engine.COMP_W.values())          # 適用の後に本番へ戻る


def test_study_runs_on_reference(tmp_path):
    _write_day(tmp_path)
    s = comp_study.study(str(tmp_path), PROD)
    assert s['races'] >= 1 and s['collinearity']['horses'] > 0
    assert '前向きの比較・昇格には数えない' in s['note']


def test_split_is_time_ordered_and_fit_runs(tmp_path):
    for d in ('2026-11-21', '2026-11-22', '2026-11-23'):
        _write_day(tmp_path, day=d)
    s = comp_study.study(str(tmp_path), PROD)
    assert [v[0] for v in s['split'].values()] == [1, 1, 1]
    assert s['split']['train'][1][0] < s['split']['val'][1][0] < s['split']['hold'][1][0]
    assert s['lambda'] in comp_study.LAMBDAS and set(s['hold']['winner_rank']) == {'TPI', 'RIDGE', 'MKT50'}
