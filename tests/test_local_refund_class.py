"""ChatGPT 12/07 P0-01/02/05: non-starters reach the review; full refund is not NO_TICKETS; stat-model exclusions listed."""
import json

from runtime.local_autopilot import review


def test_outcome_class_four_cases():
    assert review.outcome_class({'abandoned': True, 'invest': 600}) == 'CALLED_OFF'
    assert review.outcome_class({'invest': 0, 'refund': 0, 'effective_invest': 0}) == 'NO_BET_PRESTART'
    assert review.outcome_class({'invest': 700, 'refund': 700, 'effective_invest': 0, 'payout': 0}) == 'FULL_REFUND'
    assert review.outcome_class({'invest': 6000, 'refund': 3900, 'effective_invest': 2100, 'payout': 1110}) \
        == 'PARTIAL_REFUND_HIT'
    assert review.outcome_class({'invest': 6000, 'refund': 0, 'effective_invest': 6000, 'payout': 0}) == 'MISS'


def test_zero_reason():
    assert review._zero_reason({'invest': 700, 'refund': 700}, 0) == 'FULL_REFUND_NON_STARTER'
    assert review._zero_reason({'invest': 0}, 0) == 'NO_TICKETS'
    assert review._zero_reason({'invest': 600}, 600) is None


def test_non_starters_from_result_files(tmp_path):
    (tmp_path / 'formal').mkdir()
    (tmp_path / 'formal' / 'NGY_07.result.json').write_text(json.dumps({'non_starters': [2, 5]}))
    st = review._with_non_starters(tmp_path, 'NGY_07', {'order': [7, 9, 4]})
    assert st['non_starters'] == [2, 5] and st['order'] == [7, 9, 4]
    assert review._with_non_starters(tmp_path, 'X_01', {'order': [1]}) == {'order': [1]}


def test_stat_model_lists_excluded(monkeypatch, tmp_path):
    from runtime.local_autopilot import stat_model as m
    r = m.Race()
    r.day, r.key, r.lp, r.static, r.paper, r.delivered = '2026-12-07', 'MIZ_01', None, [1], [1], [('三連複', [1, 2, 3])]
    monkeypatch.setattr(m, '_load', lambda p: {'status': 'OK'})
    ev = m.evaluate(tmp_path, races=[r], models={m.monday(r.day): {'status': 'OK'}})
    assert ev['races'] == 0
    assert ev['excluded'] == [{'day': '2026-12-07', 'key': 'MIZ_01', 'reasons': ['NO_FROZEN_MARKET_ODDS']}]


def test_excl_family_drops_bottom_horses_and_refills():
    from runtime.local_autopilot import formal_mix as fm
    summ = {'ranking': [str(i) for i in range(1, 11)], 'roles': {str(i): ['W', 'P2'] if i <= 2 else ['P3'] for i in range(1, 11)},
            '_stat': {'both': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]}, '_market_order': [10, 1, 2, 3],
            'signed_final_tickets': [{'bet_type': 'TRIO', 'selection': [1, 2, c]} for c in range(3, 11)]}
    base = [('TRIO', [1, 2, 9]), ('TRIO', [1, 2, 3])]
    out = fm.gen_variant(summ, 'GEN:EXCL:k=3', base)
    flat = {h for _, s in out for h in s}
    assert 9 not in flat and 8 not in flat and 7 not in flat   # bottom 3 excluding the market head 10
    assert out == [('TRIO', [1, 2, 3]), ('TRIO', [1, 2, 4])]   # 60-point base, 1-2-9 replaced from the signed MEC


def test_due_check10_window():
    from datetime import datetime, timedelta, timezone
    from runtime.local_autopilot import run
    now = datetime(2026, 12, 9, 15, 12, tzinfo=timezone(timedelta(hours=9)))
    base = {'rid': 'x', 'formal': {'status': 'SIGNED_FINAL'}, 'check10': None, 'status': 'FORMAL'}
    q = {'races': {'NGY_03': {**base, 'post_current': '2026-12-09T15:20:00+09:00'},      # T-8: due
                   'A_01': {**base, 'post_current': '2026-12-09T15:40:00+09:00'},        # T-28: not yet
                   'A_02': {**base, 'post_current': '2026-12-09T15:15:00+09:00'},        # T-3: too late
                   'A_03': {**base, 'post_current': '2026-12-09T15:19:00+09:00', 'check10': {'decision': 'X'}}}}
    assert run.due_check10(q, now) == ['NGY_03']


def test_budget_cut30_keeps_live_order():
    from runtime.local_autopilot import formal_mix as fm
    summ = {'ranking': [str(i) for i in range(1, 13)],
            'signed_final_tickets': [{'bet_type': 'TRIFECTA', 'selection': [a, b, c], 'mec_tier': 'TAIL' if c > 6 else 'CORE'}
                                     for a in range(1, 4) for b in range(1, 6) for c in range(1, 12) if len({a, b, c}) == 3]}
    t = [(x['bet_type'], x['selection']) for x in summ['signed_final_tickets']][:60]
    cut = fm.budget_cut30(summ, t)
    assert len(cut) == 30 and all(c <= 6 for _, (_, _, c) in cut[:20])   # CORE tier first


