"""12/06 反省会の候補 KCP_ABLATE_bta_FULL が、毎レース・同じ30点上限の影として本番と並んで作られること。"""
import json
import os
import sys
from datetime import datetime, timedelta

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
sys.path.insert(0, os.path.dirname(__file__))
import run  # noqa: E402
from test_banei_v4_autopilot import FakeReader  # noqa: E402


def test_bta_full_shadow_same_cap_every_race(tmp_path, monkeypatch):
    import engine
    day = '2026-11-21'
    out = tmp_path / day
    out.mkdir()
    rd = FakeReader(day)
    q = run.discover(rd, day, out)
    for key in sorted(q['races']):
        post = datetime.fromisoformat(q['races'][key]['post'])
        monkeypatch.setattr(run, 'now_jst', lambda post=post: post - timedelta(minutes=20))
        run.tick(day, out, rd, {})
        sh = json.loads((out / f'R{key}.shadow.json').read_text())['candidates']
        c = sh['KCP_ABLATE_bta_FULL']
        assert 'error' not in c
        assert 0 < len(c['trio']) + len(c['exact']) + len(c.get('exacta') or []) <= 30
    assert engine.COMP_W['bta'] == 1.0 and engine.SCORE['win_bta'] == 0.5        # 影の実行のあと本番に戻っている
