"""Owner 2026-12-07 決定 3・8・9・10（ばんえい）: 中止レースへの送信を止める／昇格条件「2場以上」の読み替え／
FORMAL 表示の区別／役割の組の外の券と未採択の組の理由コード。本番の点数・券面・30点上限は変えない。"""
import hashlib
import json
import os
import sys
from datetime import datetime, timedelta

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import engine  # noqa: E402
import registry  # noqa: E402
import render  # noqa: E402
import review  # noqa: E402
import run  # noqa: E402
import source  # noqa: E402
import tickets  # noqa: E402
from test_banei_v4_autopilot import FakeReader, _card  # noqa: E402
from test_banei_v4_engine import _race  # noqa: E402

DAY = '2026-12-06'
MEET = '2026120603041803'
D = DAY.replace('-', '')

REAL = json.loads('{"2026-11-21/R06":{"ev":{"honmei":4,"asi":100,"aki":60,"s3h":[8,5],"rows":[{"no":1,"win_rank":8,"place_rank":8,"hole_rank":8,"role_w":null,"role_p2":null,"role_p3":null,"phv":false},{"no":2,"win_rank":2,"place_rank":2,"hole_rank":2,"role_w":"STRONG","role_p2":"BUY","role_p3":"BUY","phv":true},{"no":3,"win_rank":7,"place_rank":7,"hole_rank":7,"role_w":null,"role_p2":null,"role_p3":null,"phv":false},{"no":4,"win_rank":1,"place_rank":1,"hole_rank":1,"role_w":"STRONG","role_p2":"BUY","role_p3":"BUY","phv":false},{"no":5,"win_rank":9,"place_rank":9,"hole_rank":9,"role_w":null,"role_p2":null,"role_p3":null,"phv":false},{"no":6,"win_rank":5,"place_rank":4,"hole_rank":4,"role_w":null,"role_p2":"BUY","role_p3":"BUY","phv":false},{"no":7,"win_rank":3,"place_rank":3,"hole_rank":3,"role_w":"CONDITIONAL","role_p2":"BUY","role_p3":"BUY","phv":false},{"no":8,"win_rank":4,"place_rank":5,"hole_rank":5,"role_w":"CONDITIONAL","role_p2":"MONITOR","role_p3":"BUY","phv":false},{"no":9,"win_rank":6,"place_rank":6,"hole_rank":6,"role_w":null,"role_p2":"MONITOR","role_p3":"BUY","phv":false}]},"sha":"0a91b2be9a2336a3fdb98b86304b34935c437d3a4dabf8883d9bd339c3ddb98d"},"2026-11-22/R10":{"ev":{"honmei":7,"asi":100,"aki":56,"s3h":[8,6,3],"rows":[{"no":1,"win_rank":6,"place_rank":4,"hole_rank":5,"role_w":null,"role_p2":"BUY","role_p3":"BUY","phv":false},{"no":2,"win_rank":4,"place_rank":6,"hole_rank":8,"role_w":"CONDITIONAL","role_p2":"MONITOR","role_p3":"BUY","phv":false},{"no":3,"win_rank":9,"place_rank":9,"hole_rank":9,"role_w":null,"role_p2":null,"role_p3":null,"phv":true},{"no":4,"win_rank":2,"place_rank":1,"hole_rank":1,"role_w":"STRONG","role_p2":"BUY","role_p3":"BUY","phv":false},{"no":5,"win_rank":10,"place_rank":10,"hole_rank":10,"role_w":null,"role_p2":null,"role_p3":null,"phv":false},{"no":6,"win_rank":8,"place_rank":8,"hole_rank":7,"role_w":null,"role_p2":null,"role_p3":null,"phv":true},{"no":7,"win_rank":1,"place_rank":2,"hole_rank":2,"role_w":"STRONG","role_p2":"BUY","role_p3":"BUY","phv":false},{"no":8,"win_rank":3,"place_rank":5,"hole_rank":4,"role_w":"CONDITIONAL","role_p2":"MONITOR","role_p3":"BUY","phv":false},{"no":9,"win_rank":5,"place_rank":3,"hole_rank":3,"role_w":"RESIDUAL","role_p2":"BUY","role_p3":"BUY","phv":false},{"no":10,"win_rank":7,"place_rank":7,"hole_rank":6,"role_w":null,"role_p2":null,"role_p3":"MONITOR","phv":false}]},"sha":"802cf9bce0ebc6ed37007137bb0583c558084d18e6f9c91854b510e2ea32fd81"},"2026-12-04/R11":{"ev":{"honmei":2,"asi":1,"aki":50,"s3h":[1,7,5],"rows":[{"no":1,"win_rank":5,"place_rank":4,"hole_rank":2,"role_w":null,"role_p2":"BUY","role_p3":"BUY","phv":false},{"no":2,"win_rank":10,"place_rank":10,"hole_rank":10,"role_w":null,"role_p2":null,"role_p3":null,"phv":false},{"no":3,"win_rank":7,"place_rank":7,"hole_rank":7,"role_w":null,"role_p2":null,"role_p3":null,"phv":false},{"no":4,"win_rank":6,"place_rank":6,"hole_rank":5,"role_w":null,"role_p2":"MONITOR","role_p3":"BUY","phv":false},{"no":5,"win_rank":9,"place_rank":9,"hole_rank":8,"role_w":null,"role_p2":null,"role_p3":null,"phv":false},{"no":6,"win_rank":3,"place_rank":5,"hole_rank":6,"role_w":"CONDITIONAL","role_p2":"MONITOR","role_p3":"BUY","phv":false},{"no":7,"win_rank":4,"place_rank":3,"hole_rank":4,"role_w":"CONDITIONAL","role_p2":"BUY","role_p3":"BUY","phv":false},{"no":8,"win_rank":8,"place_rank":8,"hole_rank":9,"role_w":null,"role_p2":null,"role_p3":null,"phv":false},{"no":9,"win_rank":2,"place_rank":2,"hole_rank":3,"role_w":"STRONG","role_p2":"BUY","role_p3":"BUY","phv":false},{"no":10,"win_rank":1,"place_rank":1,"hole_rank":1,"role_w":"STRONG","role_p2":"BUY","role_p3":"BUY","phv":false}]},"sha":"65f1a18dadb20d73c41b5c35a1d81ec06e582de43ee90afa59119052dc911e66"}}')