def test_check10_wait_before_banei_pass():
    from datetime import datetime, timedelta, timezone
    from runtime.local_autopilot import run
    now = datetime(2026, 12, 12, 19, 59, 3, tzinfo=timezone(timedelta(hours=9)))
    base = {'rid': 'x', 'formal': {'status': 'SIGNED_FINAL'}, 'check10': None, 'status': 'FORMAL'}
    q = {'races': {'SAG_11': {**base, 'post_current': '2026-12-12T20:10:00+09:00'}}}
    assert run.check10_wait(q, now, 10) == 62            # window opens 20:00:00 -> wait 57 s + 5
    q['races']['SAG_11']['post_current'] = '2026-12-12T20:30:00+09:00'
    assert run.check10_wait(q, now, 10) is None          # opens in 21 min: no wait
    q['races']['SAG_11']['post_current'] = '2026-12-12T20:07:00+09:00'
    assert run.check10_wait(q, now, 10) == 0             # open now


def test_promotion_requires_delivered_budget_win():
    from runtime.local_autopilot import auto_promote as ap
    rows = []
    for i in range(120):   # candidate wins at 60 points, loses at the delivered 30-point cut
        rows.append({'key': f"{['OHI', 'FNB', 'KAW'][i % 3]}_{i:02d}", 'day': '2026-12-10',
                     'C': (6000, 7000 + (i % 7) * 100, True, 60), 'H': (6000, 6000, True, 60),
                     'B6xC': (3000, 2000, True, 30), 'B6xH': (3000, 3300, True, 30)})
    assert ap.compare(rows, 'C', 'H')['passes'] is True
    r = ap.compare(rows, 'C', 'H', budget='B6_ALL30')
    assert r['passes'] is False and r['checks']['delivered_budget_pfs'] is False


def test_probation_demotes_on_delivered_budget(tmp_path, monkeypatch):
    import json
    from runtime.local_autopilot import auto_promote as ap
    (tmp_path / 'auto_promotion.json').write_text(json.dumps({'active': {'candidate': 'C29-KRS-CAP-60', 'variant': 'V',
                                                                          'effective_from': '2026-12-01'}}))
    monkeypatch.setattr(ap, 'budget_series_on', lambda root, day: 'B6_ALL30')
    monkeypatch.setattr(ap, 'candidates', lambda root: {})
    rows = [{'key': f"{['OHI', 'FNB', 'KAW'][i % 3]}_{i:02d}", 'day': '2026-12-05',
             'V': (6000, 7000 + (i % 5) * 10, True, 60), ap.CHAMPION: (6000, 6000, True, 60),
             'B6xV': (3000, 2000 + (i % 5) * 10, True, 30), 'B6x' + ap.CHAMPION: (3000, 3300, True, 30)} for i in range(110)]
    rec = ap.decide(tmp_path, '2026-12-13', rows_fn=lambda root, since: rows)
    assert rec['action'] == 'DEMOTE' and rec.get('probation_delivered_budget_worse')


def test_formal_delivery_retried_until_cutoff(tmp_path, monkeypatch):
    import json
    from datetime import datetime, timedelta, timezone
    from runtime.local_autopilot import run
    (tmp_path / 'formal').mkdir()
    (tmp_path / 'formal' / 'KAW_12.summary.json').write_text(json.dumps({'status': 'SIGNED_FINAL'}))
    sent = []
    monkeypatch.setattr(run, 'deliver_formal', lambda r, key, sm, now, revision_diff=None: sent.append(key))
    now = datetime(2026, 12, 14, 20, 30, tzinfo=timezone(timedelta(hours=9)))
    q = {'races': {'KAW_12': {'formal': {'status': 'SIGNED_FINAL'}, 'post_current': '2026-12-14T20:50:00+09:00',
                              'race_date': '2026-12-14'},
                   'KAW_11': {'formal': {'status': 'SIGNED_FINAL', 'delivery': {'url': 'u'}},
                              'post_current': '2026-12-14T20:50:00+09:00', 'race_date': '2026-12-14'}}}
    assert run.retry_formal_deliveries(q, tmp_path, now) and sent == ['KAW_12']
    q['races']['KAW_12']['formal_delivery_retries'] = run.FORMAL_DELIVERY_RETRIES
    sent.clear(); run.retry_formal_deliveries(q, tmp_path, now); assert sent == []


def test_proactive_rollover_before_cap(monkeypatch):
    from runtime.local_autopilot import run
    run._DELIVERY_ISSUE_NEXT.clear(); run._DELIVERY_ISSUE_CHECKED.clear()
    calls = []

    def gh(method, path, body=None):
        calls.append((method, path))
        if method == 'GET' and path.endswith('/issues/424'):
            return {'comments': 2460, 'state': 'open'}
        return {'id': 1}
    monkeypatch.setattr(run, '_gh', gh)
    monkeypatch.setattr(run, '_continuation_issue', lambda base: '720')
    run._post_comment('424', {'body': 'x'})
    assert ('POST', f'/repos/{run.DELIVERY_REPO}/issues/720/comments') in calls
    run._DELIVERY_ISSUE_NEXT.clear(); run._DELIVERY_ISSUE_CHECKED.clear()


def test_banei_settle_defers_to_local_window(monkeypatch):
    import runpy
    import sys
    import time
    sys.path.insert(0, 'runtime/banei_autopilot')
    g = runpy.run_path('runtime/banei_autopilot/run.py', run_name='ban_run_test')
    monkeypatch.setenv('KM_LOCAL_URGENT_AT', str(int(time.time()) + 30))
    assert g['_local_urgent']() is True
    monkeypatch.setenv('KM_LOCAL_URGENT_AT', str(int(time.time()) + 600))
    assert g['_local_urgent']() is False
    monkeypatch.delenv('KM_LOCAL_URGENT_AT')
    assert g['_local_urgent']() is False


