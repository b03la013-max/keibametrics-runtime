"""2026-11-29 反省会: (1) 旧コードで書いた反省（card.md なし）を新しいコードの tick で自分でやり直す、
(2) EXACT_UNIV を同じ30点で比べられていないとして不採用（記録は残す）、狙いどおりの版 EXACT_UNIV_FILL を同じ30点で比べる。"""
import copy
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import challengers  # noqa: E402
import engine  # noqa: E402
import registry  # noqa: E402
import run  # noqa: E402
import tickets  # noqa: E402
from test_banei_v4_engine import _race  # noqa: E402


def test_review_stale_when_settled_race_has_no_card(tmp_path):
    q = {'races': {'01': {'state': 'SETTLED'}, '02': {'state': 'MISSED_DEADLINE'}}}
    assert run.review_stale(tmp_path, q)
    (tmp_path / 'review').mkdir()
    (tmp_path / 'review' / 'R01.card.md').write_text('# R1\n')
    (tmp_path / 'review' / 'R01.review.json').write_text(json.dumps({'primary': 'OK', 'condition': {'class': 'B'}}))
    assert not run.review_stale(tmp_path, q)                  # 締切超過のレースはカードを求めない


def test_exact_univ_rejected_with_record_and_fill_registered(tmp_path):
    reg = registry.load(tmp_path)
    reg['candidates']['EXACT_UNIV']['status'] = 'SHADOW'
    registry.save(tmp_path, reg)
    r = registry.load(tmp_path)
    c = r['candidates']['EXACT_UNIV']
    assert c['status'] == 'REJECTED' and 'KAG-BAN Purple 自動裁定' in c['decision_reason'] and c['config']
    assert r['candidates']['EXACT_UNIV_FILL']['status'] == 'SHADOW'
    assert r['candidates']['EXACT_UNIV_FILL']['config'] == {'tpatch': {'EXACT_PICK': 'UNIVERSE', 'TRIO_FILL': True}}
    assert r['production']['config'] == {}                         # 本番は不変


def test_exact_univ_fill_same_cap_and_same_exact_count():
    ev = engine.evaluate(_race())
    base = tickets.compile_race(copy.deepcopy(ev))
    with challengers.applied({'tpatch': {'EXACT_PICK': 'UNIVERSE'}}):
        univ = tickets.compile_race(copy.deepcopy(ev))
    with challengers.applied({'tpatch': {'EXACT_PICK': 'UNIVERSE', 'TRIO_FILL': True}}):
        fill = tickets.compile_race(copy.deepcopy(ev))
    assert tickets.EXACT_PICK is None and tickets.TRIO_FILL is None   # 影の設定は抜けたら戻る
    assert len(fill['exact']) == len(univ['exact']) == len(base['exact'])
    assert fill['exact'] == univ['exact']
    assert univ['points'] <= fill['points'] <= tickets.CAP_TOTAL
    assert {tuple(t) for t in univ['trio']} <= {tuple(t) for t in fill['trio']}
    assert fill['gates']['G-CAPITAL'] == 'PASS'
    assert tickets.compile_race(copy.deepcopy(ev)) == base             # 本番の券面は不変


def test_fill_runs_as_shadow_every_race():
    reg = registry.load(Path('/nonexistent-banei-root'))
    out = challengers.run_all({'horses': _race()['horses'], **{k: v for k, v in _race().items() if k != 'horses'}},
                              lambda: _race()['horses'], reg['candidates'], {})
    assert 'EXACT_UNIV_FILL' in out and 'error' not in out['EXACT_UNIV_FILL']
    assert 'EXACT_UNIV' not in out                                    # 不採用は影で走らせない
    assert out['EXACT_UNIV_FILL']['config_sha'] == challengers.config_sha({'tpatch': {'EXACT_PICK': 'UNIVERSE', 'TRIO_FILL': True}})
