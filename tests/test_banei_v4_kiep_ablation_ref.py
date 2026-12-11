"""2026-12-11 開催の無い日の作業 (e)：KIEP-BAN の単調でない成分・重複している成分の調査。
COMP_W（TPI の成分の重み）を変える候補（KCP_ABLATE_*）の結果既知の参考値を、公開の凍結済み合成値から計算できるようにした
（challengers.retune_tpi：TPI ＋ Σ(新しい重み−凍結時の重み)×行の項）。参考値は前向きの比較・昇格には数えない。本番は不変。"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import challengers  # noqa: E402
import engine  # noqa: E402
import registry  # noqa: E402
import tickets  # noqa: E402
from test_banei_v4_engine import _race  # noqa: E402
from test_banei_v4_offday_20261202 import _write_day  # noqa: E402


def _cw(**k):
    return {'patch': {'COMP_W': dict(engine.COMP_W, **k)}}


def test_production_weights_unchanged():
    assert set(engine.COMP_W.values()) == {1.0}
    assert set(challengers.COMP_ROW_KEY) == set(engine.COMP_W)        # 全成分に行の項がある（経路の見落としが無い）


def test_comp_w_is_replayable():
    assert challengers.replayable(_cw(mpa=0.0))
    assert challengers.replayable({'patch': {'COMP_W': dict(engine.COMP_W, brs=0.0),
                                             'SCORE': dict(engine.SCORE, win_brs=0.0)}})


def test_retune_matches_direct_evaluation():
    """凍結時（本番の重み）の行から計算し直した TPI が、その重みで最初から評価した TPI と一致する。"""
    ev0 = engine.evaluate(_race())
    for k in engine.COMP_W:
        cfg = _cw(**{k: 0.0})
        with challengers.applied(cfg):
            direct = {r['no']: r['tpi'] for r in engine.evaluate(_race())['rows']}
        rec = {'moisture': 2.0, 'pace': 'M', 'evaluation': json.loads(json.dumps(ev0, default=list))}
        ev, _ = challengers.replay(rec, cfg)
        for r in ev['rows']:
            if r['tpi'] is not None:
                assert abs(r['tpi'] - direct[r['no']]) < 0.02, (k, r['no'])


def test_identity_and_ablation_reference(tmp_path):
    _write_day(tmp_path)
    same = challengers.reference(tmp_path, _cw())
    assert same['all']['races'] == 1 and same['all']['differs'] == 0     # 本番と同じ重みは券面も同じ
    ref = challengers.reference(tmp_path, {'patch': {'COMP_W': dict(engine.COMP_W, bta=0.0),
                                                      'SCORE': dict(engine.SCORE, win_bta=0.0)}})
    assert ref['all']['races'] == 1 and '前向き' in ref['note']
    assert ref['all']['max_points_cand'] <= tickets.CAP_TOTAL == 30                 # 同じ30点上限


def test_frozen_rows_untouched_by_replay():
    ev0 = engine.evaluate(_race())
    rec = {'moisture': 2.0, 'pace': 'M', 'evaluation': json.loads(json.dumps(ev0, default=list))}
    before = [r['tpi'] for r in rec['evaluation']['rows']]
    challengers.replay(rec, _cw(wda=0.0, front=0.0))
    assert [r['tpi'] for r in rec['evaluation']['rows']] == before
    assert engine.COMP_W == {k: 1.0 for k in engine.COMP_W}             # 計算後に本番の重みへ戻る


def test_kcp_paths_listed():
    # 経路ごと（TPI）と完全除外（TPI＋勝ち点数）を分けて並べる対象：win_score へ直接足している成分
    assert registry.KCP_DIRECT_SCORE == {'brs': 'win_brs', 'bta': 'win_bta'}