def test_formal_delivery_readback_failure_not_reposted(tmp_path, monkeypatch):
    from datetime import datetime, timedelta, timezone
    from runtime.local_autopilot import run
    monkeypatch.setenv('KM_LOCAL_DELIVERY_ISSUE', '424')
    monkeypatch.setattr(run, '_mail_card', lambda *a, **k: '')
    monkeypatch.setattr(run, 'now_jst', lambda: datetime(2026, 12, 14, 20, 30, tzinfo=timezone(timedelta(hours=9))))
    posts = []
    monkeypatch.setattr(run, '_post_comment', lambda issue, body: posts.append(1) or
                        {'id': 9, 'created_at': 't', 'html_url': 'https://x/9'})

    def gh(method, path, body=None):
        raise OSError('readback down')
    monkeypatch.setattr(run, '_gh', gh)
    r = {'venue_name': '川崎', 'race_no': 12, 'post_current': '2026-12-14T20:50:00+09:00', 'race_date': '2026-12-14',
         'formal': {'status': 'SIGNED_FINAL'}}
    sm = {'marks': {}, 'ranking': [], 'roles': {}, 'tickets': [], 'ticket_count': 0, 'krs_actual_run_count': 0,
          'final_receipt_sha256': 'a' * 64, 'final_verified_local': True, 'final_verified_remote': True}
    run.deliver_formal(r, 'KAW_12', sm, run.now_jst())
    d = r['formal']['delivery']
    assert d['url'] == 'https://x/9' and d['READBACK_VERIFIED'] is False and posts == [1]
    q = {'races': {'KAW_12': r}}
    (tmp_path / 'formal').mkdir()
    run.retry_formal_deliveries(q, tmp_path, run.now_jst())   # posted: verified by GET later, never re-posted
    assert posts == [1] and r['formal']['delivery']['readback_retries'] == 1


def test_formal_delivery_rechecks_cutoff_before_post(monkeypatch):
    from datetime import datetime, timedelta, timezone
    from runtime.local_autopilot import run
    monkeypatch.setenv('KM_LOCAL_DELIVERY_ISSUE', '424')
    monkeypatch.setattr(run, '_mail_card', lambda *a, **k: '')
    monkeypatch.setattr(run, 'now_jst', lambda: datetime(2026, 12, 14, 20, 49, tzinfo=timezone(timedelta(hours=9))))
    posts = []
    monkeypatch.setattr(run, '_post_comment', lambda issue, body: posts.append(1))
    r = {'venue_name': '川崎', 'race_no': 12, 'post_current': '2026-12-14T20:50:00+09:00', 'race_date': '2026-12-14',
         'formal': {'status': 'SIGNED_FINAL'}}
    sm = {'marks': {}, 'ranking': [], 'roles': {}, 'tickets': [], 'ticket_count': 0, 'krs_actual_run_count': 0,
          'final_receipt_sha256': 'a' * 64, 'final_verified_local': True, 'final_verified_remote': True}
    early = datetime(2026, 12, 14, 20, 30, tzinfo=timezone(timedelta(hours=9)))   # passed in as the start time
    run.deliver_formal(r, 'KAW_12', sm, early)
    assert posts == [] and 'delivery' not in r['formal']


def test_unverified_readback_reverified_by_get_not_repost(monkeypatch):
    import hashlib
    from runtime.local_autopilot import run
    body = 'formal body'
    r = {'post_current': '2026-12-14T20:50:00+09:00', 'race_date': '2026-12-14',
         'formal': {'status': 'SIGNED_FINAL', 'delivery': {'url': 'u', 'comment_id': 9, 'READBACK_VERIFIED': False,
                                                            'USER_DELIVERY_SENT': '2026-12-14T11:30:00Z',
                                                            'delivery_body_sha256': hashlib.sha256(body.encode()).hexdigest()}}}
    monkeypatch.setattr(run, '_gh', lambda m, p, b=None: {'body': body, 'created_at': '2026-12-14T11:30:00Z'})
    assert run.reverify_formal_readbacks({'races': {'KAW_12': r}})
    assert r['formal']['delivery']['READBACK_VERIFIED'] is True
    r['formal']['delivery'].update(READBACK_VERIFIED=False)
    monkeypatch.setattr(run, '_gh', lambda m, p, b=None: {'body': 'other', 'created_at': '2026-12-14T11:30:00Z'})
    run.reverify_formal_readbacks({'races': {'KAW_12': r}})
    assert r['formal']['delivery']['READBACK_VERIFIED'] is False and r['formal']['delivery']['readback_mismatch']


def test_continuation_issue_assigned_to_owner(monkeypatch):
    from runtime.local_autopilot import run
    calls = []

    def gh(method, path, body=None):
        calls.append((method, path, body))
        if path.endswith('/issues/424'):
            return {'title': 'LOCAL 本人配信', 'user': {'login': 'owner', 'type': 'User'}, 'assignees': []}
        if '/issues?state=all' in path:
            return [{'number': 720, 'title': 'LOCAL 本人配信（続き1）', 'state': 'open', 'comments': 5, 'assignees': []}]
        return {'number': 720}
    monkeypatch.setattr(run, '_gh', gh)
    assert run._continuation_issue('424') == '720'
    assert ('POST', f'/repos/{run.DELIVERY_REPO}/issues/720/assignees', {'assignees': ['owner']}) in calls