# ------------------------------------------------------------------ 3. 中止レースへの送信を止める
def _list(called_from=None, prefix=MEET):
    return '<table>' + ''.join(
        f'<tr><td><a href="/race_card/list/RACEID/{prefix}{n:02d}">{n}R</a></td>'
        f'<td>{"レース中止" if called_from and n >= called_from else "&nbsp;"}</td></tr>' for n in range(1, 13)) + '</table>'


def test_parse_calloff_rows_both_prefixes_and_notices():
    assert sorted(source.parse_calloff_ban(_list(9), DAY, MEET)) == [9, 10, 11, 12]
    canon = f'{D}03030000'
    assert sorted(source.parse_calloff_ban(_list(11, canon), DAY, MEET)) == [11, 12]
    for vn in ('帯広', 'ばんえい'):
        notice = f'<ul class="info"><li>【帯広】12月6日(日)の{vn}競馬　第7競走以降の取り止めについて</li></ul>'
        assert sorted(source.parse_calloff_ban(notice, DAY, MEET)) == list(range(7, 17))
    notice = '<li>12月6日(日)の帯広競馬　第7競走以降の取り止めについて</li>'
    assert source.parse_calloff_ban(notice, '2026-12-07', MEET) == {}            # 別の日の告知は無視
    assert source.parse_calloff_ban('<li>12月6日(日)の高知競馬　第4競走以降の取り止め</li>', DAY, MEET) == {}
    assert source.parse_calloff_ban(_list(), DAY, MEET) == {}
    assert source.calloff_list_rid(DAY, MEET) == MEET + '00'
    assert source.calloff_list_rid(DAY) == f'{D}0303000000'


class ListReader(FakeReader):
    def __init__(self, day, list_html, card_notice=''):
        super().__init__(day)
        self.list_html, self.card_notice, self.calls = list_html, card_notice, []

    def card_page(self, rid):
        self.calls.append(rid)
        if rid.endswith('00'):
            return self.list_html
        return self.card_notice + super().card_page(rid)


