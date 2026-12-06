"""P0 (2026-12-06 R9): 実行の空白で直前見直しの時間帯を逃したとき、黙って飛ばさず記録・警告し、発走前ならオッズ（証拠）を取る。"""
import os
import sys
from datetime import timedelta, datetime

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
sys.path.insert(0, os.path.dirname(__file__))
import run  # noqa: E402
from test_banei_v4_autopilot import FakeReader  # noqa: E402


def _predicted(tmp_path, monkeypatch):
    day = '2026-11-21'
    out = tmp_path / day
    out.mkdir()
    rd = FakeReader(day)
    q = run.discover(rd, day, out)
    post = datetime.fromisoformat(q['races']['01']['post'])
    monkeypatch.setattr(run, 'now_jst', lambda: post - timedelta(minutes=20))
    q = run.tick(day, out, rd, {})
    q['races']['01']['delivered'] = 'x'
    run.dump(out / 'queue.json', q)
    return day, out, rd, post


def test_missed_check10_window_is_recorded_and_odds_fetched(tmp_path, monkeypatch):
    day, out, rd, post = _predicted(tmp_path, monkeypatch)
    called = []
    monkeypatch.setattr(run, 'fetch_odds', lambda reader, q, key, o: called.append(key))
    monkeypatch.setattr(run, 'check10', lambda *a, **k: (_ for _ in ()).throw(AssertionError('window passed')))
    monkeypatch.setattr(run, 'now_jst', lambda: post - timedelta(minutes=5, seconds=53))   # 12/06 R9: 18:24:07
    q = run.tick(day, out, rd, {})
    r = q['races']['01']
    assert r['check10']['decision'].startswith('MISSED_WINDOW')
    assert r.get('effective') is None and r['state'] == 'PREDICTION_COMPLETE'   # Rev1 stays
    assert '01' in called
    assert 'CHECK10_MISSED' in (out / 'autopilot_log.txt').read_text()
    assert 'CHECK10_MISSED:01' in q.get('alerts', {})


def test_missed_after_post_does_not_fetch_odds(tmp_path, monkeypatch):
    day, out, rd, post = _predicted(tmp_path, monkeypatch)
    called = []
    monkeypatch.setattr(run, 'fetch_odds', lambda reader, q, key, o: called.append(key))
    monkeypatch.setattr(run, 'now_jst', lambda: post + timedelta(minutes=1))
    q = run.tick(day, out, rd, {})
    assert q['races']['01']['check10']['decision'].startswith('MISSED_WINDOW')
    assert called == []


def test_normal_window_still_runs_check10(tmp_path, monkeypatch):
    day, out, rd, post = _predicted(tmp_path, monkeypatch)
    monkeypatch.setattr(run, 'now_jst', lambda: post - timedelta(minutes=9))
    q = run.tick(day, out, rd, {})
    assert q['races']['01']['check10']['decision'].startswith('KEEP_REVISION_1')
    assert 'CHECK10_MISSED' not in (out / 'autopilot_log.txt').read_text()
    assert not any(k.startswith('CHECK10_MISSED') for k in q.get('alerts', {}))