def test_handoff_waits_for_due_race_work():
    # 金沢11R 12/14: a worker gap (cancel + 10-min checkout) swallowed its T-10 window; the automatic handoff
    # must wait while race work is due and be forced only near the job limit
    wf = open('.github/workflows/km-local-race-day-autopilot.yml', encoding='utf-8').read()
    # 12/18（ばんえい司令部 P0-1）：ばんえいの窓が引き継ぎの空白に入るときも待つ（BG_HOLD）。強制の時刻 18900 は不変
    assert ('if [ "$EL" -gt 18000 ] && { { [ "$PENDING" = 0 ] && [ "${BG_HOLD:-1}" = 0 ]; } || [ "$EL" -gt 18900 ]; }; then'
            in wf)
    assert wf.index('--pending') < wf.index('"$EL" -gt 18000')   # PENDING is computed before the handoff check
    # 12/17: the clock is the job start (setup counted), and the Mac data branch is a persistent clone
    assert 'START=${KM_JOB_T0:-$(date +%s)}' in wf and wf.index('KM_JOB_T0=$(date +%s)') < wf.index('actions/checkout')
    assert '$HOME/.km_local_data' in wf and 'fetch-depth: 5' not in wf


def test_budget_cut_keeps_trio_protection_forward_only():
    from runtime.local_autopilot import budget_series as bs, formal_mix as fm
    rank = [str(i) for i in range(1, 13)]
    tk = [{'bet_type': 'TRIFECTA', 'selection': [a, b, c], 'mec_tier': 'CORE'}
          for a in (1, 2) for b in (1, 2, 3, 4) for c in range(1, 10) if len({a, b, c}) == 3][:40]
    tk += [{'bet_type': 'TRIO', 'selection': [1, 2, c], 'mec_tier': None} for c in (8, 9, 10)]
    old = bs._half(tk, rank, 30)
    new = bs._half(tk, rank, 30, keep_trio=True)
    assert not any(t['bet_type'] == 'TRIO' for t in old)          # the old cut dropped every protected trio
    assert sum(t['bet_type'] == 'TRIO' for t in new) == 3 and len(new) == 30
    summ = {'ranking': rank, 'signed_final_tickets': [t for t in tk if t['bet_type'] != 'TRIO']}
    tt = [(t['bet_type'], t['selection']) for t in tk]
    assert not any(b == 'TRIO' for b, _ in fm.budget_cut30(summ, tt, '2026-12-16'))   # before the rule: unchanged
    assert sum(b == 'TRIO' for b, _ in fm.budget_cut30(summ, tt, '2026-12-17')) == 3
    plan = bs.plan_for([t for t in tk if t['bet_type'] != 'TRIO'], rank, None, None, keep_trio=True)
    assert plan['B6_ALL30'] == bs._half([t for t in tk if t['bet_type'] != 'TRIO'], rank, 30)   # no TRIO: identical


def test_pyramid_trio_same_budget():
    from runtime.local_autopilot import formal_mix as fm
    rank = list(range(1, 13))
    main = [('EXACTA', [1, 2])] + [('TRIFECTA', [a, b, c]) for a in (1, 2) for b in (1, 2, 3) for c in range(1, 9)
                                   if len({a, b, c}) == 3][:59]
    out = fm.pyramid_trio(main, rank, {'form': '1-2-4', 'total': 30})
    trios = [t for t in out if t[0] == 'TRIO']
    assert len(out) == len(main) and 0 < len(trios) <= 5
    assert all(1 in t[1] for t in trios)                      # 1-頭: the formal top horse is in every trio
    assert fm.pyramid_trio(main, rank, {}) == main           # no PAPER judgement: unchanged
    fixed = fm.pyramid_trio(main, rank, {}, fixed=True)
    assert sum(t[0] == 'TRIO' for t in fixed) == 6


def test_pyramid_formation_integrity_and_or_type():
    from runtime.local_autopilot import formal_mix as fm
    rank = list(range(1, 13))
    main = [('TRIFECTA', [a, b, c]) for a in range(1, 4) for b in range(1, 6) for c in range(1, 9)
            if len({a, b, c}) == 3][:60]
    for form, total, cap in (('1-2-4', 30, 5), ('2-2-6', 45, 5), ('1-3-7', 55, 7), ('2-4-8', 70, 8)):
        out = fm.pyramid_trio(main, rank, {'form': form, 'total': total})
        trios = [t[1] for t in out if t[0] == 'TRIO']
        a, b, c = (int(x) for x in form.split('-'))
        assert len(out) == 60 and 0 < len(trios) <= cap and len({tuple(t) for t in trios}) == len(trios)
        assert all(set(t) <= set(rank[:max(c, a + b)]) for t in trios)
        if a == 1:
            assert all(1 in t for t in trios)                       # one head: axis required
        else:
            assert all({1, 2} & set(t) for t in trios)             # two heads: either one (OR type)


def test_statpyr_uses_model_tickets():
    from runtime.local_autopilot import formal_mix as fm
    t = [('EXACTA', [5, 3])] + [('TRIFECTA', [5, 3, c]) for c in (1, 2, 4, 6, 7, 8, 9)]
    summ = {'ranking': [str(i) for i in range(1, 11)], 'roles': {}, '_statpl': {'A': t},
            '_paper_aki': {'form': '1-2-4', 'total': 30}}
    out = fm.gen_variant(summ, 'GEN:STATPYR:arm=0', [('EXACTA', [1, 2])])
    assert len(out) == len(t) and any(x[0] == 'TRIO' and 5 in x[1] for x in out)


