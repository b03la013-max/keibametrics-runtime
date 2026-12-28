"""n505 (Drive HQ3_LOCAL_CP057 l71_paced.patch): 組合せオッズの受信時刻と発走後の値の除外（B10 n461 の守り、証拠のみ）.

旧処理は client.get の前の時刻を fetched_at にしていたので、61 秒の間隔待ちの後に発走を越えて届いた値も
発走前の OK として保存できた。修正後は要求開始（requested_at）と受信完了（received_at）を分け、
受信が発走以降・時刻の逆転・時差なしなら値を保存しない。本番の券面・締切・署名・配信は不変。
"""
import json
import time
from datetime import datetime, timedelta, timezone

from runtime.local_autopilot import combo_odds as co
from runtime.local_autopilot import rakuten as rk

JST = timezone(timedelta(hours=9))
NOW = datetime(2026, 12, 28, 15, 0, tzinfo=JST)


def page(rows):
    body = ''.join(f'<tr><td>{i + 1}</td><td>{c}</td><td class="x"><span class="o">{o}</span></td></tr>'
                   for i, (c, o) in enumerate(rows))
    return '<html><table><tbody class="rank">' + body + '</tbody></table></html>'


PAGES = {'sanrentan': page([('1-2-3', '30.0')]), 'sanrenfuku': page([('1-2-3', '5.0')]),
         'umatan': page([('1-2', '4.0')])}


class Clock:
    def __init__(self, t):
        self.t = t

    def __call__(self):
        return self.t


class SlowClient:
    """get() advances the virtual clock by the pacing wait plus the response time."""

    def __init__(self, clock, wait_s, resp_s):
        self.clock, self.wait_s, self.resp_s, self.calls = clock, wait_s, resp_s, []

    def _allowed(self, path):
        return True

    def get(self, path):
        self.calls.append(path)
        self.clock.t += timedelta(seconds=self.wait_s + self.resp_s)
        self.wait_s = 0
        return PAGES[path.split('/')[2]]


def receipt_for(post):
    def receipt(requested, received):
        a, b = datetime.fromisoformat(requested), datetime.fromisoformat(received)
        if a.utcoffset() is None or b.utcoffset() is None or b < a:
            return 'TIME_UNVERIFIED'
        if b >= post:
            return 'RECEIVED_AT_OR_AFTER_POST'
        return None
    return receipt


def test_late_quote_is_not_saved_as_prestart():
    clock = Clock(NOW)
    post = NOW + timedelta(seconds=31)
    c = SlowClient(clock, wait_s=61, resp_s=1)        # 発走31秒前に開始、61秒待ち＋1秒 → 発走31秒後に受信
    r = co.fetch(c, 'R', now=lambda: clock().isoformat(), receipt=receipt_for(post))
    assert r['stopped'] == 'RECEIVED_AT_OR_AFTER_POST'
    assert r['odds'] == {} and set(r['kinds'].values()) == {'MISSING'}
    a = r['audit']['sanrentan']
    assert a['rejected'] == 'RECEIVED_AT_OR_AFTER_POST'
    assert a['requested_at'] == NOW.isoformat() and a['received_at'] == (NOW + timedelta(seconds=62)).isoformat()
    assert len(c.calls) == 1                           # 次の券種は取りに行かない


def test_first_kind_kept_second_rejected():
    clock = Clock(NOW)
    post = NOW + timedelta(seconds=300)
    c = SlowClient(clock, wait_s=0, resp_s=154)        # 1番目は 154 秒後（発走前）、2番目は 308 秒後（発走後）
    r = co.fetch(c, 'R', now=lambda: clock().isoformat(), receipt=receipt_for(post))
    assert r['kinds']['sanrentan'] == 'OK' and r['odds']['sanrentan'] == {'1-2-3': 30.0}
    assert r['kinds']['sanrenfuku'] == 'MISSING' and 'sanrenfuku' not in r['odds']
    assert r['stopped'] == 'RECEIVED_AT_OR_AFTER_POST'
    assert r['audit']['sanrentan']['fetched_at'] == r['audit']['sanrentan']['received_at']


def test_received_time_recorded_not_start_time():
    clock = Clock(NOW)
    c = SlowClient(clock, wait_s=61, resp_s=1)
    r = co.fetch(c, 'R', now=lambda: clock().isoformat())
    got = [r['audit'][k]['received_at'] for k in ('sanrentan', 'sanrenfuku', 'umatan')]
    assert got == [(NOW + timedelta(seconds=s)).isoformat() for s in (62, 63, 64)]
    assert r['audit']['sanrentan']['requested_at'] == NOW.isoformat()


def test_naive_or_reversed_time_is_unverified():
    rc = receipt_for(NOW + timedelta(hours=1))
    assert rc('2026-12-28T15:00:00', '2026-12-28T15:00:01') == 'TIME_UNVERIFIED'
    assert rc(NOW.isoformat(), (NOW - timedelta(seconds=1)).isoformat()) == 'TIME_UNVERIFIED'
    assert rc(NOW.isoformat(), (NOW + timedelta(seconds=1)).isoformat()) is None


