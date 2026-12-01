"""B5 n56 Stage Timing Ledger (工程別所要時間台帳) — evidence only.

Source: Drive 精読 gap n56 (ケイバメトリクス監査・記録の基盤, gap_tracker B5 due 2026-12-05).
Each prediction edition records how long each stage took (card fetch, engine compute,
shadow29, render+write) and the margin between the save time and the race cutoff, so the
deadline hit rate can be analysed by stage.  Nothing here is read by ranking, tickets,
KRS, capital or the formal path.
"""
from __future__ import annotations

from datetime import datetime

STAGES = ('fetch_s', 'compute_s', 'shadow_s', 'render_write_s')
NEAR_CUTOFF_S = 120  # "close call" band for the daily summary (descriptive only)


def record(t0, t1, t2, t3, t4, saved_at, cutoff_at, fetched_at=None):
    """Per-edition stage durations (monotonic seconds) and cutoff margin."""
    vals = dict(zip(STAGES, (t1 - t0, t2 - t1, t3 - t2, t4 - t3)))
    out = {k: round(max(v, 0.0), 3) for k, v in vals.items()}
    out['total_s'] = round(max(t4 - t0, 0.0), 3)
    saved = datetime.fromisoformat(saved_at) if isinstance(saved_at, str) else saved_at
    out['margin_to_cutoff_s'] = round((cutoff_at - saved).total_seconds(), 1)
    if fetched_at:
        fetched = datetime.fromisoformat(fetched_at) if isinstance(fetched_at, str) else fetched_at
        out['source_age_at_save_s'] = round((saved - fetched).total_seconds(), 1)
    out['slowest_stage'] = max(STAGES, key=lambda k: out[k])
    out['status'] = 'OK'
    out['evidence_only'] = True
    return out


def _pct(vals, q):
    if not vals:
        return None
    s = sorted(vals)
    i = min(len(s) - 1, max(0, int(round(q * (len(s) - 1)))))
    return round(s[i], 3)


def summarize(queue):
    """Daily summary over queue['races'][*]['editions'][*]['stage_timing'] (descriptive)."""
    rows = []
    for key, r in (queue.get('races') or {}).items():
        for e in r.get('editions') or []:
            st = e.get('stage_timing')
            if isinstance(st, dict) and st.get('status') == 'OK':
                rows.append((key, e.get('edition'), st))
    if not rows:
        return {'status': 'NO_DATA', 'editions': 0, 'evidence_only': True}
    out = {'status': 'OK', 'editions': len(rows), 'evidence_only': True, 'stages': {}}
    for k in STAGES + ('total_s',):
        v = [st[k] for _, _, st in rows if isinstance(st.get(k), (int, float))]
        out['stages'][k] = {'p50': _pct(v, .5), 'p90': _pct(v, .9), 'max': max(v) if v else None}
    margins = [st['margin_to_cutoff_s'] for _, _, st in rows if isinstance(st.get('margin_to_cutoff_s'), (int, float))]
    out['after_cutoff'] = sum(1 for m in margins if m < 0)
    out['near_cutoff'] = sum(1 for m in margins if 0 <= m < NEAR_CUTOFF_S)
    slow = {}
    for _, _, st in rows:
        slow[st.get('slowest_stage')] = slow.get(st.get('slowest_stage'), 0) + 1
    out['slowest_stage_counts'] = slow
    late = sorted(((k, ed, st['margin_to_cutoff_s'], st.get('slowest_stage')) for k, ed, st in rows
                   if isinstance(st.get('margin_to_cutoff_s'), (int, float)) and st['margin_to_cutoff_s'] < NEAR_CUTOFF_S),
                  key=lambda x: x[2])
    out['close_calls'] = [{'race': k, 'edition': ed, 'margin_s': m, 'slowest_stage': s} for k, ed, m, s in late[:20]]
    return out


def write_daily(day_dir):
    import json
    from pathlib import Path
    d = Path(day_dir)
    qp = d / 'queue.json'
    q = json.loads(qp.read_text()) if qp.exists() else {}
    o = summarize(q)
    rv = d / 'review'
    rv.mkdir(parents=True, exist_ok=True)
    (rv / 'stage_timing.json').write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
    return o
