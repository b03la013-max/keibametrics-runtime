"""司令部 2026-12-18 P0-1：ばんえいの処理と保存の後の補完・夜の再推定・引き継ぎが、ばんえいの次の締切を考える。
合成時刻の境界試験（12/19 1R 14:05 発走を想定）と、共通ワークフローへのつなぎの確認。"""
import json
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'runtime' / 'banei_autopilot'))
import run  # noqa: E402

JST = timezone(timedelta(hours=9))
POST = datetime(2026, 12, 19, 14, 5, tzinfo=JST)


def _q(state='PREDICTION_COMPLETE', check10=None):
    r = {'post': POST.isoformat(), 'state': state, 'delivered': True}
    if check10:
        r['check10'] = check10
    return {'races': {'01': r}}


def _at(minutes_before_post):
    return POST - timedelta(minutes=minutes_before_post)


def test_guard_blocks_backfill_that_would_cross_the_check10_window(tmp_path):
    qp = tmp_path / 'queue.json'
    qp.write_text(json.dumps(_q()))
    # 13:47：直前見直しの窓（13:55）まで8分。補完420秒＋ループの残りで窓を越える → 補完は180秒まで
    st, d = run.guard_state(qp, _at(18))
    assert (st, d) == ('DUE', 480)
    assert run.guard(st, d) == (180, 1, 0)
    # 13:51：窓まで4分 → 補完しない、引き継ぎも待つ
    st, d = run.guard_state(qp, _at(14))
    assert run.guard(st, d) == (0, 1, 0)
    # 窓の中（13:57）：0秒 → 補完しない
    st, d = run.guard_state(qp, _at(8))
    assert (st, d) == ('DUE', 0) and run.guard(st, d)[0] == 0


def test_guard_allows_full_backfill_and_handoff_when_far(tmp_path):
    qp = tmp_path / 'queue.json'
    qp.write_text(json.dumps(_q(state='DISCOVERED')))
    st, d = run.guard_state(qp, _at(95))           # 12:30：予想の窓（13:30）まで60分
    assert (st, d) == ('DUE', 3600)
    assert run.guard(st, d) == (420, 0, 1)
    st, d = run.guard_state(qp, _at(55))           # 13:10：20分 → 補完は満額、引き継ぎは待つ（空白25分に入る）
    assert run.guard(st, d) == (420, 1, 0)


def test_guard_distinguishes_missing_error_and_none(tmp_path):
    qp = tmp_path / 'queue.json'
    assert run.guard_state(qp, _at(30)) == ('QUEUE_MISSING', None)
    assert run.guard('QUEUE_MISSING', None) == (420, 0, 1)
    qp.write_text('{broken')
    assert run.guard_state(qp, _at(30)) == ('READ_ERROR', None)
    assert run.guard('READ_ERROR', None) == (0, 1, 0)       # 分からないときは補完・再推定をしない
    qp.write_text(json.dumps(_q(check10={'decision': 'NO_CHANGE'})))
    assert run.guard_state(qp, _at(30)) == ('NONE', None)   # 期限のある仕事なし
    assert run.guard('NONE', None) == (420, 0, 1)


def _cli(tmp_path, flag, body):
    d = tmp_path / '2026-12-19'
    d.mkdir(exist_ok=True)
    if body is not None:
        (d / 'queue.json').write_text(body)
    env = dict(os.environ, KM_BAN_OUT=str(tmp_path))
    out = subprocess.run([sys.executable, str(ROOT / 'runtime' / 'banei_autopilot' / 'run.py'), '--day', '2026-12-19', flag],
                         capture_output=True, text=True, env=env, timeout=60)
    return out.stdout.strip()


def test_cli_guard_and_due_in_outputs(tmp_path):
    assert _cli(tmp_path, '--guard', None) == 'QUEUE_MISSING 99999 420 0 1'
    assert _cli(tmp_path, '--due-in', None) == '99999'
    assert _cli(tmp_path, '--guard', '{broken') == 'READ_ERROR 99999 0 1 0'
    assert _cli(tmp_path, '--due-in', '{broken') == '300'     # 読めないときは地方を短めに区切る


def test_workflow_uses_guard_after_the_banei_pass():
    wf = (ROOT / '.github' / 'workflows' / 'km-local-race-day-autopilot.yml').read_text()
    tail = wf[wf.index('python runtime/banei_autopilot/run.py --day "$D" || echo "ban tick exit $?"'):]
    assert '--guard' in tail
    assert 'backfill --budget "$BG_BF"' in tail and '[ "${BG_BF:-0}" -ge 120 ]' in tail
    assert '[ "${BG_REFIT:-0}" = 1 ]' in tail
    assert '[ "${BG_HOLD:-1}" = 0 ]' in tail and '[ "$EL" -gt 18900 ]' in tail   # 強制の時刻は変えない
    assert '[ "${BG_BF:-0}" -ge 420 ]' in tail                                     # 明日の朝版の事前作成


def test_workflow_shell_guard_parsing(tmp_path):
    """ワークフローと同じ read で、正常・読取失敗（コマンド失敗）を解釈できる。"""
    for line, want in (('DUE 480 180 1 0', '180 1 0'), ('', '0 1 0')):
        cmd = ('read BG_STATE BG_DUE BG_BF BG_HOLD BG_REFIT <<< "$( { [ -n "$L" ] && echo "$L"; } || echo READ_ERROR 99999 0 1 0)"; '
               'echo "$BG_BF $BG_HOLD $BG_REFIT"')
        out = subprocess.run(['bash', '-c', cmd], env=dict(os.environ, L=line), capture_output=True, text=True)
        assert out.stdout.strip() == want
