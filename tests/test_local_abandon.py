from runtime.local_autopilot import settle


def test_abandoned_notice_without_order():
    html = '<html><body><div class="notice">本日の佐賀競馬は天候不良のため、第4レース以降を取りやめといたしました。</div></body></html>'
    assert settle.abandoned(html)


def test_normal_result_with_horse_level_stop_is_not_abandoned():
    html = ('<p>開催中止のお知らせはありません</p><tbody class="record"><tr class="box1"><td class="order">1</td>'
            '<td class="number">3</td></tr><tr class="box2"><td class="order">中止</td><td class="number">5</td></tr></tbody>')
    assert settle.abandoned(html) is None


def test_plain_page_not_abandoned():
    assert settle.abandoned('<html><body>レース結果は確定前です</body></html>') is None
    assert settle.abandoned('<td>競走中止</td>') is None


def test_abandoned_race_is_never_delivered(monkeypatch, tmp_path):
    from datetime import datetime, timedelta, timezone
    from runtime.local_autopilot import run
    monkeypatch.setenv('KM_LOCAL_DELIVERY_ISSUE', '1')
    monkeypatch.setenv('GH_TOKEN', 'x')
    calls = []
    monkeypatch.setattr(run, '_gh', lambda *a, **k: calls.append(a) or {})
    now = datetime(2026, 12, 6, 18, 27, tzinfo=timezone(timedelta(hours=9)))
    r = {'status': 'ABANDONED', 'post_current': (now + timedelta(minutes=40)).isoformat(),
         'post_initial': (now + timedelta(minutes=40)).isoformat(), 'race_no': 8, 'venue_id': 'SAG',
         'editions': [{'edition': '直前版', 'rev': 'SAG_08.r2', 'delivery': {'PUSH_VERIFIED': True}}]}
    q = {'races': {'SAG_08': r}}
    assert run.deliver(q, tmp_path, now) is False
    assert calls == [] and not r.get('delivered_rev')


def test_delivery_ledger_excludes_called_off(tmp_path):
    from runtime.local_autopilot import delivery_ledger as dl
    q = {'race_date': '2026-12-06', 'races': {
        'KOC_09': {'venue_name': '高知', 'race_no': 9, 'status': 'ABANDONED', 'post_current': '2026-12-06T18:30:00+09:00',
                   'editions': [], 'abandoned': {'evidence': '以降中止'}}}}
    b = dl.build(q, tmp_path)
    assert b['summary']['called_off'] == ['KOC_09']
    assert b['summary']['posted_without_prestart_formal'] == []
    assert '取り止め' in dl.md(b)


def test_daily_step_not_blocked_by_called_off_races(tmp_path, monkeypatch):
    from runtime.local_autopilot import run
    q = {'races': {'KOC_01': {'status': 'POSTRESULT_DIAGNOSTIC', 'settlement': {}, 'review': {'sha256': 'x'}},
                   'KOC_04': {'status': 'ABANDONED'}}}
    q2 = {'races': {'KOC_04': {'status': 'ABANDONED'}}}
    called = []
    monkeypatch.setattr(run.auto_promote if hasattr(run, 'auto_promote') else __import__('runtime.local_autopilot.auto_promote', fromlist=['x']),
                        'load_state', lambda root: called.append(1) or {'last_decision': {'day': tmp_path.name}})
    assert run.auto_promotion_daily(q, tmp_path) is None and called      # got past the all-settled gate
    called.clear()
    assert run.auto_promotion_daily(q2, tmp_path) is None and not called  # a fully called-off day does nothing


def test_delivery_ledger_lists_formal_sends_to_called_off_races(tmp_path):
    """ChatGPT 12/06 P0（監査のみ）：取り止めになったレースへの正式送信を、送信時刻と取り止めの検知時刻で並べる。失敗には数えない。"""
    from runtime.local_autopilot import delivery_ledger as dl
    ab = {'detected_at': '2026-12-06T19:10:00+09:00', 'evidence': '以降中止', 'refund': 'ALL'}
    q = {'race_date': '2026-12-06', 'races': {
        'KOC_04': {'venue_name': '高知', 'race_no': 4, 'status': 'ABANDONED', 'post_current': '2026-12-06T16:35:00+09:00',
                   'editions': [], 'abandoned': ab,
                   'formal': {'status': 'SIGNED_FINAL', 'delivery': {'USER_DELIVERY_SENT': '2026-12-06T15:53:09+09:00'}}},
        'KOC_09': {'venue_name': '高知', 'race_no': 9, 'status': 'ABANDONED', 'post_current': '2026-12-06T19:20:00+09:00',
                   'editions': [], 'abandoned': dict(ab, inferred_from='KOC_04')}}}
    b = dl.build(q, tmp_path)
    got = b['summary']['formal_sent_to_called_off']
    assert [x['race'] for x in got] == ['KOC_04']                       # 正式送信の無い 9R は載らない
    assert got[0]['sent_at'] == '2026-12-06T15:53:09+09:00' and got[0]['abandon_detected_at'] == ab['detected_at']
    assert b['summary']['posted_without_prestart_formal'] == []        # 失敗の一覧には入らない
    assert 'KOC_04 送信 15:53:09／検知 19:10:00' in dl.md(b)
