"""n423 (#824): BAN-MG の水分差は十進で比べる（2.4−1.6 の二進誤差で 0.8 を取りこぼさない）。
n424 (#823): Rev2 の配信受領が無い・判定 KEEP と有効版 Rev2 の食い違い・締切後の送信開始を記録し、締切で警告する（記録のみ）。"""
import json
import os
import sys
from datetime import datetime, timedelta
from decimal import Decimal

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
sys.path.insert(0, os.path.dirname(__file__))
import run  # noqa: E402
from test_banei_v4_autopilot import FakeReader  # noqa: E402


def test_mg_boundary_decimal_both_directions():
    assert 2.4 - 1.6 < 0.8                                   # the float trap the issue reproduced
    assert run.ban_mg(1.6, 2.4) and run.ban_mg(2.4, 1.6)
    assert not run.ban_mg(1.7, 2.4) and not run.ban_mg(2.4, 1.7)          # 0.7, same band (MID)
    assert run.ban_mg(1.6, 2.5) and run.ban_mg(2.5, 1.6)                   # 0.9
    assert not run.ban_mg(1.5, 1.7)                                        # DRY→MID, 0.2: neither condition
    assert not run.ban_mg(None, 2.4) and not run.ban_mg(1.6, None)
    assert not run.ban_mg(float('nan'), 2.4) and not run.ban_mg(True, 2.4)


def test_mg_grid_every_exact_point_eight_pair_fires():
    vals = [round(i / 10, 1) for i in range(61)]
    miss = [(a, b) for a in vals for b in vals
            if abs(Decimal(str(b)) - Decimal(str(a))) == Decimal('0.8') and not run.ban_mg(a, b)]
    assert miss == []
    under = [(a, b) for a in vals for b in vals
             if abs(Decimal(str(b)) - Decimal(str(a))) == Decimal('0.7')
             and {run.engine.moisture_band(a), run.engine.moisture_band(b)} != {'DRY', 'WET'} and run.ban_mg(a, b)]
    assert under == []


def _ready(tmp_path, monkeypatch):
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
    orig = rd.card_page
    rd.card_page = lambda rid: orig(rid).replace('<td class="number">3</td>', '<td class="number">取消</td>')
    monkeypatch.setattr(run, 'fetch_odds', lambda *a, **k: None)
    return day, out, rd, post


def test_rev2_post_timeout_is_recorded_and_alerted_at_cutoff(tmp_path, monkeypatch):
    day, out, rd, post = _ready(tmp_path, monkeypatch)
    sent = []

    def fake_post(issue, body):
        sent.append(body['body'][:40])
        if '修正版' in body['body'] and 'ばんえい自動運用の警告' not in body['body']:
            raise TimeoutError('read timed out')
        return {'created_at': 'y', 'html_url': 'u'}
    monkeypatch.setenv('KM_BAN_DELIVERY_ISSUE', '1')
    monkeypatch.setattr(run, 'post_issue_comment', fake_post)
    monkeypatch.setattr(run, 'now_jst', lambda: post - timedelta(minutes=9))
    q = run.tick(day, out, rd, {})
    r = q['races']['01']
    assert r['effective'] == 'rev2' and r['check10']['decision'].startswith('REVISION_2')
    assert r['check10']['rev2_delivery_unconfirmed'].startswith('TimeoutError')
    assert 'REV2_NOT_DELIVERED:01' not in q.get('alerts', {})              # not yet at cutoff
    monkeypatch.setattr(run, 'now_jst', lambda: post - timedelta(minutes=4))
    q = run.tick(day, out, rd, {})
    assert 'REV2_NOT_DELIVERED:01' in q.get('alerts', {})
    # settlement still uses Rev2 and PFS is untouched; the record says the delivery is unconfirmed
    monkeypatch.setattr(run.ST, 'parse_result', lambda html: {'order': [9, 8, 7], 'payouts': {'TRIO': {}}})
    run.settle_race(rd, q, '01', out)
    res = json.loads((out / 'R01.result.json').read_text())
    assert res['effective_revision'] == 2 and res['rev2_delivery'] == 'UNCONFIRMED'


def test_keep_decision_with_effective_rev2_is_flagged(tmp_path, monkeypatch):
    day, out, rd, post = _ready(tmp_path, monkeypatch)
    monkeypatch.setattr(run, 'deliver', lambda *a, **k: (_ for _ in ()).throw(OSError('cannot read body')))
    monkeypatch.setattr(run, 'now_jst', lambda: post - timedelta(minutes=9))
    q = run.tick(day, out, rd, {})
    c = q['races']['01']['check10']
    assert c['decision'].startswith('KEEP_REVISION_1 (CHECK_FAILED:OSError')
    assert q['races']['01']['effective'] == 'rev2'                         # value unchanged (record only)
    assert c['effective_conflict'] == 'REV2_EFFECTIVE_BUT_CHECK_FAILED' and c['rev2_delivery_unconfirmed'] == 'NOT_ATTEMPTED'


def test_send_after_cutoff_is_recorded_not_blocked(tmp_path, monkeypatch):
    day = '2026-11-21'
    out = tmp_path / day
    out.mkdir()
    rd = FakeReader(day)
    q = run.discover(rd, day, out)
    post = datetime.fromisoformat(q['races']['01']['post'])
    monkeypatch.setattr(run, 'now_jst', lambda: post - timedelta(minutes=20))
    q = run.tick(day, out, rd, {})
    monkeypatch.setenv('KM_BAN_DELIVERY_ISSUE', '1')
    monkeypatch.setattr(run, 'post_issue_comment', lambda issue, body: {'created_at': 'z', 'html_url': 'u'})
    monkeypatch.setattr(run, 'now_jst', lambda: post - timedelta(minutes=4, seconds=59))   # compute ran long
    q['races']['01'].pop('delivered', None)
    run.deliver(q, '01', out)
    r = q['races']['01']
    assert r['delivered'] == 'z' and r.get('send_after_cutoff')
