"""n422 (#826, Astra LOCAL issue): a timeout in /health vs /source/acquire before the first stage mark is told apart in
summary.opening_call_failure (fixed labels and numbers only). The HOLD result and the call order are unchanged."""
from datetime import datetime, timedelta, timezone

from runtime.local_autopilot import formal_rakuten as fr

NOW = datetime(2026, 12, 21, 10, 0, tzinfo=timezone.utc)
RACE = {'venue_id': 'SAG', 'race_no': 9, 'race_date': '2026-12-21', 'rid': 'X', 'post_current': '19:00'}


def _setup(monkeypatch, fail_on):
    calls = []

    def call(base, path, payload=None, timeout=240):
        calls.append(path)
        if path == fail_on:
            raise TimeoutError('timed out https://secret.example/path')
        if path == '/health':
            return 200, {'status': 'READY', 'receipt_public_key_b64': 'AA=='}
        return 200, {}
    monkeypatch.setattr(fr, '_now', lambda: NOW)
    monkeypatch.setattr(fr, 'resolve_authority', lambda now: {'consumption': {'krs_input_authority': 'x'}})
    monkeypatch.setattr(fr, '_endpoint', lambda: 'http://x')
    monkeypatch.setattr(fr, '_call', call)
    monkeypatch.setattr(fr.POLICY_PATH.__class__, 'read_text', lambda self, *a, **k: '{}')
    return calls


def test_health_and_acquire_timeouts_are_told_apart(monkeypatch):
    out = {}
    for path in ('/health', '/source/acquire'):
        calls = _setup(monkeypatch, path)
        s, arts = fr.run_formal(RACE, None, NOW + timedelta(minutes=5))
        assert s['status'] == 'HOLD' and s['first_failed_stage'] == 'INTERNAL' and s['stages'] == {}
        assert arts == {} or 'source_receipt' not in arts
        out[path] = (s['opening_call_failure'], calls)
    h, ha = out['/health']
    a, aa = out['/source/acquire']
    assert h['phase'] == 'HEALTH' and h['timeout_s'] == 30 and h['type'] == 'TimeoutError'
    assert a['phase'] == 'ACQUIRE' and a['timeout_s'] == 200 and a['type'] == 'TimeoutError'
    assert ha == ['/health'] and aa == ['/health', '/source/acquire']
    assert h['remaining_s'] == 300.0
    assert 'secret' not in repr(h) and 'secret' not in repr(a)


def test_not_ready_stays_a_formal_stop_without_probe(monkeypatch):
    _setup(monkeypatch, None)
    monkeypatch.setattr(fr, '_call', lambda *a, **k: (503, {'status': 'DOWN'}))
    s, _ = fr.run_formal(RACE, None, NOW + timedelta(minutes=5))
    assert s['first_failed_stage'] == 'SOURCE_FREEZE' and 'opening_call_failure' not in s
