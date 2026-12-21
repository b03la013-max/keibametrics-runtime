"""2026-12-21 影の候補 HONMEI_NO_BAN：本命禁止を◎選びに使わず勝ち順位1位を◎にする（本番は不変）。"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import engine  # noqa: E402
import challengers  # noqa: E402


def _rows():
    return [{'no': n, 'win_rank': n, 'place_rank': n, 'hole_rank': n, 'no_honmei': n == 1, 'force_up': False,
             'pop': n, 'odds': 2.0 * n, 'age': 4, 'bta_evidence': None, 'place_score': 90 - n, 'role_p3': None,
             'tpi_eff': 90 - n, 'wda': 0, 'dcr': 0} for n in range(1, 8)]


def test_production_keeps_the_ban_and_candidate_ignores_it(monkeypatch):
    assert engine.NO_HONMEI_IGNORE_ALL is False
    assert engine._race_level(_rows(), {})['honmei'] == 2          # 本番：禁止された1位を飛ばす
    monkeypatch.setattr(engine, 'NO_HONMEI_IGNORE_ALL', True)
    assert engine._race_level(_rows(), {})['honmei'] == 1          # 候補：勝ち順位1位


def test_candidate_is_queued_and_replayable():
    q = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot',
                                    'candidates_queue.json')))['candidates']
    c = q['HONMEI_NO_BAN']
    assert c['config'] == {'patch': {'NO_HONMEI_IGNORE_ALL': True}}
    assert challengers.replayable(c['config'])
