"""Nightly audit of one race day (evidence only), standing in for the manual ChatGPT audit (Owner 2026-12-23 09:08:
development must not stop while it is unavailable).

It re-derives the day from the frozen files with its own settlement code (nothing imported from shadow_measure /
review / settle), compares that with what the autopilot recorded, and lists what counts as P0. It changes nothing.
It is a second calculation inside the same system, not a third party's audit; the report says so.

Rollback: remove the DAILY_AUDIT block in run.py.
"""
from __future__ import annotations

import json
from datetime import datetime, timedelta
from pathlib import Path

UNIT = 100
ORDERED = ('EXACTA', 'TRIFECTA', 'BRACKET_EXACTA')
GAP_MIN = 10           # a longer silence of the log is a gap when a race's work fell inside it
LEAD_BEFORE_MIN = 45   # work of a race: formal, delivery and the T-10 check from 45 min before the post ...
FREEZE_MIN = 3         # ... to the freeze
CLOSED = ('ABANDONED', 'RESULT_UNAVAILABLE')


def _load(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def _nums(s):
    return [int(x) for x in str(s).replace('=', '-').split('-')]


def settle(tickets, payouts, out):
    """(stake after refunds, payout) of 100-yen tickets; `out` = horses whose tickets are refunded."""
    table = {}
    for bet, rows in (payouts or {}).items():
        for sel, yen in rows.items():
            try:
                n = _nums(sel)
            except ValueError:      # a published row without horse numbers (no winning ticket / 特払い): nobody's ticket
                continue
            table[bet, tuple(n if bet in ORDERED else sorted(n))] = int(yen)
    stake = paid = 0
    for t in tickets or []:
        n = [int(x) for x in t['selection']]
        if set(n) & out:
            continue
        stake += UNIT
        paid += table.get((t['bet_type'], tuple(n if t['bet_type'] in ORDERED else sorted(n))), 0)
    return stake, paid


def _dt(s):
    return datetime.fromisoformat(str(s).replace('Z', '+00:00')) if s else None


def gaps(log_text, races, day):
    """Silences of the worker log longer than GAP_MIN in which some race had its pre-post work due."""
    stamps = []
    for line in log_text.splitlines():
        try:
            stamps.append(datetime.fromisoformat(f'{day}T{line[:8]}+09:00'))
        except ValueError:
            continue
    out = []
    for a, b in zip(stamps, stamps[1:]):
        if (b - a) <= timedelta(minutes=GAP_MIN):
            continue
        hit = []
        for key, r in races.items():
            post = _dt(r.get('post_current'))
            if not post or r.get('status') in CLOSED:
                continue
            check = _dt((r.get('check10') or {}).get('started_at'))
            lo, hi = post - timedelta(minutes=10), post - timedelta(minutes=FREEZE_MIN)
            if a <= lo and b >= hi and not (check and check < hi):    # the whole T-10 window fell into the silence
                hit.append(key)
        if hit:
            out.append({'from': a.strftime('%H:%M'), 'to': b.strftime('%H:%M'),
                        'minutes': round((b - a).total_seconds() / 60), 'races': sorted(hit)})
    return out


def audit(out, races=None):
    """races: the running queue (its file can be one tick old: 大井11R 12/24 was listed as not reviewed)."""
    out = Path(out)
    races = races if races is not None else (_load(out / 'queue.json') or {}).get('races') or {}
    p0, rows, labels = [], [], {}
    add = lambda kind, key, detail='': p0.append({'kind': kind, 'race': key, 'detail': detail})
    for key, r in sorted(races.items()):
        if r.get('status') == 'RESULT_UNAVAILABLE' and not r.get('abandoned'):
            # 記録のみ（Drive HQ3_LOCAL_CP063 L80, n509）：配信済みのまま結果照会を使い切ったレースは、中止（全額返還）と
            # 結果未取得の区別がつかないまま日次判定の入口を通る（12/27 金沢5R＝雪で取止め、精算・返還の記録なし）
            f = r.get('formal') or {}
            if (f.get('delivery') or {}).get('USER_DELIVERY_SENT') and not f.get('no_bet'):
                add('配信済みで結果未取得（中止か未確認）', key, f"結果照会 {r.get('result_attempts', 0)}回・返還の記録なし")
        if r.get('status') in CLOSED:
            continue
        post = _dt(r.get('post_current'))
        f = r.get('formal') or {}
        sent = _dt((f.get('delivery') or {}).get('USER_DELIVERY_SENT'))
        if f.get('no_bet'):
            pass
        elif not sent:
            add('正式配信なし', key)
        elif post and sent >= post:
            add('発走後の配信', key, sent.isoformat())
        elif not (f.get('delivery') or {}).get('READBACK_VERIFIED'):
            add('配信の読み戻し未確認', key)
        if not r.get('check10'):
            add('発走10分前の確認なし', key)
        elif 'REVISION_2_HOLD' in str(r['check10'].get('decision')) or 'NO_TIME' in str(r['check10'].get('decision')):
            add('直前版を作れず初版のまま', key, str(r['check10'].get('decision'))[:120])
        res = _load(out / f'{key}.result.json')
        if not res or not res.get('payouts'):
            add('結果なし', key)
            continue
        if not r.get('review'):
            add('反省なし', key)
        if not res.get('corners'):
            add('通過順なし', key)
        else:
            last = str(res['corners'][-1][0])
            labels[last] = labels.get(last, 0) + 1
        rev2 = r.get('formal_effective') == 'rev2'
        s = _load(out / 'formal' / ('rev2' if rev2 else '') / f'{key}.summary.json')
        if not s:
            add('配信した版の原本なし', key, 'rev2' if rev2 else 'rev1')
            continue
        gone = {int(x) for x in res.get('non_starters') or []}
        stake, paid = settle(s.get('tickets'), res['payouts'], gone)
        rec = r.get('formal_settlement') or {}
        if (rec.get('effective_invest'), rec.get('payout')) != (stake, paid):
            add('精算の不一致', key, f"記録 {rec.get('effective_invest')}/{rec.get('payout')} 検算 {stake}/{paid}")
        if len(s.get('tickets') or []) > 60:
            add('60点上限超過', key, str(len(s['tickets'])))
        row = {'race': key, 'stake': stake, 'paid': paid, 'points': len(s.get('tickets') or [])}
        if s.get('tickets_r54_60') is not None:   # the all-venue method, before a venue's adopted method
            after = s.get('tickets_before_budget') or s.get('tickets')
            row['base'], row['adopted'] = settle(s['tickets_r54_60'], res['payouts'], gone), settle(after, res['payouts'], gone)
        rows.append(row)
    try:
        log_text = (out / 'autopilot_log.txt').read_text()
    except OSError:
        log_text = ''
    for g in gaps(log_text, races, out.name):
        add('自動実行の空白', ','.join(g['races']), f"{g['from']}〜{g['to']}（{g['minutes']}分）")

    def total(rs):
        i, p = sum(x['stake'] for x in rs), sum(x['paid'] for x in rs)
        top = max((x['paid'] for x in rs), default=0)
        return {'races': len(rs), 'stake': i, 'paid': p, 'pfs': round(100 * p / i, 2) if i else None,
                'pfs_without_top1_payout': round(100 * (p - top) / i, 2) if i else None,
                'profitable': sum(x['paid'] > x['stake'] for x in rs),
                'hit_but_loss': sum(0 < x['paid'] <= x['stake'] for x in rs)}
    venues, method = {}, {}
    for v in sorted({x['race'][:3] for x in rows}):
        rs = [x for x in rows if x['race'][:3] == v]
        venues[v] = total(rs)
        ad = [x for x in rs if 'base' in x]
        if ad:
            method[v] = {'races': len(ad), 'base_paid': sum(x['base'][1] for x in ad),
                         'adopted_paid': sum(x['adopted'][1] for x in ad)}
    try:   # 記録のみ（Drive 精読 LOCAL036 P0）：改訂版の結果票を学習の読取が拾っているか
        from runtime.local_autopilot.formal_rakuten import learning_reader_audit
        lra = learning_reader_audit(out, until=out.name)
        lra['omitted_rows'] = max(0, len(lra['races']) - 30)
        lra['races'] = lra['races'][-30:]
    except Exception as e:   # never stop the daily audit
        lra = {'error': type(e).__name__}
    return {'day': out.name, 'races': len(races), 'settled': len(rows), 'p0': p0, 'total': total(rows),
            'venues': venues, 'adopted_method': method, 'last_corner_labels': labels, 'evidence_only': True,
            'learning_reader_audit': lra}


def md(a):
    t = a['total']
    L = [f"## 日次監査 {a['day']}（同じ仕組みの中の別計算。第三者の監査ではない・証拠のみ）", '',
         f"精算 {a['settled']}/{a['races']}R：投資 {t['stake']:,}円・払戻 {t['paid']:,}円・PFS {t['pfs']}%"
         f"（最大払戻1Rの払戻を除くと {t['pfs_without_top1_payout']}%）・黒字 {t['profitable']}R・的中赤字 {t['hit_but_loss']}R", '']
    lra = a.get('learning_reader_audit') or {}
    if lra.get('basis') == 'PATH_ONLY':
        L += [f"改訂結果票の所在（{lra['until']}までの累計） {lra['rev2_receipts']}件、"
              f"同名旧版あり {lra['root_read_instead']}件、改訂版のみ {lra['not_read']}件。"
              f"無効パス {lra['invalid_paths']}件、明細省略 {lra['omitted_rows']}件。学習への採用件数は未確認。", '']
    elif lra.get('error'):
        L += ['改訂結果票の所在を確認できませんでした。', '']
    lab = a.get('last_corner_labels') or {}      # 園田・金沢 publish 「4コーナー」, not 「4角」: not a missing record
    L += [f"通過順 {sum(lab.values())}/{a['settled']}R 取得済み（最終コーナーの表記：" +
          '・'.join(f'{k} {v}R' for k, v in sorted(lab.items())) + '）', '']
    if a['p0']:
        L += [f"**P0 {len(a['p0'])}件**", '', '| 種類 | レース | 内容 |', '|---|---|---|']
        L += [f"| {x['kind']} | {x['race']} | {x['detail']} |" for x in a['p0']]
    else:
        L.append('**P0 なし**')
    L += ['', '| 競馬場 | R | 投資 | 払戻 | PFS | 競馬場別方式の払戻差（採用後−採用前） |', '|---|---|---|---|---|---|']
    for v, x in a['venues'].items():
        m = a['adopted_method'].get(v)
        d = f"{m['adopted_paid'] - m['base_paid']:+,}円（{m['races']}R）" if m else ''
        L.append(f"| {v} | {x['races']} | {x['stake']:,} | {x['paid']:,} | {x['pfs']}% | {d} |")
    return '\n'.join(L) + '\n'


def write(out, races=None):
    a = audit(out, races)
    rv = Path(out) / 'review'
    rv.mkdir(exist_ok=True)
    (rv / 'daily_audit.json').write_text(json.dumps(a, ensure_ascii=False, indent=1) + '\n')
    (rv / 'daily_audit.md').write_text(md(a))
    return a
