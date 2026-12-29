"""P2-01 same-budget comparator + calibration + 47R ledger (research only). Arms with a different budget are refused."""
from __future__ import annotations

import numpy as np

from research.hq22_20261226 import roles as R


def compare(rows, arms, points):
    """{arm: r -> tickets}. Every arm must hold exactly the same number of points in every race (refunds come later)."""
    out, base = {}, None
    for name, f in arms.items():
        tk = [f(r) for r in rows]
        for r, t in zip(rows, tk):
            ids = [(b, tuple(sorted(s)) if b == 'TRIO' else tuple(s)) for b, s in t]
            if len(set(ids)) != len(ids):
                raise ValueError(f"{name} {r['day']} {r['key']}: duplicate ticket")
            if any(h not in r['A'] and h not in r['gone'] for _, s in t for h in s):
                raise ValueError(f"{name} {r['day']} {r['key']}: horse outside the field")
            if len(t) != points(r):
                raise ValueError(f"{name} {r['day']} {r['key']}: {len(t)} points, budget {points(r)}")
        x = [R.pay(r, t) for r, t in zip(rows, tk)]
        net = [p - i for i, p in x]
        base = base or net
        inv, ret = sum(i for i, _ in x), sum(p for _, p in x)
        tops = sorted(range(len(x)), key=lambda k: -x[k][1])[:3]
        eq = np.cumsum(net)
        streak = cur = 0
        for n in net:
            cur = cur + 1 if n < 0 else 0
            streak = max(streak, cur)
        out[name] = {'pfs': None if not inv else 100 * ret / inv, 'pfs_payout_wo3': None if not inv else 100 * (ret - sum(x[k][1] for k in tops)) / inv,
                     'pfs_races_wo3': 100 * (ret - sum(x[k][1] for k in tops)) / max(1, inv - sum(x[k][0] for k in tops)),
                     'net': ret - inv, 'hit': sum(p > 0 for _, p in x), 'black': sum(p > i for i, p in x), 'hit_loss': sum(0 < p <= i for i, p in x),
                     'top_share': 100 * max(p for _, p in x) / ret if ret else None, 'max_dd': int(max(np.maximum.accumulate(np.maximum(eq, 0)) - eq)),
                     'losing_streak': streak, 'yen_vs_first': sum(n - b for n, b in zip(net, base)) / len(rows),
                     'ci90_day': R.day_ci(rows, [n - b for n, b in zip(net, base)])}
    return out


def calibration(rows, f, bins=8):
    p = np.array([f(r)[h] for r in rows for h in r['A']])
    y = np.array([h == r['o3'][0] for r in rows for h in r['A']], float)
    q = np.quantile(p, np.linspace(0, 1, bins + 1))
    ix = np.clip(np.searchsorted(q, p, side='right') - 1, 0, bins - 1)
    return {'logloss': R.ll(rows, f), 'brier_race': float(((p - y) ** 2).sum() / len(rows)),
            'reliability': [(round(float(p[ix == b].mean()), 3), round(float(y[ix == b].mean()), 3), int((ix == b).sum())) for b in range(bins)]}
