"""Re-settle PAPER results where a 取消/除外 horse was filed as 競走中止 (Owner decision 2026-12-07, OD-SETTLE-265).

Rakuten's result page shows order '-' for a 取消/除外 horse and writes the status in the 着差 (lead) cell. Until
settle.parse_result read that cell, such horses went to did_not_finish, so combinations containing them were
counted as losing instead of refunded. This tool, offline and from the stored data only:
  - finds <day>/<key>.result.json whose did_not_finish holds a horse the stored result page (backfill rows)
    marks 取消/除外,
  - moves that horse to non_starters and re-settles against the same frozen prediction (prediction_ref, checked
    by ticket_sha256),
  - keeps the original as <key>.result.orig.json (never overwritten), writes a `resettle` block with the
    before/after money, and updates the race's settlement summary in queue.json.
Formal (signed) settlements under formal/ are not rewritten; they are only counted in the report.
Ticket faces, the three proclamations and production numbers are unchanged.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

from runtime.local_autopilot import settle

JST = timezone(timedelta(hours=9))
NONSTART = ('取消', '除外')
REASON = ('OD-SETTLE-265 (Owner 2026-12-07「直して再精算する」): 取消/除外の馬が競走中止として精算され、'
          'その馬を含む組合せが返還されていなかった')
MONEY = ('invest', 'refund', 'effective_invest', 'payout', 'pfs')
SUMMARY = ('order', 'invest', 'refund', 'effective_invest', 'payout', 'win_hit', 'top_in3', 'top3_capture',
           'ordered_pair', 'exact_triple', 'settled_at', 'revision', 'ticket_sha256')


def _j(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def misfiled(result, bf):
    """Horses in result.did_not_finish that the stored result page marks 取消/除外."""
    if not isinstance(result, dict) or not isinstance(bf, dict):
        return []
    dnf = {int(x) for x in (result.get('did_not_finish') or []) if str(x).isdigit()}
    out = set()
    for r in bf.get('rows') or []:
        n = str((r or {}).get('number') or '')
        if n.isdigit() and not str(r.get('order') or '').isdigit() and str(r.get('lead') or '') in NONSTART \
                and int(n) in dnf:
            out.add(int(n))
    return sorted(out)


def _res_from(old, moved):
    gone = set(old.get('non_starters') or []) - set(old.get('non_starters_inferred') or [])
    return {'order': old['order'],
            'non_starters': sorted(gone | set(moved)),
            'did_not_finish': [h for h in old.get('did_not_finish') or [] if h not in moved],
            'corners': old.get('corners') or [],
            'payouts': {k: {(tuple(sorted(int(x) for x in c.split('-'))) if k in settle.UNORDERED
                             else tuple(int(x) for x in c.split('-'))): v for c, v in d.items()}
                        for k, d in (old.get('payouts') or {}).items()}}


def _pred_path(out_root, ref):
    ref = str(ref or '')
    i = ref.rfind('/output/')
    rel = ref[i + len('/output/'):] if i >= 0 else ref
    return Path(out_root) / rel


def resettle_race(out_root, day, key, now=None):
    """-> report dict, or None when nothing to fix. Writes files."""
    out_root = Path(out_root)
    dd = out_root / day
    rp = dd / f'{key}.result.json'
    old = _j(rp)
    moved = misfiled(old, _j(out_root / 'backfill' / 'results' / day / f'{key}.json'))
    if not moved:
        return None
    pp = _pred_path(out_root, old.get('prediction_ref'))
    pred = _j(pp)
    if not isinstance(pred, dict) or (old.get('ticket_sha256') and pred.get('ticket_sha256') != old['ticket_sha256']):
        return {'day': day, 'race': key, 'status': 'SKIPPED_PREDICTION_NOT_FOUND', 'moved': moved}
    st = settle.settle_parsed(_res_from(old, moved), pred, old.get('prediction_ref'), old.get('settled_at'))
    new = dict(old)
    new.update(st)
    before = {k: old.get(k) for k in MONEY}
    after = {k: new.get(k) for k in MONEY}
    new['resettle'] = {'at': (now or datetime.now(JST)).isoformat(), 'reason': REASON,
                       'original': f'{key}.result.orig.json', 'moved_to_non_starters': moved,
                       'before': before, 'after': after}
    orig = dd / f'{key}.result.orig.json'
    if not orig.exists():
        orig.write_text(rp.read_text())
    rp.write_text(json.dumps(new, ensure_ascii=False, indent=1, default=str) + '\n')
    qp = dd / 'queue.json'
    q = _j(qp)
    if isinstance(q, dict) and key in (q.get('races') or {}):
        s = dict(q['races'][key].get('settlement') or {})   # keep the keys a newer queue carries (diagnosis …)
        s.update({k: new.get(k) for k in SUMMARY if k in new})
        if 'diagnosis' in s and 'diagnosis' in new:
            s['diagnosis'] = new['diagnosis']
        s['resettled'] = 'OD-SETTLE-265'
        q['races'][key]['settlement'] = s
        qp.write_text(json.dumps(q, ensure_ascii=False, indent=1, default=str) + '\n')
    formal = dd / 'formal' / f'{key}.result.json'
    return {'day': day, 'race': key, 'status': 'RESETTLED', 'moved': moved, 'before': before, 'after': after,
            'formal_also_affected': bool(misfiled(_j(formal), _j(out_root / 'backfill' / 'results' / day / f'{key}.json')))}


def run(out_root, now=None):
    out_root = Path(out_root)
    rows = []
    for rp in sorted(out_root.glob('20??-??-??/*.result.json')):
        if rp.name.count('.') != 2:
            continue
        r = resettle_race(out_root, rp.parent.name, rp.name.split('.')[0], now)
        if r:
            rows.append(r)
    done = [r for r in rows if r['status'] == 'RESETTLED']
    summary = {'profile': 'KM-LOCAL-RESETTLE-NONSTARTERS-v1.0-20261207', 'reason': REASON, 'races': rows,
               'resettled': len(done),
               'refund_added_yen': sum((r['after']['refund'] or 0) - (r['before']['refund'] or 0) for r in done),
               'payout_change_yen': sum((r['after']['payout'] or 0) - (r['before']['payout'] or 0) for r in done),
               'formal_affected_not_rewritten': [f"{r['day']} {r['race']}" for r in done if r.get('formal_also_affected')]}
    (out_root / 'resettle_nonstarters.json').write_text(json.dumps(summary, ensure_ascii=False, indent=1) + '\n')
    return summary


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out_root')
    a = ap.parse_args()
    s = run(a.out_root)
    print(json.dumps({k: v for k, v in s.items() if k != 'races'}, ensure_ascii=False))


if __name__ == '__main__':
    main()