def test_kph_tiers_decided_before_tickets():
    from runtime.local_autopilot import formal_mix as fm
    win = {1: .45, 2: .12, 3: .1, 4: .08, 5: .07, 6: .06, 7: .05, 8: .04, 9: .03}
    t, tiers = fm.kph(win, list(range(1, 10)), [('EXACTA', [1, 2])])
    assert tiers['structure'] == '一強' and tiers['honmei'] == [1] and len(tiers['taiko']) == 3
    assert not set(tiers['honmei']) & set(tiers['taiko']) and not set(tiers['taiko']) & set(tiers['himo'])
    assert len(t) == 60 and set(tiers['paths'].values()) >= {'BASIC', 'REV_TAIKO_WIN'}
    tb, _ = fm.kph(win, list(range(1, 10)), [], reversal=False)
    assert all(v == 'BASIC' for v in fm.kph(win, list(range(1, 10)), [], reversal=False)[1]['paths'].values())


def test_pyr2_paper_column_meaning():
    from runtime.local_autopilot import formal_mix as fm
    rank = list(range(1, 13))
    main = [('TRIFECTA', [a, b, c]) for a in range(1, 4) for b in range(1, 6) for c in range(1, 9) if len({a, b, c}) == 3][:60]
    c40 = {tuple(t[1]) for t in fm.pyramid_trio(main, rank, {'form': '1-2-4', 'total': 30}) if t[0] == 'TRIO'}
    c46 = {tuple(t[1]) for t in fm.pyramid_trio(main, rank, {'form': '1-2-4', 'total': 30}, exclusive=True) if t[0] == 'TRIO'}
    assert max(max(t) for t in c40) == 4 and max(max(t) for t in c46) == 5   # third column 3 vs 4 others


def test_krsf_switch_by_structure():
    from runtime.local_autopilot import formal_mix as fm
    rank = list(range(1, 10))
    t = [('EXACTA', [5, 3])] + [('TRIFECTA', [5, 3, c]) for c in (1, 2, 4, 6, 7, 8, 9)]
    base = [('TRIFECTA', [1, 2, c]) for c in range(3, 10)]
    one = {1: .5, 2: .1, 3: .1, 4: .08, 5: .07, 6: .06, 7: .05, 8: .02, 9: .02}
    flat = {h: 1 / 9 for h in rank}
    s = {'ranking': [str(h) for h in rank], 'roles': {}, '_statpl': {'A': t}, '_paper_aki': {'form': '1-2-4', 'total': 30}}
    assert any(5 in x[1] for x in fm.gen_variant(dict(s, _statwin=one), 'GEN:KRSF:v=0', base))      # 一強 -> model
    assert not any(x[1][0] == 5 for x in fm.gen_variant(dict(s, _statwin=flat), 'GEN:KRSF:v=0', base))  # 混戦 -> C40


def test_krsf_records_choice_and_fallback():
    from runtime.local_autopilot import formal_mix as fm
    rank = list(range(1, 10))
    base = [('TRIFECTA', [1, 2, c]) for c in range(3, 10)]
    s = {'ranking': [str(h) for h in rank], 'roles': {}, '_paper_aki': {'form': '1-2-4', 'total': 30}}
    one = {1: .5, 2: .1, 3: .1, 4: .08, 5: .07, 6: .06, 7: .05, 8: .02, 9: .02}
    a = dict(s, _statwin=one, _statpl={'A': None})       # 一強 but no model tickets -> C40 as a fallback
    fm.gen_variant(a, 'GEN:KRSF:v=0', base)
    assert a['_krsf_choice'] == {'structure': '一強', 'choice': 'C40', 'reason': 'FALLBACK_NO_MODEL_TICKETS'}
    b = dict(s)                                           # no model probabilities at all
    fm.gen_variant(b, 'GEN:KRSF:v=0', base)
    assert b['_krsf_choice']['reason'] == 'FALLBACK_NO_MODEL_PROBABILITIES'


def test_b7_weighs_third_horse_less():
    from runtime.local_autopilot import budget_series as bs
    rank = [str(i) for i in range(1, 13)]
    tk = [{'bet_type': 'TRIFECTA', 'selection': [1, 2, 7], 'mec_tier': 'CORE'},
          {'bet_type': 'TRIFECTA', 'selection': [1, 4, 3], 'mec_tier': 'CORE'}]
    assert bs._half(tk, rank, 1)[0]['selection'] == [1, 4, 3]            # sum 0+3+2 < 0+1+6
    assert bs._half(tk, rank, 1, w3=0.5)[0]['selection'] == [1, 2, 7]    # 0+1+3 < 0+3+1
    assert 'B7_ALL30_W3H' in bs.plan_for(tk, rank, None, None)


def test_research_cut_equals_live_cut_from_keep_trio_day(tmp_path, monkeypatch):
    # R24 audit P0-1/2: the research rows and the delivered 30 points use the same cut (incl. the trio rule)
    from runtime.local_autopilot import auto_policy as ap, budget_series as bs
    rank = list(range(1, 13))
    tk = [{'bet_type': 'TRIFECTA', 'selection': [a, b, c], 'mec_tier': 'CORE'}
          for a in (1, 2) for b in (1, 2, 3, 4) for c in range(1, 10) if len({a, b, c}) == 3][:57]
    tk += [{'bet_type': 'TRIO', 'selection': [1, 2, c], 'mec_tier': None} for c in (8, 9, 10)]
    monkeypatch.setattr(ap, '_enabled', lambda: True)
    monkeypatch.setattr(ap, 'active', lambda st, kind, day: {'series': 'B6_ALL30', 'effective_from': '2026-12-10'})
    monkeypatch.setattr(ap, 'load', lambda root: {})
    for day in ('2026-12-16', '2026-12-17'):
        live, _ = ap.apply_budget({'tickets': tk}, rank, None, None, tmp_path, day)
        research = bs.plan_for(tk, rank, None, None, keep_trio=day >= bs.KEEP_TRIO_FROM)['B6_ALL30']
        assert live['tickets'] == research
    assert any(t['bet_type'] == 'TRIO' for t in live['tickets'])


