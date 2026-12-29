"""n528 (HQ3_FAMILY_PFS_CP023 F38): 配信の前後のローカル時刻・受信側の時刻・版・凍結時刻・券面SHAを記録する（記録のみ）。
12/29 帯広10R で凍結と受信側の作成時刻が同じ秒に入り、到着順を判断できなかった（FIRST_TIME）。
送信・締切判定・再試行・delivered の値は変えない。時刻の取得が失敗しても二度送らない。"""
import os
import sys
from datetime import datetime, timedelta

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
sys.path.insert(0, os.path.dirname(__file__))
import run  # noqa: E402
from test_banei_v4_autopilot import FakeReader  # noqa: E402


def _frozen(tmp_path, monkeypatch):
    day = '2026-11-21'
    out = tmp_path / day
    out.mkdir()
    rd = FakeReader(day)
    q = run.discover(rd, day, out)
    post = datetime.fromisoformat(q['races']['01']['post'])
    monkeypatch.setattr(run, 'now_jst', lambda: post - timedelta(minutes=20))
    q = run.tick(day, out, rd, {})
    q['races']['01'].pop('delivered', None)
    q['races']['01'].pop('delivery_clock', None)
    monkeypatch.setenv('KM_BAN_DELIVERY_ISSUE', '1')
    return q, out, post


def test_clock_recorded_around_post(tmp_path, monkeypatch):
    q, out, post = _frozen(tmp_path, monkeypatch)
    sent = []
    monkeypatch.setattr(run, 'post_issue_comment',
                        lambda issue, body: sent.append(1) or {'created_at': '2026-11-21T06:00:00Z', 'html_url': 'u'})
    run.deliver(q, '01', out)
    r = q['races']['01']
    assert len(sent) == 1 and r['delivered'] == '2026-11-21T06:00:00Z'      # unchanged meaning
    c = r['delivery_clock']
    assert c['remote_created_at'] == '2026-11-21T06:00:00Z' and c['rev'] == 1
    assert c['started_at'] and c['returned_at'] and '.' in c['started_at']   # microseconds kept
    assert c['frozen_at'] == r['frozen_at'] and c['ticket_sha256'] == r['ticket_sha256']


def test_clock_failure_does_not_resend_or_block(tmp_path, monkeypatch):
    q, out, post = _frozen(tmp_path, monkeypatch)
    sent = []
    monkeypatch.setattr(run, 'post_issue_comment',
                        lambda issue, body: sent.append(1) or {'created_at': 'z', 'html_url': 'u'})

    class Bad:
        def isoformat(self, **k):
            raise ValueError('clock')

        def __ge__(self, other):
            return False

        def strftime(self, fmt):
            return '00:00:00 '
    monkeypatch.setattr(run, 'now_jst', lambda: Bad())
    run.deliver(q, '01', out)
    r = q['races']['01']
    assert len(sent) == 1 and r['delivered'] == 'z'
    assert r['delivery_clock']['started_at'] is None and r['delivery_clock']['returned_at'] is None
    run.deliver(q, '01', out)                                                # already delivered: no second post
    assert len(sent) == 1


def test_failed_post_records_no_clock(tmp_path, monkeypatch):
    q, out, post = _frozen(tmp_path, monkeypatch)

    def boom(issue, body):
        raise TimeoutError('read timed out')
    monkeypatch.setattr(run, 'post_issue_comment', boom)
    run.deliver(q, '01', out)
    r = q['races']['01']
    assert 'delivery_clock' not in r and r['delivery_error'].startswith('TimeoutError')
