"""P1-01/02/03 same-width role comparison and same-budget ticket priority (research only, frozen pre-race inputs).

Everything is read from files frozen before the start (summary, statmodel, krs utility). Results are used only to
score. POOL = A^a * SSR-W^b (log pool); (a, b) and the Harville exponents are fitted on days <= FIT_END only.
All days here are already run: this is REPLAY, never forward OOS.
"""
from __future__ import annotations

import json
import random
from collections import defaultdict
from pathlib import Path

import numpy as np

from runtime.local_autopilot import checkpoint10
from runtime.local_autopilot import shadow_measure as sm
from runtime.local_autopilot.formal_mix import _p2, krs_view, signed

FIT_END = '2026-12-16'
EPS = 1e-4


def _j(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def load(root, drops=None, since=''):
    out, drops = [], drops if drops is not None else []
    for sp in sorted(Path(root).glob('20*/formal/*.statmodel.json')):
        dd, key = sp.parent.parent, sp.name.split('.')[0]
        if dd.name < since:
            continue
        no = lambda why: drops.append((dd.name, key, why))
        if checkpoint10.delivered_revision(dd, key) == 2:
            no('REV2_DELIVERED'); continue
        s, m, u, r = (_j(sp.parent / f'{key}.summary.json'), _j(sp), _j(sp.parent / f'{key}.krs_prediction_utility.json'),
                      _j(dd / f'{key}.result.json'))
        if not s or not s.get('tickets') or not m or m.get('status') != 'OK' or not u or not r or len(r.get('order') or []) < 3:
            no('SOURCE_MISSING'); continue
        gone = {int(x) for x in (r.get('non_starters') or []) + (r.get('non_starters_inferred') or [])}
        kv = krs_view(u)
        A = {int(h): p for h, p in zip(m['horses'], m['win_prob']['A']) if int(h) not in gone}
        MK = {int(h): p for h, p in zip(m['horses'], m['win_prob'].get('MKT') or []) if int(h) not in gone}
        p2, w = _p2(s)
        live = lambda L: [int(h) for h in L if int(h) in A]
        o3 = [int(x) for x in r['order'][:3]]
        if any(h not in A for h in o3) or not live(w):
            no('ORDER_NOT_IN_UNIVERSE'); continue
        out.append({'day': dd.name, 'key': key, 'A': A, 'MKT': MK or None, 'KRS': {h: kv['ssr'].get(h, (0, 0, 0))[0] for h in A},
                    'kv': kv, 'rank': live(s['ranking']), 'noext': live(s.get('ranking_no_external') or []), 'w': live(w), 'p2': live(p2),
                    'o3': o3, 'pay': r['payouts'], 'gone': gone, 'r54': signed(s),
                    'mec': [(t['bet_type'], [int(x) for x in t['selection']]) for t in s.get('signed_final_tickets') or []
                            if not str(t.get('source') or '').startswith('AUTO_PROMOTED')]})
    return out


def pool(r, ab):
    v = {h: (max(r['A'][h], EPS) ** ab[0]) * (max(r['KRS'][h], EPS) ** ab[1]) for h in r['A']}
    z = sum(v.values())
    return {h: x / z for h, x in v.items()}


def ll(rows, f, i=0):
    return -float(np.mean([np.log(max(f(r)[r['o3'][i]], 1e-9)) for r in rows]))


def fit_pool(rows):
    g = [(a, b) for a in np.arange(0, 1.61, 0.1) for b in np.arange(0, 1.01, 0.1) if a + b > 0]
    return min(g, key=lambda ab: ll(rows, lambda r: pool(r, ab)))


def cond(p, used, lam):
    v = {h: max(x, EPS) ** lam for h, x in p.items() if h not in used}
    z = sum(v.values())
    return {h: x / z for h, x in v.items()}


def fit_lam(rows, ab):
    best = {}
    for pos in (1, 2):
        best[pos] = min(np.arange(0.3, 1.21, 0.05), key=lambda L: -sum(
            np.log(cond(pool(r, ab), r['o3'][:pos], L)[r['o3'][pos]]) for r in rows))
    return float(best[1]), float(best[2])


def top(p, k):
    return sorted(p, key=lambda h: (-p[h], h))[:k]


def day_ci(rows, d, n=4000, seed=22):
    by = defaultdict(list)
    for r, x in zip(rows, d):
        by[r['day']].append(x)
    ds, rng = list(by), random.Random(seed)
    v = []
    for _ in range(n):
        s = [by[rng.choice(ds)] for _ in ds]
        v.append(sum(map(sum, s)) / sum(map(len, s)))
    v.sort()
    return v[int(.05 * n)], v[int(.95 * n)]


def cover(rows, base, cand):
    """base/cand: r -> bool. Rescued / lost are counted over all races, never only the successes."""
    b, c = [bool(base(r)) for r in rows], [bool(cand(r)) for r in rows]
    lo, hi = day_ci(rows, [int(y) - int(x) for x, y in zip(b, c)])
    return {'n': len(rows), 'base': sum(b), 'cand': sum(c), 'rescued': sum(y and not x for x, y in zip(b, c)),
            'lost': sum(x and not y for x, y in zip(b, c)), 'ci90': (lo, hi)}


# ---- P1-03: same MEC candidates, same number of tickets of each bet type, another priority
def score(p, lam, t):
    bt, s = t
    if bt == 'TRIO':
        from itertools import permutations
        return sum(score(p, lam, ('TRIFECTA', list(q))) for q in permutations(s))
    if any(h not in p for h in s):
        return 0.0
    v = p[s[0]] * cond(p, s[:1], lam[0])[s[1]]
    return v * cond(p, s[:2], lam[1])[s[2]] if bt == 'TRIFECTA' else v


def reprioritise(r, p, lam):
    """Take the R54 bet mix (points per bet type) and refill it from the race's own MEC list by score."""
    need = defaultdict(int)
    for bt, _ in r['r54']:
        need[bt] += 1
    out = []
    for bt, n in need.items():
        c = [t for t in r['mec'] if t[0] == bt]
        c = c + [t for t in r['r54'] if t[0] == bt and t not in c]
        out += sorted(c, key=lambda t: (-score(p, lam, t), t[1]))[:n]
    return out


def pay(r, tickets):
    i, p, _ = sm.settle(tickets, r['pay'], r['gone'])
    return i, p


def pfs(rows, arm):
    x = [pay(r, arm(r)) for r in rows]
    inv, ret = sum(a for a, _ in x), sum(b for _, b in x)
    tops = sorted((b for _, b in x), reverse=True)[:3]
    return {'inv': inv, 'pay': ret, 'pfs': ret / inv * 100 if inv else None, 'pfs_wo3': (ret - sum(tops)) / inv * 100 if inv else None,
            'hit': sum(b > 0 for _, b in x), 'black': sum(b > a for a, b in x), 'rows': x}