def _setup(tmp_path, monkeypatch, list_html, card_notice='', minutes_before=20):
    out = tmp_path / DAY
    out.mkdir()
    rd = ListReader(DAY, list_html, card_notice)
    q = run.discover(rd, DAY, out)
    q['meeting'] = MEET
    run.dump(out / 'queue.json', q)
    rd.calls = []
    post = datetime.fromisoformat(q['races']['01']['post'])
    monkeypatch.setattr(run, 'now_jst', lambda: post - timedelta(minutes=minutes_before))
    sent = []
    monkeypatch.setattr(run, '_gh', lambda m, p, b=None: sent.append(b) or {'created_at': 'x', 'html_url': 'u'})
    monkeypatch.setenv('KM_BAN_DELIVERY_ISSUE', '1')
    return out, rd, sent


def test_probe_marks_called_off_and_nothing_is_sent(tmp_path, monkeypatch):
    out, rd, sent = _setup(tmp_path, monkeypatch, _list(1))
    q = run.tick(DAY, out, rd, {})
    for k in ('01', '02'):
        r = q['races'][k]
        assert r['state'] == 'ABANDONED' and r['abandoned']['source'] == 'RAKUTEN_RACE_LIST_PRESTART'
        assert r['abandoned']['refund'] == 'ALL' and r['abandoned']['evidence'].startswith('RACE_LIST_ROW')
    assert not (out / 'R01.json').exists() and not sent                          # 予想・配信なし
    assert rd.calls == [MEET + '00']                                            # 1 tick に一覧1ページ
    assert run.done(q)
    n = len(rd.calls)
    run.tick(DAY, out, rd, {})                                                  # 中止のレースは再計算・再試行しない
    assert len(rd.calls) == n


def test_probe_rate_limit_and_failure_never_blocks(tmp_path, monkeypatch):
    out, rd, sent = _setup(tmp_path, monkeypatch, _list())
    q = run.tick(DAY, out, rd, {})
    assert q['races']['01']['state'] == 'PREDICTION_COMPLETE' and q['races']['01'].get('delivered')
    assert rd.calls.count(MEET + '00') == 1
    run.tick(DAY, out, rd, {})                                                  # 15分以内は一覧を読み直さない
    assert rd.calls.count(MEET + '00') == 1

    class Boom(ListReader):
        def card_page(self, rid):
            if rid.endswith('00'):
                raise OSError('down')
            return super().card_page(rid)
    out2 = tmp_path / 'b'
    out2.mkdir()
    rd2 = Boom(DAY, '')
    q2 = run.discover(rd2, DAY, out2)
    q2 = run.tick(DAY, out2, rd2, {})
    assert q2['races']['01']['state'] == 'PREDICTION_COMPLETE'                  # 告知が読めなくても止めない
    assert q2['calloff_probe']['last_error'].startswith('OSError')


def test_card_notice_during_prediction_stops_send(tmp_path, monkeypatch):
    notice = '<li>12月6日(日)の帯広競馬　第1競走以降の取り止めについて</li>'
    out, rd, sent = _setup(tmp_path, monkeypatch, _list(), card_notice=notice)
    q = run.tick(DAY, out, rd, {})
    r = q['races']['01']
    assert r['state'] == 'ABANDONED' and r['abandoned']['source'] == 'RAKUTEN_PAGE_NOTICE'
    assert not (out / 'R01.json').exists() and not sent


def test_called_off_after_delivery_stops_check10_and_deliver(tmp_path, monkeypatch):
    out, rd, sent = _setup(tmp_path, monkeypatch, _list())
    q = run.tick(DAY, out, rd, {})
    assert q['races']['01'].get('delivered') and len(sent) == 1
    q['races']['01']['state'] = 'ABANDONED'
    run.deliver(q, '01', out, rev=2, reasons=['x'])
    run.fetch_odds(rd, q, '01', out)
    assert len(sent) == 1 and not q['races']['01'].get('odds_at')
    # 直前見直しの中で中止を知った: Rev2 を作らず送らない
    q['races']['01']['state'] = 'PREDICTION_COMPLETE'
    rd.card_notice = '<li>12月6日(日)の帯広競馬　第1競走以降の取り止めについて</li>'
    run.check10(run.CalloffReader(rd, q, out), q, '01', out, {})
    assert q['races']['01']['state'] == 'ABANDONED'
    assert q['races']['01']['check10']['decision'].startswith('CALLED_OFF')
    assert not (out / 'R01.rev2.json').exists() and len(sent) == 1


