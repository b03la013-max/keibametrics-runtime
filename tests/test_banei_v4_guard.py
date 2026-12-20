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
    assert run.guard('QUEUE_MISSING', None) == (0, 1, 0)       # 開催日かどうか分からない＝安全側（司令部 12/18 P0-A）
    qp.write_text('{broken')
    assert run.guard_state(qp, _at(30)) == ('READ_ERROR', None)
    assert run.guard('READ_ERROR', None) == (0, 1, 0)       # 分からないときは補完・再推定をしない
    for bad in ('{}', '{"races": null}', '{"races": []}', '[]', 'null', '{"races": {"01": null}}'):
        qp.write_text(bad)
        assert run.guard_state(qp, _at(30)) == ('READ_ERROR', None)     # races が無い・形が違う＝開催なしではない（#805）
    qp.write_text('{"races": {}}')
    assert run.guard_state(qp, _at(30)) == ('NONE', None)               # 開催なしの日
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
    assert _cli(tmp_path, '--guard', None) == 'QUEUE_MISSING 99999 0 1 0'
    assert _cli(tmp_path, '--guard', '{"day": "2026-12-19", "races": {}, "meeting": null}') == 'NONE 99999 420 0 1'  # 開催なしを確認済み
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
    # 明日の朝版の事前作成は night_ok（ばんえいの次の締切が30分以上先）で判定（司令部 12/18 P0-B）
    pre = tail[tail.index('bg prebuild'):tail.index('--budget 420 || echo "prebuild exit')]
    assert '[ "${BG_REFIT:-0}" = 1 ]' in pre and 'BG_BF:-0}" -ge 420' not in pre
    # 各処理の直前に見直す（司令部 12/18 P0-C）：補完・再推定・事前作成・引き継ぎ
    for step, use in (('bg refit', 'ext_connect --refit'), ('bg backfill', 'backfill --budget "$BG_BF"'),
                      ('bg handoff', '"$EL" -gt 18000')):
        assert tail.index(step) < tail.index(use)
        between = tail[tail.index(step):tail.index(use)]
        assert 'publish' not in between and 'backfill --budget' not in between.replace(use, '')


def test_workflow_shell_guard_parsing(tmp_path):
    """ワークフローと同じ read で、正常・読取失敗（コマンド失敗）を解釈できる。"""
    for line, want in (('DUE 480 180 1 0', '180 1 0'), ('', '0 1 0')):
        cmd = ('read BG_STATE BG_DUE BG_BF BG_HOLD BG_REFIT <<< "$( { [ -n "$L" ] && echo "$L"; } || echo READ_ERROR 99999 0 1 0)"; '
               'echo "$BG_BF $BG_HOLD $BG_REFIT"')
        out = subprocess.run(['bash', '-c', cmd], env=dict(os.environ, L=line), capture_output=True, text=True)
        assert out.stdout.strip() == want


def test_guard_thresholds_match_the_report():
    """事前作成・再推定は「30分以上先」、補完は「締切の5分前まで、2分未満ならしない」、引き継ぎは「25分以内なら待つ」。"""
    assert run.guard('DUE', 1799)[2] == 0 and run.guard('DUE', 1800)[2] == 1
    assert run.guard('DUE', 419) == (0, 1, 0)          # 補完できるのは 119 秒 → 2分未満なのでしない
    assert run.guard('DUE', 420)[0] == 120
    assert run.guard('DUE', 1500)[1] == 1 and run.guard('DUE', 1501)[1] == 0


def test_empty_queue_is_rediscovered_hourly_until_20(monkeypatch):
    """空のキュー（最初の確認で今日の帯広が見つからなかった）を1時間ごとに確認し直す。20時以降・レースがあるときはしない。"""
    q = {'day': '2026-12-19', 'races': {}, 'meeting': None, 'discovered_at': _at(120).isoformat()}   # 12:05 に確認
    assert not run.needs_rediscover(q, _at(70))         # 12:55：50分後 → まだ
    assert run.needs_rediscover(q, _at(60))             # 13:05：60分後 → 確認し直す
    assert run.needs_rediscover({'races': {}, 'meeting': None}, _at(60))     # 確認の時刻の無い古いキュー
    assert not run.needs_rediscover(dict(q, races={'01': {}}), _at(0))
    late = datetime(2026, 12, 19, 20, 30, tzinfo=JST)
    assert not run.needs_rediscover(q, late)


def test_tick_rediscovers_an_empty_queue(tmp_path, monkeypatch):
    out = tmp_path / '2026-12-19'
    out.mkdir()
    (out / 'queue.json').write_text(json.dumps({'day': '2026-12-19', 'races': {}, 'meeting': None,
                                                'discovered_at': _at(200).isoformat()}))
    monkeypatch.setattr(run, 'now_jst', lambda: _at(100))
    calls = []

    def fake_discover(reader, day, o):
        calls.append(day)
        q = {'day': day, 'meeting': 'X', 'races': {}, 'discovered_at': _at(100).isoformat()}
        (o / 'queue.json').write_text(json.dumps(q))
        return q
    monkeypatch.setattr(run, 'discover', fake_discover)
    try:
        run.tick('2026-12-19', out, None, None)
    except Exception:
        pass                                   # 以降の処理は本物の楽天を使うので、ここでは確認し直したことだけを見る
    assert calls == ['2026-12-19']


def test_handoff_condition_forced_time_overrides_ban_hold():
    """司令部 12/19：強制の引き継ぎ時刻と直前見直しの窓が重なる場合の回帰試験。ワークフローの条件文をそのまま bash で評価する。
    ばんえいの窓が25分以内（BG_HOLD=1）なら 300〜315分は待つ、315分を超えたら必ず引き継ぐ（350分のタイムアウトを避ける）。"""
    wf = (ROOT / '.github' / 'workflows' / 'km-local-race-day-autopilot.yml').read_text()
    line = next(l.strip() for l in wf.splitlines() if l.strip().startswith('if [ "$EL" -gt 18000 ]'))
    cond = line[len('if '):line.rindex('; then')]
    cases = [  # EL, PENDING, BG_HOLD, 引き継ぐか
        (17900, 0, 0, False), (18100, 0, 0, True), (18100, 0, 1, False), (18100, 1, 0, False),
        (18899, 0, 1, False), (18901, 0, 1, True), (18901, 1, 1, True), (18100, 0, '', False)]
    for el, pend, hold, want in cases:
        env = dict(os.environ, EL=str(el), PENDING=str(pend), BG_HOLD=str(hold))
        if hold == '':
            env.pop('BG_HOLD')
        r = subprocess.run(['bash', '-c', f'if {cond}; then echo HANDOFF; else echo STAY; fi'], env=env,
                           capture_output=True, text=True)
        assert r.stdout.strip() == ('HANDOFF' if want else 'STAY'), (el, pend, hold, r.stdout)
