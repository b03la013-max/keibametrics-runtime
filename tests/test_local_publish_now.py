import subprocess

from runtime.local_autopilot import run


def _git(d, *a):
    return subprocess.run(['git', '-C', str(d), *a], capture_output=True, text=True, check=True).stdout


def test_publish_now_commits_and_pushes(tmp_path, monkeypatch):
    remote = tmp_path / 'remote.git'
    subprocess.run(['git', 'init', '-q', '--bare', str(remote)], check=True)
    seed = tmp_path / 'seed'
    subprocess.run(['git', 'init', '-q', '-b', 'local-autopilot-data', str(seed)], check=True)
    _git(seed, 'config', 'user.email', 'a@b'); _git(seed, 'config', 'user.name', 'a')
    (seed / 'output').mkdir(); (seed / 'output' / 'x').write_text('1')
    _git(seed, 'add', '-A'); _git(seed, 'commit', '-q', '-m', 'init')
    _git(seed, 'push', '-q', str(remote), 'HEAD:local-autopilot-data')
    data = tmp_path / 'data'
    subprocess.run(['git', 'clone', '-q', '-b', 'local-autopilot-data', str(remote), str(data)], check=True)
    _git(data, 'config', 'user.email', 'a@b'); _git(data, 'config', 'user.name', 'a')
    monkeypatch.setattr(run, 'ROOT', data / 'output')
    monkeypatch.setattr(run, 'log', lambda *a: None)
    monkeypatch.delenv('KM_LOCAL_PUBLISH_MIDTICK', raising=False)
    (data / 'output' / 'rev.json').write_text('{}')
    assert run.publish_now('SAG_03 直前版') is True
    assert 'prestart: SAG_03' in _git(remote, 'log', '-1', '--format=%s', 'local-autopilot-data')
    assert run.publish_now('nothing new') is False
    monkeypatch.setenv('KM_LOCAL_PUBLISH_MIDTICK', '0')
    (data / 'output' / 'rev2.json').write_text('{}')
    assert run.publish_now('off') is False


def test_rev2_is_published_after_delivery_but_never_before_a_due_t10_check():
    from datetime import datetime
    now = datetime.fromisoformat('2026-12-20T14:41:00+09:00')
    base = {'rid': 'x', 'formal': {'status': 'SIGNED_FINAL'}, 'check10': None, 'status': 'FORMAL'}
    done = {**base, 'post_current': '2026-12-20T14:50:00+09:00', 'check10': {'decision': 'REVISION_2_SIGNED'}}
    later = {**base, 'post_current': '2026-12-20T15:25:00+09:00'}
    due = {**base, 'post_current': '2026-12-20T14:49:00+09:00'}
    ready = run.rev2_publish_ready
    assert ready(['MIZ_08'], [], {'races': {'MIZ_08': done, 'MIZ_09': later}}, {'MIZ_08'}, now)
    assert ready(['MIZ_08'], [(4, 1, 'SAG_01', 'KRS')], {'races': {'MIZ_08': done}}, {'MIZ_08'}, now)
    assert not ready([], [], {'races': {'MIZ_08': done}}, set(), now)
    assert not ready(['MIZ_08'], [(0.9, 0, 'SAG_01', 'CHECK10')], {'races': {'MIZ_08': done}}, set(), now)
    assert not ready(['MIZ_08'], [], {'races': {'MIZ_08': done, 'SAG_01': due}}, {'MIZ_08'}, now)
    assert ready(['MIZ_08'], [], {'races': {'MIZ_08': done, 'SAG_01': due}}, {'MIZ_08', 'SAG_01'}, now)   # already tried


def test_tick_publishes_a_delivered_rev2_at_once(tmp_path, monkeypatch):
    """The tick pushes the Rev2 files with the queue that calls them effective, before its remaining jobs."""
    import inspect
    src = inspect.getsource(run)
    a = src.index('                    check10(reader, r, key, out)')
    b = src.index("if edition == 'KRS':", a)
    block = src[a:b]
    assert block.index("queue_now(q, out)") < block.index('publish_now(')
    assert "startswith('REVISION_2')" in block


def test_midtick_publish_writes_the_ledger_first():
    """n415 (Drive HQ3_LOCAL_CP017): each mid-tick publish carries the ledger derived from the same queue."""
    import inspect
    src = inspect.getsource(run)
    a = src.index('                    check10(reader, r, key, out)')
    b = src.index("if edition == 'KRS':", a)
    block = src[a:b]
    assert block.index("queue_now(q, out)") < block.index('ledger_now(q, out)') < block.index('publish_now(')
    c = src.index("if (cutoff(r) - now_jst()).total_seconds() < PUBLISH_NOW_MIN * 60:")
    near = src[c:src.index('publish_now(', c) + 12]
    assert 'ledger_now(q, out)' in near


def test_ledger_now_writes_and_never_raises(tmp_path, monkeypatch):
    from runtime.local_autopilot import delivery_ledger
    seen = []
    monkeypatch.setattr(delivery_ledger, 'write', lambda q, d, *a: seen.append((q, d)))
    assert run.ledger_now({'races': {}}, tmp_path) is True and seen == [({'races': {}}, tmp_path)]

    def boom(*a):
        raise ValueError('x')
    monkeypatch.setattr(delivery_ledger, 'write', boom)
    assert run.ledger_now({'races': {}}, tmp_path) is False


def test_near_cutoff_publish_saves_the_queue_before_the_ledger():
    """n418 (Drive HQ3_LOCAL_CP019, #822): the near-cutoff PAPER publish pushed the old queue.json next to a
    ledger derived from the new in-memory queue. The queue is saved first, then the ledger, then the publish."""
    import inspect
    src = inspect.getsource(run)
    c = src.index("if (cutoff(r) - now_jst()).total_seconds() < PUBLISH_NOW_MIN * 60:")
    near = src[c:src.index('publish_now(', c) + 12]
    assert near.index('queue_now(q, out)') < near.index('ledger_now(q, out)') < near.index('publish_now(')


def test_queue_now_writes_the_same_revision_and_never_raises(tmp_path, monkeypatch):
    import json as _json
    (tmp_path / 'queue.json').write_text(_json.dumps({'races': {'T_01': {'rev': 'r1'}}}))
    q = {'races': {'T_01': {'rev': 'r2'}}}
    assert run.queue_now(q, tmp_path) is True
    assert _json.loads((tmp_path / 'queue.json').read_text())['races']['T_01']['rev'] == 'r2'
    # no queue on disk yet (first edition): written as well
    d = tmp_path / 'new'
    assert run.queue_now(q, d) is True and (d / 'queue.json').exists()

    def boom(*a):
        raise OSError('disk full')
    monkeypatch.setattr(run, 'dump', boom)
    assert run.queue_now(q, tmp_path) is False   # logged; the caller still publishes
