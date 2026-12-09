"""Stacked automatic adoptions, measured apart (ChatGPT 司令部20 2026-12-09 P0-03, Drive q-1150; evidence only).

From 2026-12-10 an auto_promote ticket variant (e.g. G018-IDXABL-ASI) and an auto_policy budget series (e.g. B6_ALL30)
can both be live on the same race: formal_rakuten applies the promoted variant first, then the budget series on top.
Each was adopted on its own comparison (the promotion against the 60-point R54_60, the budget series against the
tickets before the budget), so the delivered combination was never compared as a whole. This module re-settles, on the
same pre-race tickets already saved in formal/<key>.summary.json, four arms per race:

  BASE        the R54_60 tickets (summary.tickets_r54_60; or tickets_before_budget when no promotion was live)
  BASE_BUDGET the same budget series applied to BASE (budget_series.plan_for, same ranking / gap / KRS robustness)
  PROMO       the promoted variant before the budget (summary.tickets_before_budget)
  DELIVERED   the signed delivered tickets (summary.tickets)

and reports, for the races where both were applied (STACKED), each arm's PFS / net / PFS without the largest payout and
the interaction (DELIVERED - PROMO) - (BASE_BUDGET - BASE) in net yen. It never changes the tickets, the 60-point cap,
the adoption rules or the delivery: a single arm's advantage is not taken as the combination's advantage.
Rollback: delete this file and its two hooks in five.py.
"""
from __future__ import annotations

from pathlib import Path

from runtime.local_autopilot import five
from runtime.local_autopilot import shadow_measure as sm

PROFILE = 'KM-LOCAL-STACK-AUDIT-v1.0-20261210'
ARMS = ('BASE', 'BASE_BUDGET', 'PROMO', 'DELIVERED')


def _pairs(tk):
    return [(x['bet_type'], [int(y) for y in x['selection']]) for x in tk or []]


def race_row(summary, result, gap=None, robust=None):
    """-> {'stacked', 'promotion', 'series', arm: (invest, payout)} or None when the race cannot be settled."""
    from runtime.local_autopilot import budget_series
    if not result or not result.get('payouts') or not summary.get('tickets'):
        return None
    promo = summary.get('auto_promotion') or None
    bp = summary.get('budget_policy') or {}
    series = bp.get('series') if bp.get('applied') else None
    before = summary.get('tickets_before_budget') or summary['tickets']
    base = (summary.get('tickets_r54_60') or before) if promo else before
    rank = [int(x) for x in summary.get('ranking') or []]
    base_budget = budget_series.plan_for(base, rank, gap, robust).get(series, base) if series else base
    ns = set(result.get('non_starters') or []) | set(result.get('non_starters_inferred') or [])
    row = {'stacked': bool(promo and series), 'promotion': (promo or {}).get('candidate'), 'series': series}
    for nm, tk in zip(ARMS, (base, base_budget, before, summary['tickets'])):
        inv, pay, _ = sm.settle(_pairs(tk), result['payouts'], ns)
        row[nm] = (inv, pay)
    return row


def rows(root):
    root = Path(root)
    meta = {(r['day'], r['key']): r for r in five._race_rows(root)}
    out = []
    for sp in sorted(root.glob('20??-??-??/formal/*.summary.json')):
        key, day = sp.name.split('.')[0], sp.parent.parent.name
        m = meta.get((day, key)) or {}
        r = race_row(five._load(sp) or {}, five._load(sp.parent.parent / f'{key}.result.json') or {},
                     m.get('gap'), m.get('robust'))
        if r:
            out.append(dict(r, day=day, key=key))
    return out


def _arm(seq):
    inv = sum(i for i, _ in seq)
    pays = sorted((p for _, p in seq), reverse=True)
    pay = sum(pays)
    return {'invest': inv, 'payout': pay, 'net': pay - inv,
            'pfs': round(100 * pay / inv, 2) if inv else None,
            'pfs_ex_top1': round(100 * (pay - pays[0]) / inv, 2) if inv and pays else None}


def report(root=None, rs=None):
    rs = rows(root) if rs is None else rs
    st = [r for r in rs if r['stacked']]
    rep = {'profile': PROFILE, 'races': len(rs), 'stacked': len(st),
           'promotion_only': sum(1 for r in rs if r['promotion'] and not r['series']),
           'budget_only': sum(1 for r in rs if r['series'] and not r['promotion']),
           'combos': sorted({f"{r['promotion']}+{r['series']}" for r in st})}
    if st:
        arms = {a: _arm([r[a] for r in st]) for a in ARMS}
        rep['arms'] = arms
        rep['interaction_net'] = ((arms['DELIVERED']['net'] - arms['PROMO']['net'])
                                  - (arms['BASE_BUDGET']['net'] - arms['BASE']['net']))
        rep['days'] = sorted({r['day'] for r in st})
    return rep


def md(rep):
    L = ['', '**自動採用の併用の分離（G018 等の券面昇格 × B6 等の予算系列、証拠のみ・券面は不変）**', '']
    if not rep.get('stacked'):
        L.append(f"- 併用 0R（昇格のみ {rep.get('promotion_only', 0)}R、予算のみ {rep.get('budget_only', 0)}R）")
        return '\n'.join(L)
    L.append(f"- 併用 {rep['stacked']}R（{'・'.join(rep['combos'])}、{rep['days'][0]}〜{rep['days'][-1]}）")
    ja = {'BASE': 'R54_60', 'BASE_BUDGET': 'R54_60＋予算', 'PROMO': '昇格のみ', 'DELIVERED': '配信（併用）'}
    for a in ARMS:
        x = rep['arms'][a]
        L.append(f"- {ja[a]}：{x['invest']:,}→{x['payout']:,}円 PFS {x['pfs']}%（最大1R除き {x['pfs_ex_top1']}%）、損益 {x['net']:+,}円")
    L.append(f"- 交互作用（配信−昇格のみ）−（R54_60＋予算−R54_60）：{rep['interaction_net']:+,}円。単独の優位を併用の優位としない（100R・2場以上の判定は不変）")
    return '\n'.join(L)
