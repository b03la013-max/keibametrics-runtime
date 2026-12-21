"""2026-12-22 Drive 精読（HQ3_BAN_CP012 B12_PAIRING）：結果既知の参考値 challengers.reference が本番の設定の上で
比べられること、どちらの物差しかを結果に残すこと。記録のみ・本番の値・券面は変えない。"""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
sys.path.insert(0, os.path.dirname(__file__))
import challengers  # noqa: E402
import engine  # noqa: E402
import tickets  # noqa: E402
from test_banei_v4_offday_20261202 import _write_day  # noqa: E402

PROD = {'patch': {'MARKET_W': 0.5}}


def test_default_call_is_marked_code_default(tmp_path):
    _write_day(tmp_path)
    r = challengers.reference(tmp_path, {'patch': {'NO_HONMEI_IGNORE_ALL': True}})
    assert r['base_is_code_default'] is True
    assert r['base_config_sha'] == challengers.config_sha({})
    assert r['cand_config_sha'] == challengers.config_sha({'patch': {'NO_HONMEI_IGNORE_ALL': True}})


def test_production_layers_candidate_on_production(tmp_path):
    _write_day(tmp_path)
    cand = {'patch': {'NO_HONMEI_IGNORE_ALL': True}}
    r = challengers.reference(tmp_path, cand, production=PROD)
    assert r['base_is_code_default'] is False
    assert r['base_config_sha'] == challengers.config_sha(PROD)
    eff = challengers.effective_config({'config': cand}, PROD)
    assert eff == {'patch': {'MARKET_W': 0.5, 'NO_HONMEI_IGNORE_ALL': True}}
    assert r['cand_config_sha'] == challengers.config_sha(eff)
    assert r['all']['races'] == 1 and r['all']['max_points_cand'] <= tickets.CAP_TOTAL


def test_production_base_equals_production_replay(tmp_path):
    _write_day(tmp_path)
    r = challengers.reference(tmp_path, {}, production=PROD)       # 候補＝本番そのもの → 差なし
    assert r['all']['differs'] == 0 and r['all']['return'][0] == r['all']['return'][1]
    explicit = challengers.reference(tmp_path, {}, base_cfg={}, production=PROD)   # base_cfg を明示すればそちら
    assert explicit['base_is_code_default'] is True


def test_production_values_untouched():
    assert engine.MARKET_W == 0.0 and engine.NO_HONMEI_IGNORE_ALL is False
    assert tickets.CAP_TOTAL == 30


def test_queue_note_keeps_registration():
    q = json.loads(Path(tickets.__file__).with_name('candidates_queue.json').read_text())['candidates']['HONMEI_NO_BAN']
    assert q['config'] == {'patch': {'NO_HONMEI_IGNORE_ALL': True}}
    assert q['queued_at'] == '2026-12-21T23:37:01+09:00' and q['queued_commit'] == 'b91d1ed'
    assert '−21,480円' in q['reference_note'] and '前向き' in q['reference_note']


def test_compression_loss_stage_splits_not_formed_from_removed():
    import review
    assert review.compression_loss_stage('NOT_FORMED', 'NOT_FORMED') == 'NOT_FORMED'
    assert review.compression_loss_stage('REMOVED:REDUNDANT-THIN-THIRD', 'SELECTED') == 'REMOVED'
    assert review.compression_loss_stage('REMOVED:X', 'NOT_FORMED') == 'MIXED'
    assert review.compression_loss_stage(None, 'SELECTED') == 'OTHER'
