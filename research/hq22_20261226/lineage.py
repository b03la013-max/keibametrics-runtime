"""P0-01 ticket lineage (KM-LOCAL-HQ22-20261226-P0P1P2-R1). Research only: reads frozen files, changes nothing.

Every ticket of a race is followed through the stages that really exist in the delivered summary:

  MEC (signed_final_tickets) -> R54_60 (tickets_r54_60, the all-venue 60-point face)
      -> VENUE_60 (tickets_before_budget: the venue's adopted method) -> FINAL (tickets: after the budget series)

R54_60 is in the chain only because the venue methods are built from it; when no method is adopted it IS the 60-point
face. A stage whose array was not stored is reported as UNKNOWN, never as "removed".
"""
from __future__ import annotations

import json
from pathlib import Path

from runtime.local_autopilot.daily_audit import _load, settle

STAGES = ('MEC', 'R54_60', 'VENUE_60', 'FINAL')
UNORDERED = ('TRIO', 'QUINELLA', 'WIDE')


def ticket_id(bet, sel):
    n = [int(x) for x in sel]
    if len(set(n)) != len(n):
        raise ValueError(f'repeated horse in {bet} {sel}')
    return f"{bet}:{'-'.join(map(str, sorted(n) if bet in UNORDERED else n))}"


def _ids(tickets):
    if tickets is None:
        return None
    out = {}
    for t in tickets:
        k = ticket_id(t['bet_type'], t['selection'])
        if k in out:
            raise ValueError(f'duplicate ticket {k}')
        out[k] = t
    return out


def stages(summary):
    s60 = summary.get('tickets_before_budget')
    cut = s60 is not None
    s60 = s60 if cut else summary.get('tickets')
    base = summary.get('tickets_r54_60')
    adopted = (summary.get('auto_promotion') or {}).get('candidate')
    if base is None and not adopted:
        base = s60
    return {'MEC': _ids(summary.get('signed_final_tickets')), 'R54_60': _ids(base), 'VENUE_60': _ids(s60),
            'FINAL': _ids(summary.get('tickets'))}, adopted, (summary.get('budget_policy') or {}).get('series') if cut else None


def lineage(summary):
    """[{ticket, tier, born, died, reason}] for every ticket seen at any stage."""
    st, adopted, series = stages(summary)
    why = {'R54_60': 'CAP_60_ORDER', 'VENUE_60': f'VENUE_METHOD:{adopted}', 'FINAL': f'BUDGET:{series}'}
    rows = []
    for k in dict.fromkeys(k for s in STAGES for k in (st[s] or {})):
        seen = [s for s in STAGES if st[s] is not None and k in st[s]]
        born, last = seen[0], seen[-1]
        after = STAGES[STAGES.index(last) + 1:]
        died = next((s for s in after if st[s] is not None), None)
        unknown = [s for s in STAGES if st[s] is None]
        # a ticket absent from a stage between two stages that hold it: dropped by R54 and brought back by the method
        back = [s for s in STAGES[STAGES.index(born):STAGES.index(last)] if st[s] is not None and k not in st[s]]
        t = st[last][k]
        rows.append({'ticket': k, 'tier': t.get('mec_tier'), 'born': born, 'last': last, 'died': died,
                     'reason': 'KEPT' if last == 'FINAL' else ('UNKNOWN' if died is None else why[died]),
                     'readded_after': back or None, 'unknown_stages': unknown or None,
                     'added_by': None if born == 'MEC' else (st[born][k].get('source') or why.get(born))})
    return rows


def race(day_dir, key, r):
    day_dir = Path(day_dir)
    s = _load(day_dir / 'formal' / ('rev2' if r.get('formal_effective') == 'rev2' else '') / f'{key}.summary.json')
    res = _load(day_dir / f'{key}.result.json')
    if not s or not s.get('tickets') or not res or not res.get('payouts'):
        return None
    gone = {int(x) for x in res.get('non_starters') or []}
    st, adopted, series = stages(s)
    pay = {n: (settle(list(v.values()), res['payouts'], gone) if v is not None else None) for n, v in st.items()}
    won = [dict(x, payout=settle([st[x['last']][x['ticket']]], res['payouts'], gone)[1]) for x in lineage(s)]
    return {'race': key, 'adopted': adopted, 'budget': series, 'settled': pay,
            'winning_tickets': [x for x in won if x['payout'] > 0], 'counts': {n: len(v) if v is not None else None for n, v in st.items()}}


def day(day_dir):
    q = json.loads((Path(day_dir) / 'queue.json').read_text())['races']
    return [x for x in (race(day_dir, k, r) for k, r in sorted(q.items())) if x]


def summary_counts(rows):
    net = lambda p: p[1] - p[0]
    lost = [x['race'] for x in rows if any(t['born'] == 'MEC' and t['last'] != 'FINAL' for t in x['winning_tickets'])]
    return {'races': len(rows), 'mec_winning_ticket_lost': lost,
            'mec_to_final_net_worse': [x['race'] for x in rows if net(x['settled']['FINAL']) < net(x['settled']['MEC'])],
            'before_budget_to_final_net_worse': [x['race'] for x in rows if net(x['settled']['FINAL']) < net(x['settled']['VENUE_60'])]}