def test_b7_forward_separated_and_loss_stage():
    from runtime.local_autopilot import budget_series as bs
    rows = [{'day': '2026-12-16', 'phase': 'forward', 'B6_ALL30': (3000, 0), 'B7_ALL30_W3H': (3000, 9000)},
            {'day': '2026-12-17', 'phase': 'forward', 'B6_ALL30': (3000, 1000), 'B7_ALL30_W3H': (3000, 500)}]
    s = bs.series(None, rows)
    assert [d for d, _, _ in s['forward']['B7_ALL30_W3H']] == ['2026-12-17']
    assert [d for d, _, _ in s['reference']['B7_ALL30_W3H']] == ['2026-12-16']
    assert bs.b6_b7(rows)['races'] == 1
    smy = {'signed_final_tickets': [{'bet_type': 'TRIO', 'selection': [1, 8, 11]}],
           'tickets_before_budget': [{'bet_type': 'TRIFECTA', 'selection': [1, 2, 3]}], 'tickets': []}
    assert bs.loss_stage(smy, {'payouts': {'TRIO': {'1-8-11': 5000}}}) == 'LOST_MEC_TO_60'


def test_ticket_path_and_fixed_mix():
    from runtime.local_autopilot import budget_series as bs
    smy = {'signed_final_tickets': [{'bet_type': 'TRIFECTA', 'selection': [1, 2, 7]}, {'bet_type': 'EXACTA', 'selection': [1, 2]}],
           'tickets_before_budget': [{'bet_type': 'TRIFECTA', 'selection': [1, 2, 7]}, {'bet_type': 'EXACTA', 'selection': [1, 2]}],
           'tickets': [{'bet_type': 'EXACTA', 'selection': [1, 2]}]}
    p = bs.ticket_path(smy, {'payouts': {'EXACTA': {'1-2': 500}, 'TRIFECTA': {'1-2-7': 9000}, 'TRIO': {'1-2-7': 3000}}})
    assert p == {'EXACTA:1-2': 'KEPT', 'TRIFECTA:1-2-7': 'LOST_60_TO_30', 'TRIO:1-2-7': 'NOT_FORMED'}
    rank = list(range(1, 13))
    tk = [{'bet_type': 'EXACTA', 'selection': [a, b], 'mec_tier': 'CORE'} for a in (1, 2) for b in range(1, 9) if a != b]
    tk += [{'bet_type': 'TRIFECTA', 'selection': [a, b, c], 'mec_tier': 'CORE'}
           for a in (1, 2) for b in (1, 2, 3) for c in range(1, 9) if len({a, b, c}) == 3][:46]
    f = bs._fixed_mix(tk, rank)
    assert len(f) == 30 and sum(x['bet_type'] == 'EXACTA' for x in f) == sum(x['bet_type'] == 'EXACTA' for x in bs._half(tk, rank, 30))
    assert 'B7F_FIXED_MIX' not in __import__('runtime.local_autopilot.auto_policy', fromlist=['x']).BUDGET_SERIES


def test_rev2_delivered_without_rev2_source_is_excluded(tmp_path, monkeypatch):
    import json
    from runtime.local_autopilot import formal_mix as fm
    d = tmp_path / '2026-12-17'
    (d / 'formal').mkdir(parents=True)
    (d / 'queue.json').write_text(json.dumps({'races': {'KAW_01': {'formal_effective': 'rev2', 'formal': {'status': 'SIGNED_FINAL'}}}}))
    (d / 'formal' / 'KAW_01.summary.json').write_text(json.dumps({'ranking': ['1', '2', '3'], 'tickets': []}))
    (d / 'formal' / 'KAW_01.result.json').write_text(json.dumps({'order': [1, 2, 3], 'payouts': {}}))
    monkeypatch.setattr(fm, '_gen_names', lambda root: ())
    assert fm.races(tmp_path) == []
    assert fm.EXCLUDED == [{'day': '2026-12-17', 'key': 'KAW_01', 'reason': 'REV2_DELIVERED_SOURCE_MISSING'}]


def test_fixed_mix_keeps_b6_mix_for_every_bet_type():
    from collections import Counter
    from runtime.local_autopilot import budget_series as bs
    tk = ([{'bet_type': 'EXACTA', 'selection': [a, b], 'mec_tier': 'CORE'} for a in range(1, 6) for b in range(1, 6) if a != b]
          + [{'bet_type': 'TRIO', 'selection': [1, 2, c], 'mec_tier': 'PROTECTION'} for c in range(3, 9)]
          + [{'bet_type': 'TRIFECTA', 'selection': [1, b, c], 'mec_tier': 'CORE'} for b in range(2, 8) for c in range(2, 9) if b != c])
    rank = list(range(1, 10))
    for kt in (False, True):
        assert Counter(x['bet_type'] for x in bs._fixed_mix(tk, rank, kt)) == Counter(x['bet_type'] for x in bs._half(tk, rank, 30, kt))


