"""B10 n461 (Drive KM_LOCAL_20261225_47R 反省 P0): 地方の発走前 組合せオッズの記録（証拠のみ）."""
import json
import time
from datetime import datetime, timedelta, timezone

from runtime.local_autopilot import combo_odds as co

JST = timezone(timedelta(hours=9))
NOW = datetime(2026, 12, 28, 15, 0, tzinfo=JST)


def page(rows, closed=True):
    body = ''.join(f'<tr><td>{i + 1}</td><td>{c}</td><td class="x"><span class="o">{o}</span></td></tr>'
                   for i, (c, o) in enumerate(rows))
    return '<html><table><tbody class="rank">' + body + ('</tbody></table></html>' if closed else '')


class FakeClient:
    def __init__(self, pages=None, fail=None, allowed=True):
        self.pages, self.fail, self.allowed, self.calls = pages or {}, fail, allowed, []

    def _allowed(self, path):
        return self.allowed

    def get(self, path):
        self.calls.append(path)
        if self.fail and self.fail in path:
            raise RuntimeError('HTTP_403:' + path)
        return self.pages.get(path.split('/')[2], '')


def test_parse_ordered_unordered_and_unsold():
    h = page([('3-1-2', '12.5'), ('1→2→3', '1,234.0'), ('4-5-6', '0.0')])
    assert co.parse_odds_rank(h, True) == {(3, 1, 2): 12.5, (1, 2, 3): 1234.0}
    assert co.parse_odds_rank(h, False) == {(1, 2, 3): 1234.0}
    assert co.parse_odds_rank(page([('2-1', '8.1')]), True, 2) == {(2, 1): 8.1}
    assert co.parse_odds_rank(None, True) == {}


def test_classify_three_kinds_of_missing():
    full = page([('1-2-3', '10.0'), ('1-3-2', '20.0')])
    assert co.classify(co.odds_rank_audit(full), 2) == 'OK'
    assert co.classify(None, 0) == 'MISSING'
    assert co.classify(co.odds_rank_audit('<html></html>'), 0) == 'INVALID'
    assert co.classify(co.odds_rank_audit(full), 0) == 'INVALID'
    assert co.classify(co.odds_rank_audit(page([('1-2-3', '10.0')], closed=False)), 1) == 'PARTIAL'
    assert co.classify(co.odds_rank_audit(page([('1-2-3', '10.0'), ('1-3-2', '0.0')])), 1) == 'PARTIAL'


def test_fetch_all_kinds():
    c = FakeClient({'sanrentan': page([('1-2-3', '30.0')]), 'sanrenfuku': page([('3-2-1', '5.0')]),
                    'umatan': page([('1-2', '4.0')])})
    r = co.fetch(c, '202612281234', now=lambda: 'T')
    assert r['kinds'] == {'sanrentan': 'OK', 'sanrenfuku': 'OK', 'umatan': 'OK'} and r['stopped'] is None
    assert r['odds']['sanrenfuku'] == {'1-2-3': 5.0} and r['odds']['umatan'] == {'1-2': 4.0}
    assert c.calls == ['/odds/sanrentan/RACEID/202612281234', '/odds/sanrenfuku/RACEID/202612281234',
                       '/odds/umatan/RACEID/202612281234']
    assert 'sha256' in r['audit']['sanrentan'] and r['audit']['sanrentan']['fetched_at'] == 'T'


def test_fetch_stops_without_requests_and_never_raises():
    c = FakeClient({'sanrentan': page([('1-2-3', '30.0')])})
    seq = iter([None, 'CHECK10_SOON'])
    r = co.fetch(c, 'R', stop=lambda: next(seq))
    assert len(c.calls) == 1 and r['stopped'] == 'CHECK10_SOON'
    assert r['kinds'] == {'sanrentan': 'OK', 'sanrenfuku': 'MISSING', 'umatan': 'MISSING'}
    c = FakeClient(fail='sanrentan')
    r = co.fetch(c, 'R')
    assert r['stopped'].startswith('RuntimeError:HTTP_403') and len(c.calls) == 1
    assert set(r['kinds'].values()) == {'MISSING'} and r['odds'] == {}
    c = FakeClient(allowed=False)
    r = co.fetch(c, 'R')
    assert r['stopped'] == 'ROBOTS_DISALLOWED' and c.calls == []


