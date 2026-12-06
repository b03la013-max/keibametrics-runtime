"""B8 n335: forward_oos_ban.md は registry.step の後の候補の内容・状態で書き直す（12/04 反省会の時刻差）。"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import review  # noqa: E402

ROW = {'id': 'NEWC', 'n': 12, 'winner_rank_mean': 4.0, 'winner_top1': 1, 'winner_top3': 5, 'top3_in_place5_mean': 2.0,
       'honmei_top3': 5, 'trio_hit': 3, 'exact_hit': 0, 'pfs': 14.8, 'pfs_ex_top1': 7.1}


def _fo(root, extra=None):
    d = {'prereg': {}, 'table': [ROW], 'days': ['2026-11-21', '2026-12-06'], 'n': 105}
    d.update(extra or {})
    (root / 'forward_oos_ban.json').write_text(json.dumps(d, ensure_ascii=False))


def test_rewrite_picks_up_candidate_registered_after_period(tmp_path):
    _fo(tmp_path)
    assert review.forward_oos_md(tmp_path)
    md = (tmp_path / 'forward_oos_ban.md').read_text()
    assert '| NEWC |  |  | 12 |' in md                      # period() の時点では registry に無い
    (tmp_path / 'challenger_registry.json').write_text(json.dumps(
        {'candidates': {'NEWC': {'what': '夜に登録した候補', 'status': 'SHADOW'}}}, ensure_ascii=False))
    assert review.forward_oos_md(tmp_path)                 # run.py が registry.step の後に呼ぶ
    md2 = (tmp_path / 'forward_oos_ban.md').read_text()
    assert '| NEWC | 夜に登録した候補 | SHADOW | 12 | 4.0 |' in md2
    assert '2026-11-21〜2026-12-06・105R' in md2
    # 表の数字は変えない
    assert md.split('| NEWC |')[1].split('| 12 |')[1] == md2.split('| NEWC |')[1].split('| 12 |')[1]


def test_old_json_without_days_still_renders_and_missing_json_is_noop(tmp_path):
    assert review.forward_oos_md(tmp_path) is False
    assert not (tmp_path / 'forward_oos_ban.md').exists()
    (tmp_path / 'forward_oos_ban.json').write_text(json.dumps({'prereg': {}, 'table': [ROW]}))
    assert review.forward_oos_md(tmp_path)
    assert '| NEWC |' in (tmp_path / 'forward_oos_ban.md').read_text()


def test_run_calls_rewrite_after_registry_step():
    src = open(os.path.join(os.path.dirname(review.__file__), 'run.py'), encoding='utf-8').read()
    i_step = src.index('registry.step(out.parent')
    i_re = src.index('review.forward_oos_md(out.parent)')
    assert i_step < i_re