def test_review_does_not_wait_for_called_off(tmp_path):
    q = {'day': DAY, 'races': {'01': {'state': 'ABANDONED', 'no': 1}}}
    assert review.daily(tmp_path, q) is False                                  # 精算済みが無いので False（待ちではない）
    src = open(review.__file__).read()
    assert "'NO_PREDICTION', 'ABANDONED')" in src


# ------------------------------------------------------------------ 8. 昇格条件「2場以上」の読み替え
def _revs(days):
    out = []
    for day, meet, band, n in days:
        for i in range(n):
            out.append({'day': day, 'meeting': meet, 'moisture_band': band,
                        'shadow': {'BASE': {'winner_win_rank': 3, 'top3_in_place5': 2, 'stake': 2800, 'return': 1000 if i % 3 == 0 else 0},
                                   'X': {'winner_win_rank': 1, 'top3_in_place5': 2, 'stake': 2800, 'return': 1000 if i % 3 == 0 else 0}}})
    return out


def test_promote_needs_two_meetings_and_two_moisture_bands():
    one = registry.compare(_revs([('2026-11-22', '0417', 'WET', 120)]), 'X', None, 1)
    assert one['promote_without_spread'] and not one['promote']               # 100R だけでは昇格しない
    two_m = registry.compare(_revs([('2026-11-22', '0417', 'WET', 60), ('2026-12-05', '0418', 'WET', 60)]), 'X', None, 1)
    assert two_m['meetings'] == ['0417', '0418'] and two_m['moisture_bands'] == ['WET'] and not two_m['promote']
    two_b = registry.compare(_revs([('2026-11-22', '0417', 'MID', 60), ('2026-11-23', '0417', 'WET', 60)]), 'X', None, 1)
    assert not two_b['promote']
    unk = registry.compare(_revs([('2026-11-22', '0417', 'WET', 60), ('2026-12-05', '0418', 'UNKNOWN', 60)]), 'X', None, 1)
    assert unk['moisture_bands'] == ['WET'] and not unk['promote']             # 水分なしは帯に数えない
    ok = registry.compare(_revs([('2026-11-22', '0417', 'MID', 60), ('2026-12-05', '0418', 'WET', 60)]), 'X', None, 1)
    assert ok['promote'] and ok['spread_ok']
    few = registry.compare(_revs([('2026-11-22', '0417', 'MID', 40), ('2026-12-05', '0418', 'WET', 40)]), 'X', None, 1)
    assert few['spread_ok'] and not few['promote']                             # 100R の条件は従来どおり


def test_prereg_numbers_unchanged_and_meeting_id():
    assert registry.PROMOTE['min_races'] == 100 and registry.PROMOTE['alpha'] == 0.05
    assert registry.PROMOTE['registered_at'] == '2026-11-21T22:50+09:00' and registry.RETIRE_AT == 300
    assert 'min_meetings' not in registry.PROMOTE                               # 事前登録の PROMOTE は書き換えない
    assert registry.PROMOTE_SPREAD['min_meetings'] == 2 and registry.PROMOTE_SPREAD['min_moisture_bands'] == 2
    assert registry.meeting_id('2026112103041701') == '0417' and registry.meeting_id('2026120603041803') == '0418'
    assert registry.meeting_id(None) is None and registry.meeting_id('2026120631291104') is None   # 帯広（03）以外は数えない


def test_all_reviews_reads_meeting_from_queue(tmp_path):
    for day, meet in (('2026-11-28', '2026112803041704'), ('2026-12-04', '2026120403041801')):
        (tmp_path / day / 'review').mkdir(parents=True)
        (tmp_path / day / 'queue.json').write_text(json.dumps({'meeting': meet, 'races': {'01': {'post': f'{day}T14:00:00+09:00'}}}))
        (tmp_path / day / 'review' / 'R01.review.json').write_text(json.dumps({'key': '01', 'moisture_band': 'WET'}))
    revs = registry._all_reviews(tmp_path)
    assert [x['meeting'] for x in revs] == ['0417', '0418']


def _proof(day, cfg):
    """発走前の証跡（STRICT、Owner 2026-12-18）：凍結時刻と設定の指紋。"""
    import challengers
    return {'frozen_at': f'{day}T13:50:00+09:00', 'config_sha': challengers.config_sha(cfg)}


