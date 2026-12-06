"""2026-12-06 ばんえい独立反省（司令部3 LEVEL-3）P0-3：KCP_ABLATE_brs の作用域。
KCP 自動登録の KCP_ABLATE_<knob> は COMP_W（TPI の成分の重み）だけを0にし、1着の点の直接項 SCORE.win_brs は残る。
完全除外の影の候補 KCP_FULL_brs（COMP_W.brs=0 と SCORE.win_brs=0）を candidates_queue.json に事前登録した。
本番の値・券面・30点上限は変えない（影の候補とテストのみ）。"""
import copy
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import challengers  # noqa: E402
import engine  # noqa: E402
import registry  # noqa: E402
import review  # noqa: E402

QUEUE = Path(__file__).resolve().parents[1] / 'runtime' / 'banei_autopilot' / 'candidates_queue.json'


def _cand():
    return json.loads(QUEUE.read_text())['candidates']['KCP_FULL_brs']


def test_queue_entry_zeros_both_brs_paths_only():
    cfg = _cand()['config']
    assert set(cfg) == {'patch'} and set(cfg['patch']) == {'COMP_W', 'SCORE'}
    cw, sc = cfg['patch']['COMP_W'], cfg['patch']['SCORE']
    assert cw['brs'] == 0.0 and sc['win_brs'] == 0.0
    assert {k: v for k, v in cw.items() if k != 'brs'} == {k: v for k, v in engine.COMP_W.items() if k != 'brs'}
    assert {k: v for k, v in sc.items() if k != 'win_brs'} == {k: v for k, v in engine.SCORE.items() if k != 'win_brs'}


def test_applied_sets_both_and_restores_production():
    before_cw, before_sc = copy.deepcopy(engine.COMP_W), copy.deepcopy(engine.SCORE)
    with challengers.applied(_cand()['config']):
        assert engine.COMP_W['brs'] == 0.0 and engine.SCORE['win_brs'] == 0.0
    assert engine.COMP_W == before_cw and engine.SCORE == before_sc
    assert engine.SCORE['win_brs'] == 0.5          # 本番の直接項は不変


def test_auto_kcp_ablate_keeps_direct_term(monkeypatch):
    """自動登録の KCP_ABLATE_brs は TPI 経由だけ（SCORE を触らない）。KCP_FULL_brs とは別の設定として共存する。"""
    monkeypatch.setattr(review, 'component_auc_summary', lambda revs: {'brs': {'races': 103, 'auc_top3': 0.496}})
    out = registry.kcp_candidates([], {})
    what, cfg = out['KCP_ABLATE_brs']
    assert cfg['patch']['COMP_W']['brs'] == 0.0 and 'SCORE' not in cfg['patch']
    assert cfg != _cand()['config']


def test_merge_queue_registers_full_brs_as_shadow():
    reg = {'candidates': {}}
    registry._merge_queue(reg)
    c = reg['candidates']['KCP_FULL_brs']
    assert c['status'] == 'SHADOW' and c['config'] == _cand()['config']
    assert challengers.replayable(c['config']) is False   # COMP_W は TPI より前の段階：結果既知の参考値は取らない