def test_missing_mec_original_is_source_missing_not_not_formed():
    from runtime.local_autopilot import budget_series as bs
    res = {'payouts': {'EXACTA': {'3-4': 900}}}
    t = [{'bet_type': 'EXACTA', 'selection': [1, 2]}]
    assert bs.loss_stage({'tickets': t}, res) == 'SOURCE_MISSING'
    assert bs.ticket_path({'tickets': t}, res) == {'EXACTA:3-4': 'SOURCE_MISSING'}
    assert bs.loss_stage({'tickets': t, 'signed_final_tickets': t}, res) == 'NOT_FORMED'


def test_gap_robust_read_from_given_revision_dir(tmp_path):
    import json
    from runtime.local_autopilot import budget_series as bs
    (tmp_path / 'K_01.numerical_prediction.json').write_text(json.dumps({'runner_scores': [{'overall': 60}, {'overall': 55}]}))
    (tmp_path / 'K_01.krs_prediction_utility.json').write_text(json.dumps({'summary': [{'horse_no': 4, 'Robustness': 'D'}]}))
    assert bs._gap_robust(tmp_path, 'K_01', ['4', '1']) == {'gap': 5.0, 'robust': 'D'}


def test_r54_60_is_the_60_point_set_when_budget_cut_and_no_promotion():
    from runtime.local_autopilot import formal_mix as fm
    t = lambda n: [{'bet_type': 'EXACTA', 'selection': [1, i]} for i in range(2, 2 + n)]
    assert len(fm.signed({'tickets': t(30), 'tickets_before_budget': t(60)})) == 60
    assert len(fm.signed({'tickets': t(30), 'tickets_before_budget': t(60), 'tickets_r54_60': t(50)})) == 50
    assert len(fm.signed({'tickets': t(40)})) == 40


def test_robust_metrics():
    from runtime.local_autopilot import formal_mix as fm
    r = fm.robust([(100, 0, 0), (100, 50, 1), (100, 900, 1), (100, 0, 0), (100, 0, 0)], ['A', 'A', 'B', 'B', 'B'])
    assert r['pfs'] == 190.0 and r['pfs_ex_top1'] == 10.0 and r['pfs_ex_top3'] == 0.0 and r['net'] == 450
    assert r['profit_rate'] == 20.0 and r['max_loss_streak'] == 2 and r['by_venue'] == {'A': 25.0, 'B': 300.0}


def test_deadline_soon_defers_evidence_refresh_near_t10():
    from datetime import datetime, timedelta, timezone
    from runtime.local_autopilot import run
    now = datetime(2026, 12, 18, 16, 4, 54, tzinfo=timezone(timedelta(hours=9)))
    q = lambda post, **kw: {'races': {'KAW_04': dict({'post_current': post.isoformat()}, **kw)}}
    assert run.deadline_soon(q(now + timedelta(minutes=10, seconds=6)), now)          # 川崎4R 12/18
    assert run.deadline_soon(q(now + timedelta(minutes=21)), now)
    assert not run.deadline_soon(q(now + timedelta(minutes=23)), now)
    assert not run.deadline_soon(q(now + timedelta(minutes=10), check10={'status': 'KEEP'}), now)
    assert not run.deadline_soon(q(now + timedelta(minutes=2)), now)                 # past the freeze


def test_dead_heat_second_from_payouts():
    from runtime.local_autopilot import review as rv
    pay = {'EXACTA': {'9-4': 4910, '9-8': 360}, 'TRIFECTA': {'9-4-8': 11070, '9-8-4': 3480}}
    assert rv.dead_heat([9, 4, 8, 2], pay) == {2: [4, 8]}           # 佐賀1R 12/19
    assert rv.dead_heat([1, 2, 3], {'EXACTA': {'1-2': 500}, 'TRIFECTA': {'1-2-3': 900}}) == {}
    roles = {8: ['W', 'P2'], 9: ['W'], 4: []}
    ev = rv._track('F', [8, 9, 7, 4], roles, [('EXACTA', [9, 8])], [9, 4, 8], {}, None, {2: [4, 8]})
    ev = ev['evaluation']
    assert ev['second_in_P2'] is True and ev['dead_heat'] == {'2': {'horses': [4, 8], 'in_role': [8]}}


def test_ban_deadline_defers_evidence_refresh(tmp_path):
    from datetime import datetime, timedelta, timezone
    import json, pathlib
    from runtime.local_autopilot import run
    now = datetime(2026, 12, 20, 15, 58, 31, tzinfo=timezone(timedelta(hours=9)))
    qp = tmp_path / '2026-12-20' / 'queue.json'
    soon = lambda: run.ban_deadline_soon('2026-12-20', now, root=tmp_path)
    assert not soon()                                                   # no ばんえい meeting / queue
    qp.parent.mkdir()
    put = lambda **kw: qp.write_text(json.dumps({'races': {'05': dict({'post': '2026-12-20T16:10:00+09:00',
                                                                       'state': 'PREDICTION_COMPLETE'}, **kw)}}))
    put()
    assert soon()                                                       # ばんえい5R 12/20
    put(state='DISCOVERED')
    assert soon()
    put(check10={'decision': 'KEEP'})
    assert not soon()
    put(state='SETTLED')
    assert not soon()
    put(post='2026-12-20T16:21:00+09:00')
    assert not soon()                                                   # 22.5 min away
    put(post='2026-12-20T16:03:00+09:00')
    assert not soon()                                                   # past the freeze
    qp.write_text('{')
    assert soon()                                                       # unreadable -> wait
    for bad in ('{}', '{"races": null}', '[]'):
        qp.write_text(bad)
        assert soon()                                                   # no 'races' is unreadable (#805)
    qp.write_text('{"races": {}}')
    assert not soon()                                                   # no meeting today
    src = (pathlib.Path(run.__file__).parents[1] / 'banei_autopilot' / 'run.py').read_text()
    assert f'PRED_FROM, CUTOFF, RESULT_AFTER = 35, {run.BAN_CUTOFF_MIN}, 12' in src and f'CHECK10 = {run.CHECK10_MIN} ' in src