def test_step_one_meeting_one_band_does_not_promote(tmp_path):
    d = tmp_path / '2026-11-22'
    (d / 'review').mkdir(parents=True)
    (d / 'queue.json').write_text(json.dumps({'meeting': '2026112203041702', 'races': {}}))
    for i in range(120):
        base = {'winner_win_rank': 3, 'top3_in_place5': 2, 'stake': 2800, 'return': 1000 if i % 3 == 0 else 0,
                **_proof('2026-11-22', {})}
        (d / 'review' / f'R{i:03d}.review.json').write_text(json.dumps(
            {'post': '2026-11-22T14:00:00+09:00', 'moisture_band': 'WET', 'shadow': {'BASE': base, 'MKT30': dict(
                base, winner_win_rank=1, **_proof('2026-11-22', {'patch': {'MARKET_W': 0.3}}))}}))
    ev = registry.step(tmp_path)
    reg = registry.load(tmp_path)
    assert reg['production']['id'] == 'BASE' and 'PROMOTED' not in [e[0] for e in ev]
    t = reg['last_step']['table']['MKT30']
    assert t['promote_without_spread'] and not t['promote'] and t['meetings'] == ['0417']
    assert '広がり不足' in (tmp_path / 'improvement_status.md').read_text()


# ------------------------------------------------------------------ 9. FORMAL 表示の区別
def test_formal_label_is_issue_declared_not_84_gate():
    ev = engine.evaluate(_race())
    tk = tickets.compile_race(ev)
    assert tk['formality'] == 'FORMAL'                                          # 内部の判定値は不変
    text, _ = render.render('帯広1R', ev, tk)
    assert '区分　ISSUE-DECLARED-FORMAL' in text and '84 Gate の実行認証ではありません' in text
    assert '区分　FORMAL' not in text and 'Signed' not in text
    assert render.formality_label('REFERENCE-RENDERED') == 'REFERENCE-RENDERED'
    assert render.formality_label(None) == 'REFERENCE-RENDERED'


def test_issue_heading_and_report_use_label(tmp_path, monkeypatch):
    out = tmp_path / DAY
    out.mkdir()
    (out / 'R01.md').write_text('本文\n')
    (out / 'R01.json').write_text(json.dumps({'tickets': {'trio': [], 'exact': []}}))
    q = {'day': DAY, 'races': {'01': {'no': 1, 'post': f'{DAY}T14:00:00+09:00', 'state': 'PREDICTION_COMPLETE',
                                      'formality': 'FORMAL', 'frozen_at': f'{DAY}T13:30:00+09:00', 'ticket_sha256': 'a' * 64}}}
    sent = []
    monkeypatch.setattr(run, '_gh', lambda m, p, b=None: sent.append(b['body']) or {'created_at': 'x', 'html_url': 'u'})
    monkeypatch.setenv('KM_BAN_DELIVERY_ISSUE', '1')
    monkeypatch.setenv('KM_LOCAL_MAIL_CARD', '0')
    from runtime.local_autopilot import mail_card
    before = dict(mail_card.LABEL)
    run.deliver(q, '01', out)
    assert '発走｜ISSUE-DECLARED-FORMAL' in sent[0] and '｜FORMAL' not in sent[0]
    assert mail_card.LABEL == before                                            # 地方版の札は元に戻す
    run.report(q, out)
    assert '| ISSUE-DECLARED-FORMAL |' in (out / 'README.md').read_text()


def test_card_label_swap_is_scoped(monkeypatch):
    from runtime.local_autopilot import mail_card
    seen = {}
    monkeypatch.setattr(mail_card, 'card_line', lambda card, path, repo: seen.setdefault('label', mail_card._theme(card)['label']) and '')
    rec = {'tickets': {'formality': 'FORMAL', 'trio': [], 'exact': []}, 'evaluation': {}, 'race': {'no': 1}}
    import tempfile
    from pathlib import Path
    out = Path(tempfile.mkdtemp()) / DAY
    out.mkdir()
    (out / 'R01.md').write_text('x\n')
    (out / 'R01.json').write_text(json.dumps(rec))
    q = {'day': DAY, 'races': {'01': {'no': 1, 'post': f'{DAY}T14:00:00+09:00', 'state': 'PREDICTION_COMPLETE',
                                      'formality': 'FORMAL', 'frozen_at': f'{DAY}T13:30:00+09:00', 'ticket_sha256': 'a' * 64}}}
    monkeypatch.setattr(run, '_gh', lambda m, p, b=None: {'created_at': 'x', 'html_url': 'u'})
    monkeypatch.setenv('KM_BAN_DELIVERY_ISSUE', '1')
    run.deliver(q, '01', out)
    assert seen['label'] == 'ISSUE-DECLARED-FORMAL' and mail_card.LABEL['FORMAL'] == '正式 Signed FINAL'


