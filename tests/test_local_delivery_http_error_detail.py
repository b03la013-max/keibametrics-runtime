"""司令部20 2026-12-14（Drive q-1201）P0-02：配信の HTTP エラーを分類できる要点（機密値なし）を記録する。記録のみ。"""
import io
import json
import urllib.error

from runtime.local_autopilot import run


def _err(code, body, headers=None):
    return urllib.error.HTTPError('u', code, 'x', headers or {}, io.BytesIO(body))


def test_detail_reads_message_and_rate_headers():
    d = run._http_error_detail(_err(403, json.dumps({'message': 'API rate limit exceeded for installation'}).encode(),
                                    {'X-RateLimit-Remaining': '0', 'X-RateLimit-Reset': '1765700000',
                                     'X-GitHub-Request-Id': 'AB:CD'}), 424)
    assert d['code'] == 403 and d['issue'] == '424'
    assert d['message'].startswith('API rate limit exceeded')
    assert d['ratelimit_remaining'] == '0' and d['request_id'] == 'AB:CD'
    assert d['class'] == 'RATE_LIMIT'


def test_detail_classes():
    assert run._http_error_detail(_err(401, b'{"message":"Bad credentials"}'))['class'] == 'AUTH'
    assert run._http_error_detail(_err(403, b'{"message":"Resource not accessible"}'))['class'] == 'FORBIDDEN'
    assert run._http_error_detail(_err(500, b'oops'))['class'] == 'OTHER'
    assert run._http_error_detail(_err(429, b'', {'Retry-After': '60'}))['class'] == 'RATE_LIMIT'


def test_detail_never_raises_on_unreadable_body():
    class E(Exception):
        code = 403
        headers = None

        def read(self):
            raise OSError('closed')
    d = run._http_error_detail(E())
    assert d['message'] is None and d['class'] == 'FORBIDDEN'


def test_post_comment_logs_detail_and_still_propagates(monkeypatch):
    logged = []
    monkeypatch.setattr(run, 'log', lambda *a: logged.append(a))
    monkeypatch.setattr(run, '_DELIVERY_ISSUE_NEXT', {})
    monkeypatch.setattr(run, '_DELIVERY_ISSUE_CHECKED', {'424'})

    def gh(method, path, body=None):
        if method == 'POST':
            raise _err(403, b'{"message":"Must have admin rights"}')
        return {'number': 424, 'comments': 10, 'state': 'open', 'locked': False}
    monkeypatch.setattr(run, '_gh', gh)
    try:
        run._post_comment('424', {'body': 'x'})
    except urllib.error.HTTPError:
        pass
    else:
        raise AssertionError('expected the 403 to propagate')
    rows = [a for a in logged if a and a[0] == 'DELIVERY_HTTP_ERROR']
    assert rows and json.loads(rows[0][1])['message'] == 'Must have admin rights'
    assert json.loads(rows[0][1])['class'] == 'FORBIDDEN'
