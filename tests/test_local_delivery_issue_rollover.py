"""Delivery issue #424 reached GitHub's 2,500-comment cap on 2026-12-14 (every send after 15:23 JST got HTTP 403).
_post_comment must move on to a continuation issue and keep using it."""
import io
import urllib.error

from runtime.local_autopilot import run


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
            return {'id': 1, 'created_at': 't', 'html_url': f'h/{num}'}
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


def test_full_issue_rolls_over_once_and_sticks(monkeypatch):
    issues = {'424': {'title': 'LOCAL 本人配信（地方版・発走前予想・買い目）', 'comments': 2500, 'state': 'open', 'locked': False}}
    calls = []
    monkeypatch.setattr(run, '_gh', _fake(issues, calls))
    monkeypatch.setattr(run, '_DELIVERY_ISSUE_NEXT', {})
    c = run._post_comment('424', {'body': 'x'})
    assert c['html_url'] == 'h/425'
    assert issues['425']['title'] == 'LOCAL 本人配信（地方版・発走前予想・買い目）（続き1）'
    calls.clear()
    run._post_comment('424', {'body': 'y'})
    assert calls == [('POST', f'/repos/{run.DELIVERY_REPO}/issues/425/comments')]
    assert issues['425']['comments'] == 2


def test_existing_continuation_is_reused(monkeypatch):
    issues = {'424': {'title': 'T', 'comments': 2500, 'state': 'open', 'locked': False},
              '500': {'title': 'T（続き1）', 'comments': 3, 'state': 'open', 'locked': False}}
    monkeypatch.setattr(run, '_gh', _fake(issues, []))
    monkeypatch.setattr(run, '_DELIVERY_ISSUE_NEXT', {})
    assert run._post_comment('424', {'body': 'x'})['html_url'] == 'h/500'
    assert set(issues) == {'424', '500'}


def test_other_403_is_not_a_rollover(monkeypatch):
    issues = {'424': {'title': 'T', 'comments': 10, 'state': 'open', 'locked': False}}
    def gh(method, path, body=None):
        if method == 'POST':
            raise _err()
        return dict(issues['424'], number=424)
    monkeypatch.setattr(run, '_gh', gh)
    monkeypatch.setattr(run, '_DELIVERY_ISSUE_NEXT', {})
    try:
        run._post_comment('424', {'body': 'x'})
    except urllib.error.HTTPError:
        pass
    else:
        raise AssertionError('expected the 403 to propagate')
    assert run._DELIVERY_ISSUE_NEXT == {}