# ------------------------------------------------------------------ 10. 役割の組の外の券・未採択の組の理由
def _sha(tk):
    return hashlib.sha256(json.dumps([[list(x) for x in tk['trio']], [list(x) for x in tk['exact']]]).encode()).hexdigest()


def test_ticket_sha_unchanged_on_real_races():
    """同じ入力で券面の SHA が変わらない（記録のみ）。11/21 R06・11/22 R10・12/04 R11 の凍結済みの評価から作り直し、
    当日の ticket_sha256 と一致することを確かめる。"""
    for key, d in REAL.items():
        tk = tickets.compile_race(d['ev'])
        assert _sha(tk) == d['sha'], key
        assert run.ticket_sha(json.loads(json.dumps(tk))) == d['sha'], key


def test_ticket_sha_unchanged_synthetic():
    tk = tickets.compile_race(engine.evaluate(_race()))
    assert _sha(tk).startswith('b49b4244c75f68d0')                               # origin/main の tickets.py と同じ値


def test_every_outside_ticket_and_unselected_cell_has_reason():
    seen = set()
    for key, d in REAL.items():
        ev = d['ev']
        tk = json.loads(json.dumps(tickets.compile_race(ev)))
        ext = tk['removed_ext']
        assert ext['record_only'] and all(len(r) == 3 for r in ext['outside'] + ext['not_selected'])
        codes = {r[2] for r in ext['outside']} | {r[2] for r in ext['not_selected']}
        assert codes <= set(tickets.OUTSIDE_REASONS) | set(tickets.NOT_SELECTED_REASONS)
        seen |= codes
        a = review.role_receipt_audit(ev['rows'], tk)
        assert a['reason_ledger'] and a['unlogged'] == 0 and a['outside_unreasoned'] == 0
        assert sum(a['outside_reasons'].values()) == len(a['outside_exact']) + len(a['outside_trio'])
        bought_u = {tuple(x) for x in tk['exact']} & {tuple(x) for x in (r[1] for r in ext['not_selected'])}
        assert not bought_u                                                     # 買った組を未採択に数えない
    assert {'OUTSIDE_ROLE_ANA_MARK', 'NOT_SELECTED_COMPRESSION', 'NOT_SELECTED_NO_EXACT_SHAPE'} <= seen


def test_old_records_without_ledger_read_as_before():
    ev = REAL['2026-11-21/R06']['ev']
    tk = json.loads(json.dumps(tickets.compile_race(ev)))
    old = {k: v for k, v in tk.items() if k != 'removed_ext'}
    a = review.role_receipt_audit(ev['rows'], old)
    assert not a['reason_ledger'] and a['unlogged'] > 0 and a['outside_unreasoned'] == len(a['outside_exact']) + len(a['outside_trio'])
    s = review.role_reason_summary([{'role_receipt': a}, {'role_receipt': review.role_receipt_audit(ev['rows'], tk)}])
    assert s['races'] == 1 and s['outside_unreasoned'] == 0


def test_trio_fill_shadow_codes():
    ev = engine.evaluate(_race())
    old = (tickets.EXACT_RULE, tickets.TRIO_FILL)
    try:
        tickets.EXACT_RULE, tickets.TRIO_FILL = 'BY_W', True
        tk = tickets.compile_race(ev)
    finally:
        tickets.EXACT_RULE, tickets.TRIO_FILL = old
    assert tk['points'] <= tickets.CAP_TOTAL
    codes = {r[2] for r in tk['removed_ext']['outside']} | {r[2] for r in tk['removed_ext']['not_selected']}
    assert codes <= set(tickets.OUTSIDE_REASONS) | set(tickets.NOT_SELECTED_REASONS)
