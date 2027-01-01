"""Mac data-clone step: a run that died half-way (disk full 2026-12-29) must not block the next runs (2027-01-01 19:16)."""
import re
import subprocess
from pathlib import Path

WF = Path(__file__).resolve().parents[1] / '.github/workflows/km-local-race-day-autopilot.yml'
BR = 'local-autopilot-data'


def git(d, *a):
    return subprocess.run(['git', '-C', str(d), '-c', 'user.name=t', '-c', 'user.email=t@t', *a],
                          check=True, capture_output=True, text=True).stdout


def update_commands():
    """The lines of the real workflow step between the fetch and the gc."""
    s = WF.read_text()
    block = s[s.index('name: Data branch (Mac, persistent clone)'):s.index('name: Run autopilot worker')]
    lines = [x.strip() for x in block.splitlines()]
    i = next(k for k, x in enumerate(lines) if re.search(r'fetch -q --depth 1 origin', x))
    j = next(k for k, x in enumerate(lines) if 'gc --auto' in x)
    return '\n'.join(lines[i:j])


def test_dirty_clone_is_brought_to_the_published_state(tmp_path):
    src, c = tmp_path / 'src', tmp_path / 'clone'
    src.mkdir()
    git(src, 'init', '-q', '-b', BR)
    (src / 'queue.json').write_text('1')
    (src / 'old.json').write_text('old')
    git(src, 'add', '-A'), git(src, 'commit', '-qm', 'a')
    subprocess.run(['git', 'clone', '-q', '--single-branch', '-b', BR, f'file://{src}', str(c)], check=True)
    (src / 'queue.json').write_text('2')
    (src / 'rev.json').write_text('published')
    git(src, 'rm', '-q', 'old.json'), git(src, 'add', '-A'), git(src, 'commit', '-qm', 'b')
    # what the crash left: a modified tracked file, an untracked file that now exists upstream, a stray file, a lock
    (c / 'queue.json').write_text('half')
    (c / 'rev.json').write_text('half')
    (c / 'stray.json').write_text('x')
    (c / '.git' / 'index.lock').write_text('')
    r = subprocess.run(['bash', '-c', 'set -euo pipefail\nC="$1"\n' + update_commands(), '_', str(c)],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert git(c, 'rev-parse', 'HEAD') == git(src, 'rev-parse', 'HEAD')
    assert git(c, 'status', '--porcelain') == ''
    assert (c / 'queue.json').read_text() == '2' and (c / 'rev.json').read_text() == 'published'
    assert not (c / 'stray.json').exists() and not (c / 'old.json').exists()