def test_admitted_recheck_stops_before_request():
    clock = Clock(NOW)
    c = SlowClient(clock, wait_s=0, resp_s=1)
    r = co.fetch(c, 'R', stop=lambda: None, admitted=lambda: 'POST_WINDOW', now=lambda: clock().isoformat())
    assert c.calls == [] and r['stopped'] == 'POST_WINDOW'


def race(post_s, **kw):
    r = {'rid': '202612281234', 'status': 'PREDICTED', 'post_current': (NOW + timedelta(seconds=post_s)).isoformat(),
         'check10': {'finished_at': NOW.isoformat()}}
    r.update(kw)
    return r


def test_due_rejects_cancelled_and_future_check10(monkeypatch):
    from runtime.local_autopilot import run
    monkeypatch.delenv('KM_LOCAL_COMBO_ODDS', raising=False)
    assert run.combo_odds_due(race(300), NOW)
    assert not run.combo_odds_due(race(300, status='CANCELLED'), NOW)
    assert not run.combo_odds_due(race(300, check10={'finished_at': (NOW + timedelta(seconds=5)).isoformat()}), NOW)
    assert not run.combo_odds_due(race(300, check10={'finished_at': '2026-12-28T15:00:00'}), NOW)


class Reader:
    def __init__(self, client):
        self.client = client


def real_client(last_epoch, delay=61.0):
    c = rk.Client.__new__(rk.Client)
    c.delay = delay
    c.state = {'last_request_epoch': last_epoch, 'robots': {'at': NOW.timestamp() - 60}}
    c.calls = []
    c._allowed = lambda path: True

    def get(path):
        c.calls.append(path)
        return PAGES[path.split('/')[2]]
    c.get = get
    c.get_large = lambda path, max_bytes: get(path)       # B10 combo bytes（2026-12-29）：証拠の取得は get_large を使う
    return c


def test_job_reserves_pacing_wait_before_post(tmp_path, monkeypatch):
    from runtime.local_autopilot import run
    monkeypatch.setattr(run, 'now_jst', lambda: NOW)
    monkeypatch.delenv('KM_LOCAL_AUTOPILOT_OUT', raising=False)
    r = race(63)                                           # 発走63秒前、直前の要求直後 → 61秒待ち＋余裕で発走を越える
    c = real_client(NOW.timestamp())
    run.combo_odds_job(Reader(c), {'races': {'K': r}}, r, 'K', tmp_path, time.monotonic(), 480)
    assert c.calls == [] and r['combo_odds']['stopped'] == 'POST_WINDOW'
    r2 = race(300)                                         # 間隔待ち不要・発走300秒前 → 取得する
    c2 = real_client(NOW.timestamp() - 120)
    run.combo_odds_job(Reader(c2), {'races': {'K': r2}}, r2, 'K', tmp_path, time.monotonic(), 480)
    d = json.loads((tmp_path / 'odds' / 'K.combo.json').read_text())
    assert d['kinds']['sanrentan'] == 'OK' and len(c2.calls) == 3


def test_job_pacing_unknown_and_robots_refresh(tmp_path, monkeypatch):
    from runtime.local_autopilot import run
    monkeypatch.setattr(run, 'now_jst', lambda: NOW)
    monkeypatch.delenv('KM_LOCAL_AUTOPILOT_OUT', raising=False)
    r = race(300)
    c = real_client(NOW.timestamp() + 999)                 # 未来の最終要求時刻 → 不明
    run.combo_odds_job(Reader(c), {'races': {'K': r}}, r, 'K', tmp_path, time.monotonic(), 480)
    assert c.calls == [] and r['combo_odds']['stopped'] == 'PACING_UNKNOWN'
    r = race(300)
    c = real_client(NOW.timestamp() - 120)
    c.state['robots'] = {}
    run.combo_odds_job(Reader(c), {'races': {'K': r}}, r, 'K', tmp_path, time.monotonic(), 480)
    assert c.calls == [] and r['combo_odds']['stopped'] == 'ROBOTS_REFRESH_DUE'


def test_ban_first_prediction_window_blocks_only_optional_evidence(tmp_path, monkeypatch):
    from runtime.local_autopilot import run
    day = NOW.date().isoformat()
    (tmp_path / day).mkdir()
    post = NOW + timedelta(minutes=30)                     # ばんえいの初回予測（T-35）前後
    (tmp_path / day / 'queue.json').write_text(json.dumps({'races': {'BAN_07': {'state': 'DISCOVERED',
                                                                               'post': post.isoformat()}}}))
    assert run.ban_deadline_soon(day, NOW, minutes=2, root=tmp_path, include_first=True)
    assert not run.ban_deadline_soon(day, NOW, minutes=2, root=tmp_path)            # 既存の呼び出しは不変
    empty = tmp_path / 'none'
    assert not run.ban_deadline_soon(day, NOW, minutes=2, root=empty, include_first=True)
    monkeypatch.setenv('KM_LOCAL_AUTOPILOT_OUT', str(tmp_path))
    assert run.ban_deadline_soon(day, NOW, minutes=2, root=empty, include_first=True)
    assert not run.ban_deadline_soon(day, NOW, minutes=2, root=empty)