def race(post_min, **kw):
    r = {'rid': '202612281234', 'status': 'PREDICTED', 'post_current': (NOW + timedelta(minutes=post_min)).isoformat(),
         'check10': {'finished_at': NOW.isoformat(), 'decision': 'KEEP_REVISION_1 (変更なし)'}}
    r.update(kw)
    return r


def test_due_only_after_check10_and_before_post(monkeypatch):
    from runtime.local_autopilot import run
    monkeypatch.delenv('KM_LOCAL_COMBO_ODDS', raising=False)
    assert run.combo_odds_due(race(5), NOW)
    assert not run.combo_odds_due(race(5, check10={'started_at': 'x'}), NOW)     # T-10 check not finished
    assert not run.combo_odds_due(race(5, combo_odds={'started_at': 'x'}), NOW)  # once per race
    assert not run.combo_odds_due(race(5, status='ABANDONED'), NOW)
    assert not run.combo_odds_due(race(0.4), NOW)                                 # at / after the post
    assert not run.combo_odds_due(race(30), NOW)
    monkeypatch.setenv('KM_LOCAL_COMBO_ODDS', '0')
    assert not run.combo_odds_due(race(5), NOW)


class FakeReader:
    def __init__(self, client):
        self.client = client


def test_job_writes_evidence_and_leaves_the_race_untouched(tmp_path, monkeypatch):
    from runtime.local_autopilot import run
    monkeypatch.setattr(run, 'now_jst', lambda: NOW)
    r = race(5, editions=[{'edition': '直前版'}], formal={'status': 'SIGNED_FINAL', 'ticket_count': 30})
    before = json.loads(json.dumps(r))
    q = {'races': {'URW_01': r}}
    c = FakeClient({'sanrentan': page([('1-2-3', '30.0')]), 'sanrenfuku': page([('1-2-3', '5.0')]),
                    'umatan': page([('1-2', '4.0')])})
    run.combo_odds_job(FakeReader(c), q, r, 'URW_01', tmp_path, time.monotonic(), 480)
    d = json.loads((tmp_path / 'odds' / 'URW_01.combo.json').read_text())
    assert d['kinds'] == {'sanrentan': 'OK', 'sanrenfuku': 'OK', 'umatan': 'OK'} and d['post'] == r['post_current']
    assert r['combo_odds']['kinds'] == d['kinds'] and r['combo_odds']['stopped'] is None
    assert {k: v for k, v in r.items() if k != 'combo_odds'} == before


def test_job_yields_to_another_races_check10(tmp_path, monkeypatch):
    from runtime.local_autopilot import run
    monkeypatch.setattr(run, 'now_jst', lambda: NOW)
    r = race(5)
    other = {'status': 'PREDICTED', 'post_current': (NOW + timedelta(minutes=11)).isoformat()}   # T-10 opens in 1 min
    q = {'races': {'URW_01': r, 'KSM_02': other}}
    c = FakeClient({'sanrentan': page([('1-2-3', '30.0')])})
    run.combo_odds_job(FakeReader(c), q, r, 'URW_01', tmp_path, time.monotonic(), 480)
    assert c.calls == [] and r['combo_odds']['stopped'] == 'CHECK10_SOON'
    assert set(r['combo_odds']['kinds'].values()) == {'MISSING'}


def test_job_respects_tick_budget_and_never_raises(tmp_path, monkeypatch):
    from runtime.local_autopilot import run
    monkeypatch.setattr(run, 'now_jst', lambda: NOW)
    r = race(5)
    c = FakeClient()
    run.combo_odds_job(FakeReader(c), {'races': {'K': r}}, r, 'K', tmp_path, time.monotonic() - 400, 480)
    assert c.calls == [] and r['combo_odds']['stopped'] == 'TICK_BUDGET'
    r2 = race(5, post_current='not-a-time')
    run.combo_odds_job(FakeReader(c), {'races': {'K': r2}}, r2, 'K', tmp_path, time.monotonic(), 480)
    assert 'error' in r2['combo_odds']
