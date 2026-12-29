"""B10 n461 時刻差集計 (Drive HQ3_LOCAL_CP057 の Astra 依頼) — evidence only.

For every race whose T-10 check finished: when the combination-odds evidence (odds/<key>.combo.json) was
requested and received per kind, against the T-10 finish, the internal cutoff (post - CUTOFF_MIN) and the post,
plus the state of the try (complete / partial / invalid / missing / not started / no record) and its stop reason.
Nothing here is read by ranking, tickets, the T-10 decision, KRS, the signature or the delivery.
Writes review/combo_timing.{json,md}. Never raises from write_daily's caller's point of view (caller wraps it).
"""
from __future__ import annotations

import json
from datetime import datetime, timedelta
from pathlib import Path

KINDS = ('sanrentan', 'sanrenfuku', 'umatan')
CUTOFF_MIN = 3   # same as run.CUTOFF_MIN (kept here to avoid importing run)


def _ts(v):
    try:
        t = datetime.fromisoformat(v)
        return t if t.utcoffset() is not None else None
    except Exception:  # noqa: BLE001
        return None


def _secs(a, b):
    return None if a is None or b is None else round((b - a).total_seconds(), 1)


def state(co):
    """COMPLETE / PARTIAL / INVALID / MISSING / NOT_STARTED / NO_RECORD / ERROR for the race's last try."""
    if not isinstance(co, dict) or not co:
        return 'NO_RECORD'
    if co.get('error'):
        return 'ERROR'
    if co.get('not_started'):
        return 'NOT_STARTED'
    kinds = co.get('kinds') if isinstance(co.get('kinds'), dict) else {}
    vals = [kinds.get(k) for k in KINDS]
    if all(v == 'OK' for v in vals):
        return 'COMPLETE'
    if any(v in ('OK', 'PARTIAL') for v in vals):
        return 'PARTIAL'
    if any(v == 'INVALID' for v in vals):
        return 'INVALID'
    return 'MISSING'


def race_row(key, r, combo):
    c10 = r.get('check10') if isinstance(r.get('check10'), dict) else {}
    post = _ts(r.get('post_current') or '')
    cut = post - timedelta(minutes=CUTOFF_MIN) if post else None
    c10_end = _ts(c10.get('finished_at') or '')
    co = r.get('combo_odds')
    # Keep other races in the evidence report even if this history is malformed.
    prev = co.get('previous', []) if isinstance(co, dict) else []
    reason = co.get('stopped') if isinstance(co, dict) else None
    valid = ((co is None or isinstance(co, dict) and bool(co))
             and isinstance(prev, list) and all(isinstance(v, dict) and 'previous' not in v for v in prev)
             and (reason is None or isinstance(reason, str)))
    row = {'race': key, 'post': r.get('post_current') if post else None, 'check10_started_at': c10.get('started_at'),
           'check10_finished_at': c10.get('finished_at') if c10_end else None, 'state': state(co) if valid else 'ERROR',
           'stopped': reason if isinstance(reason, str) else None,
           'tries': ((1 + len(prev)) if co else 0) if valid else None,
           'check10_end_to_post_s': _secs(c10_end, post), 'kinds': {}}
    aud = (combo or {}).get('audit') if isinstance(combo, dict) else None
    req, rec = [], []
    for k in KINDS:
        a = (aud or {}).get(k) if isinstance(aud, dict) else None
        if not isinstance(a, dict):
            continue
        rq, rc = _ts(a.get('requested_at') or ''), _ts(a.get('received_at') or '')
        row['kinds'][k] = {'requested_at': a.get('requested_at'), 'received_at': a.get('received_at'),
                           'request_to_receive_s': _secs(rq, rc), 'receive_to_cutoff_s': _secs(rc, cut),
                           'receive_to_post_s': _secs(rc, post)}
        if rq:
            req.append(rq)
        if rc:
            rec.append(rc)
    row['check10_end_to_first_request_s'] = _secs(c10_end, min(req)) if req else None
    row['last_receive_to_cutoff_s'] = _secs(max(rec), cut) if rec else None
    row['last_receive_to_post_s'] = _secs(max(rec), post) if rec else None
    row['received_after_cutoff'] = bool(rec and cut and max(rec) > cut)
    return row


