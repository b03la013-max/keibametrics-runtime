"""OD-SETTLE-265 (Owner 2026-12-07): a 取消/除外 horse shows order '-' and its status in the 着差 (lead) cell."""
import json

from runtime.local_autopilot import resettle_nonstarters as rn
from runtime.local_autopilot import settle

PAY = ('<table summary="払戻金"><tr><th scope="row">三連複</th><td class="number">1-2-3</td>'
       '<td class="money">1,000円</td></tr></table>')


def _html(rows):
    body = ''.join(f'<tr class="box{i}"><td class="order">{o}</td><td class="number">{n}</td>'
                   f'<td class="lead">{lead}</td></tr>' for i, (o, n, lead) in enumerate(rows, 1))
    return f'<tbody class="record">{body}</tbody>' + PAY


def test_lead_cell_marks_non_starter():
    r = settle.parse_result(_html([(1, 1, ''), (2, 2, '1'), (3, 3, 'クビ'), ('-', 4, '除外'), ('-', 5, '取消'),
                                   ('-', 6, '中止')]))
    assert r['non_starters'] == [4, 5]
    assert r['did_not_finish'] == [6]


def test_order_cell_still_works():
    r = settle.parse_result(_html([(1, 1, ''), (2, 2, '1'), (3, 3, '1'), ('取消', 4, '')]))
    assert r['non_starters'] == [4] and r['did_not_finish'] == []


def _setup(tmp_path):
    out = tmp_path / 'output'
    day = out / '2026-11-20'
    (day / 'rev').mkdir(parents=True)
    pred = {'edition': '直前版', 'ticket_sha256': 'abc', 'runners': [{'no': n} for n in range(1, 6)],
            'prediction': {'ranking': [{'no': n} for n in (1, 2, 3, 4, 5)],
                           'tickets': [{'k': '三連複', 'b': '1-2-3'}, {'k': '三連複', 'b': '1-2-4'}]}}
    (day / 'rev' / 'X_01.r1.json').write_text(json.dumps(pred))
    res = settle.parse_result(_html([(1, 1, ''), (2, 2, '1'), (3, 3, '1'), (4, 5, '1'), ('-', 4, '')]))
    assert res['did_not_finish'] == [4]       # the old reading: '-' with no status in the order cell
    st = settle.settle_parsed(res, pred, f'/x/data/output/2026-11-20/rev/X_01.r1.json', '2026-11-20T15:00:00+09:00')
    st['ticket_sha256'] = 'abc'
    (day / 'X_01.result.json').write_text(json.dumps(st))
    (day / 'queue.json').write_text(json.dumps({'races': {'X_01': {'settlement': {}}}}))
    bf = out / 'backfill' / 'results' / '2026-11-20'
    bf.mkdir(parents=True)
    rows = [{'order': '1', 'number': '1', 'lead': ''}, {'order': '2', 'number': '2', 'lead': '1'},
            {'order': '3', 'number': '3', 'lead': '1'}, {'order': '4', 'number': '5', 'lead': '1'},
            {'order': '-', 'number': '4', 'lead': '除外'}]
    (bf / 'X_01.json').write_text(json.dumps({'rows': rows}))
    return out, day, st


def test_resettle_refunds_and_keeps_original(tmp_path):
    out, day, before = _setup(tmp_path)
    assert before['refund'] == 0 and before['payout'] == 1000
    s = rn.run(out)
    assert s['resettled'] == 1 and s['refund_added_yen'] == 100
    new = json.loads((day / 'X_01.result.json').read_text())
    assert new['refund'] == 100 and new['effective_invest'] == 100 and new['payout'] == 1000
    assert 4 in new['non_starters'] and 4 not in new['did_not_finish']
    assert new['resettle']['before']['refund'] == 0 and new['resettle']['after']['refund'] == 100
    assert json.loads((day / 'X_01.result.orig.json').read_text())['refund'] == 0
    q = json.loads((day / 'queue.json').read_text())
    assert q['races']['X_01']['settlement']['refund'] == 100
    # idempotent: the horse is no longer in did_not_finish, the original is never overwritten
    assert rn.run(out)['resettled'] == 0
    assert json.loads((day / 'X_01.result.orig.json').read_text())['refund'] == 0


def test_skips_when_prediction_does_not_match(tmp_path):
    out, day, _ = _setup(tmp_path)
    r = json.loads((day / 'X_01.result.json').read_text())
    r['ticket_sha256'] = 'other'
    (day / 'X_01.result.json').write_text(json.dumps(r))
    s = rn.run(out)
    assert s['resettled'] == 0 and s['races'][0]['status'] == 'SKIPPED_PREDICTION_NOT_FOUND'
    assert not (day / 'X_01.result.orig.json').exists()