def test_runtime_call_never_waits_past_cutoff(monkeypatch):
    from datetime import datetime, timedelta, timezone
    from runtime.local_autopilot import formal_rakuten as fr
    now = datetime(2026, 12, 21, 13, 41, 6, tzinfo=timezone(timedelta(hours=9)))
    monkeypatch.setattr(fr, '_now', lambda: now)
    monkeypatch.setattr(fr, '_DEADLINE', now + timedelta(minutes=6))          # 浦和4R 12/21: cutoff 13:47
    assert fr._cap(240) == 240
    monkeypatch.setattr(fr, '_DEADLINE', now + timedelta(seconds=150))
    assert fr._cap(240) == 105
    calls = []
    def once(base, path, payload, timeout):
        calls.append((path, timeout))
        if len(calls) == 1:
            raise TimeoutError('The read operation timed out')
        return 200, {}
    monkeypatch.setattr(fr, '_call_once', once)
    assert fr._call('x', '/source/acquire', {}, 200) == (200, {}) and len(calls) == 2
    calls.clear()
    import pytest
    with pytest.raises(TimeoutError):
        fr._call('x', '/final', {}, 200)                                          # never repeated
    monkeypatch.setattr(fr, '_DEADLINE', None)
    assert fr._cap(240) == 240


def test_mac_failover_starts_on_abnormal_end_of_the_local_worker():
    from pathlib import Path
    import yaml
    d = Path(__file__).resolve().parents[1] / '.github/workflows'
    wf = yaml.safe_load((d / 'km-local-mac-failover.yml').read_text())
    on = wf.get('on') or wf[True]
    worker = yaml.safe_load((d / 'km-local-race-day-autopilot.yml').read_text())['name']
    assert on['workflow_run'] == {'workflows': [worker], 'types': ['completed']}
    job = wf['jobs']['failover']
    assert "conclusion == 'failure'" in job['if'] and "conclusion == 'timed_out'" in job['if']
    run = next(s['run'] for s in job['steps'] if 'run' in s)   # step 0 is the sparse checkout (OD-…FAILOVER-WAIT)
    compile(run.split("<<'PY'\n")[1].split('\nPY')[0], 'failover', 'exec')
    assert run.index('MAX_FAILURES_3H') < run.index("'workflow', 'run'")      # bounded before any dispatch
    assert job['timeout-minutes'] * 60 > 300


def test_daily_step_waits_for_ban_windows(tmp_path):
    from datetime import datetime, timedelta, timezone
    import json
    from runtime.local_autopilot import run
    jst = timezone(timedelta(hours=9))
    day = '2026-12-30'
    at = lambda h, m: datetime(2026, 12, 30, h, m, 20, tzinfo=jst)
    waits = lambda t: run.daily_waits_for_ban(day, t, root=tmp_path)
    assert not waits(at(18, 12))                                        # no ばんえい meeting -> unchanged
    qp = tmp_path / day / 'queue.json'
    qp.parent.mkdir()
    put = lambda *rs: qp.write_text(json.dumps({'races': {str(i): x for i, x in enumerate(rs)}}))
    r9 = {'post': '2026-12-30T18:30:00+09:00', 'state': 'PREDICTION_COMPLETE'}
    r12 = {'post': '2026-12-30T20:15:00+09:00', 'state': 'DISCOVERED'}
    put(r9, r12)
    assert waits(at(18, 12))                                            # ばんえい9R 12/30
    put(dict(r9, check10={'decision': 'KEEP'}), r12)
    assert not waits(at(18, 25))                                        # 12R's first window (19:40) is 75 min away
    assert waits(at(19, 20))                                            # 12R's first window within 25 min
    put(dict(r12, state='PREDICTION_COMPLETE', check10={'decision': 'KEEP'}))
    assert not waits(at(20, 10))                                        # the meeting's windows are done
    qp.write_text('{')
    assert waits(at(21, 59))                                            # unreadable -> wait, but bounded
    assert not waits(at(22, 0))
    assert not run.daily_waits_for_ban(day, at(5, 30) + timedelta(days=1), root=tmp_path)   # carry-over of yesterday


def test_daily_step_deferral_keeps_the_day_undecided(tmp_path, monkeypatch):
    from runtime.local_autopilot import auto_promote, run
    ran = []
    monkeypatch.setattr(auto_promote, 'load_state', lambda root: {})
    monkeypatch.setattr(run, 'refresh_day_inputs', lambda *a: ran.append('inputs') or (_ for _ in ()).throw(StopIteration))
    q = {'races': {'A_01': {'status': 'POSTRESULT', 'review': 'x', 'settlement': {}}}}
    monkeypatch.setattr(run, 'daily_waits_for_ban', lambda day, now: True)
    assert run.auto_promotion_daily(q, tmp_path) is None and not ran    # nothing written, tried again next pass
    monkeypatch.setattr(run, 'daily_waits_for_ban', lambda day, now: False)
    import pytest
    with pytest.raises(StopIteration):
        run.auto_promotion_daily(q, tmp_path)
    assert ran == ['inputs']