def _med(v):
    v = sorted(x for x in v if x is not None)
    if not v:
        return None
    n = len(v)
    return v[n // 2] if n % 2 else round((v[n // 2 - 1] + v[n // 2]) / 2, 1)


def summarize(day_dir, q):
    d = Path(day_dir)
    rows = []
    for key, r in sorted((q.get('races') or {}).items()):
        if not isinstance(r, dict) or not isinstance(r.get('check10'), dict) or not r['check10'].get('finished_at'):
            continue
        p = d / 'odds' / f'{key}.combo.json'
        try:
            combo = json.loads(p.read_text()) if p.exists() else None
        except Exception:  # noqa: BLE001
            combo = None
        rows.append(race_row(key, r, combo))
    by_state, by_stop = {}, {}
    for x in rows:
        by_state[x['state']] = by_state.get(x['state'], 0) + 1
        if x['stopped']:
            by_stop[x['stopped']] = by_stop.get(x['stopped'], 0) + 1
    return {'profile': 'KM-LOCAL-COMBO-TIMING-B10-n461', 'evidence_only': True, 'race_date': d.name,
            'races_with_check10': len(rows), 'by_state': by_state, 'by_stop_reason': by_stop,
            'received_after_cutoff': sum(1 for x in rows if x['received_after_cutoff']),
            'median_check10_end_to_first_request_s': _med([x['check10_end_to_first_request_s'] for x in rows]),
            'median_last_receive_to_post_s': _med([x['last_receive_to_post_s'] for x in rows]),
            'min_last_receive_to_cutoff_s': min((x['last_receive_to_cutoff_s'] for x in rows
                                                 if x['last_receive_to_cutoff_s'] is not None), default=None),
            'races': rows}


def _md(o):
    L = [f"# {o['race_date']} 組合せオッズ（証拠）の時刻差（B10 n461、証拠のみ）", '',
         f"- T-10 見直しの済んだレース {o['races_with_check10']}、状態 {o['by_state']}、停止理由 {o['by_stop_reason']}",
         f"- 締切（発走{CUTOFF_MIN}分前）より後の受信 {o['received_after_cutoff']}件、"
         f"T-10 完了→最初の要求 中央値 {o['median_check10_end_to_first_request_s']}秒、"
         f"最後の受信→発走 中央値 {o['median_last_receive_to_post_s']}秒、最後の受信→締切 最小 {o['min_last_receive_to_cutoff_s']}秒",
         '- 秒の負の値は締切・発走より後。券面・締切・署名・配信には使わない。NO_RECORD は記録なし、NOT_STARTED は予算切れで始まらなかった仕事（n516）。', '',
         '| レース | 発走 | T-10完了 | 状態 | 停止 | 試行 | T-10→要求(秒) | 最後の受信→締切(秒) | 最後の受信→発走(秒) |',
         '|---|---|---|---|---|---:|---:|---:|---:|']
    for x in o['races']:
        L.append(f"| {x['race']} | {(x['post'] or '')[11:16]} | {(x['check10_finished_at'] or '')[11:19]} | {x['state']} | "
                 f"{x['stopped'] or ''} | {x['tries']} | {x['check10_end_to_first_request_s'] if x['check10_end_to_first_request_s'] is not None else '-'} | "
                 f"{x['last_receive_to_cutoff_s'] if x['last_receive_to_cutoff_s'] is not None else '-'} | "
                 f"{x['last_receive_to_post_s'] if x['last_receive_to_post_s'] is not None else '-'} |")
    return '\n'.join(L) + '\n'


def write_daily(day_dir):
    d = Path(day_dir)
    qp = d / 'queue.json'
    q = json.loads(qp.read_text()) if qp.exists() else {}
    o = summarize(d, q)
    rv = d / 'review'
    rv.mkdir(parents=True, exist_ok=True)
    (rv / 'combo_timing.json').write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
    (rv / 'combo_timing.md').write_text(_md(o))
    return o
