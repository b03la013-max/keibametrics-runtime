"""ばんえいの配信 Issue（#429）も GitHub の 2,500 コメント上限で 403 になる（地方 #424 は 2026-12-14 に到達、司令部20 P0-01、
Drive 精読 q-1201）。上限の手前で続きの Issue へ移り、上限の 403 でも続きへ送り直す。他の 403 は上げる。"""
import io
import sys
import urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime' / 'banei_autopilot'))

import run  # noqa: E402


def _err():
    return urllib.error.HTTPError('u', 403, 'Forbidden', {}, io.BytesIO(b''))


def _fake(issues, calls):
    def gh(method, path, body=None):
        calls.append((method, path))
        if method == 'POST' and path.endswith('/comments'):
            num = path.split('/issues/')[1].split('/')[0]
            if issues[num]['comments'] >= 2500:
                raise _err()
            issues[num]['comments'] += 1
            return {'created_at': 't', 'html_url': f'h/{num}'}
        if method == 'GET' and '/issues?' in path:
            return [dict(v, number=int(k)) for k, v in sorted(issues.items(), key=lambda kv: -int(kv[0]))]
        if method == 'GET' and '/issues/' in path:
            num = path.rsplit('/', 1)[1]
            return dict(issues[num], number=int(num))
        if method == 'POST' and path.endswith('/issues'):
            n = str(max(int(k) for k in issues) + 1)
            issues[n] = {'title': body['title'], 'comments': 0, 'state': 'open', 'locked': False}
            return {'number': int(n)}
        raise AssertionError(path)
    return gh


def _reset(monkeypatch, gh):
    monkeypatch.setattr(run, '_gh', gh)
    monkeypatch.setattr(run, '_ISSUE_NEXT', {})
    monkeypatch.setattr(run, '_ISSUE_CHECKED', set())


def test_rolls_over_before_the_cap_and_sticks(monkeypatch):
    issues = {'429': {'title': 'ばんえい（帯広）自動予想 配信', 'comments': 2460, 'state': 'open', 'locked': False}}
    calls = []
    _reset(monkeypatch, _fake(issues, calls))
    assert run.post_issue_comment('429', {'body': 'x'})['html_url'] == 'h/430'
    assert issues['430']['title'] == 'ばんえい（帯広）自動予想 配信（続き1）'
    assert issues['429']['comments'] == 2460
    calls.clear()
    run.post_issue_comment('429', {'body': 'y'})
    assert calls == [('POST', f'/repos/{run.REPO}/issues/430/comments')]


def test_room_left_posts_to_the_same_issue(monkeypatch):
    issues = {'429': {'title': 'T', 'comments': 251, 'state': 'open', 'locked': False}}
    _reset(monkeypatch, _fake(issues, []))
    assert run.post_issue_comment('429', {'body': 'x'})['html_url'] == 'h/429'
    assert set(issues) == {'429'}


def test_full_403_mid_run_moves_on(monkeypatch):
    issues = {'429': {'title': 'T', 'comments': 100, 'state': 'open', 'locked': False}}
    _reset(monkeypatch, _fake(issues, []))
    run.post_issue_comment('429', {'body': 'x'})          # checked once with room
    issues['429']['comments'] = 2500                      # filled by another writer
    assert run.post_issue_comment('429', {'body': 'y'})['html_url'] == 'h/430'


def test_existing_continuation_is_reused(monkeypatch):
    issues = {'429': {'title': 'T', 'comments': 2500, 'state': 'open', 'locked': False},
              '500': {'title': 'T（続き1）', 'comments': 3, 'state': 'open', 'locked': False}}
    _reset(monkeypatch, _fake(issues, []))
    assert run.post_issue_comment('429', {'body': 'x'})['html_url'] == 'h/500'
    assert set(issues) == {'429', '500'}


def test_other_403_propagates(monkeypatch):
    issues = {'429': {'title': 'T', 'comments': 10, 'state': 'open', 'locked': False}}

    def gh(method, path, body=None):
        if method == 'POST':
            raise _err()
        return dict(issues['429'], number=429)
    _reset(monkeypatch, gh)
    try:
        run.post_issue_comment('429', {'body': 'x'})
    except urllib.error.HTTPError:
        pass
    else:
        raise AssertionError('expected the 403 to propagate')
    assert run._ISSUE_NEXT == {}
