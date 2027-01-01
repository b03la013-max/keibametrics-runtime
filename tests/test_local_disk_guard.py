"""P0 2026-12-29: the Mac disk filled up, the worker died and two races went undelivered."""
import os
import subprocess
from pathlib import Path

import pytest

yaml = pytest.importorskip('yaml')
WF = Path(__file__).parents[1] / '.github/workflows/km-local-race-day-autopilot.yml'


def _run(tmp_path, avail, runner='mac', curl_ok=True):
    run = next(s['run'] for s in yaml.safe_load(WF.read_text())['jobs']['autopilot']['steps'] if s.get('name') == 'Run autopilot worker')
    a = run.index('if [ "$RUNNER_CHOICE" = "mac" ] && [ "$MODE" = "loop" ]')
    guard = run[a:run.index('D="${RACE_DATE:-')]
    for n, body in (('df', f"printf 'FS 1024-blocks Used Available Capacity Mounted\\nd 1 1 {avail} 1%% /\\n'"),
                    ('curl', 'echo "$@" >> "$LOG"; ' + ('exit 0' if curl_ok else 'exit 22'))):
        (tmp_path / n).write_text(f'#!/bin/bash\n{body}\n'); (tmp_path / n).chmod(0o755)
    env = dict(os.environ, PATH=f"{tmp_path}:{os.environ['PATH']}", LOG=str(tmp_path / 'log'), RUNNER_CHOICE=runner, MODE='loop', RACE_DATE='',
               GH_TOKEN='x', GITHUB_REPOSITORY='o/r', HOME=str(tmp_path))
    r = subprocess.run(['bash', '-uo', 'pipefail', '-c', f'while :; do\n{guard}\necho RACE_WORK; break\ndone'], env=env, capture_output=True, text=True)
    log = tmp_path / 'log'
    return r.stdout, log.read_text() if log.exists() else ''


def test_low_disk_hands_over_before_the_crash(tmp_path):
    out, log = _run(tmp_path, 2 * 1048576)
    assert 'DISK_HANDOFF' in out and 'RACE_WORK' not in out
    assert '"runner":"github"' in log and 'issues/720/comments' in log


@pytest.mark.parametrize('kw', [{'avail': 50 * 1048576}, {'avail': 'n/a'}, {'avail': 0, 'runner': 'github'}, {'avail': 0, 'curl_ok': False}])
def test_otherwise_the_race_work_goes_on(tmp_path, kw):
    out, _ = _run(tmp_path, **kw)
    assert 'RACE_WORK' in out and 'DISK_HANDOFF' not in out
