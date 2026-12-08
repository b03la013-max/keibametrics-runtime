"""Article test (pegion_HOLE 2026-12-08): is the empirical q = P(all excluded horses finish 4th or worse) larger than
the market-implied q (Harville on normalised 1/odds)? If yes, the screen carries information beyond the odds.
Usage: python -m runtime.local_autopilot.exclusion_qtest <output root>   (REPLAY only; results in prereg R19)"""
import sys, json, math, itertools
import numpy as np
from pathlib import Path
from runtime.local_autopilot import exclusion_replay as nep   # reuses its races and weekly models (argv[1] = output root)
from runtime.local_autopilot import stat_rank as sr
from scipy.stats import binomtest

def harville_q(p, ex):
    n = len(p); q = 0.0
    for a in range(n):
        if a in ex: continue
        for b in range(n):
            if b in (a,) or b in ex: continue
            for c in range(n):
                if c in (a, b) or c in ex: continue
                q += p[a] * p[b] / (1 - p[a]) * p[c] / (1 - p[a] - p[b])
    return q

rows = {}
for r in nep.races:
    m = nep.models.get(nep.monday(r['day']))
    if not m: continue
    f, odds = sr.race_src(ROOT := nep.ROOT / r['day'], r['key'])
    if not odds or any(h not in odds or odds[h] <= 0 for h in r['hs']): continue
    p = np.array([1 / odds[h] for h in r['hs']]); p = p / p.sum()
    heads = set(np.argsort(-p)[:3])
    sc = {'MARKET_BOTTOM3': p,
          'MODEL_BOTTOM3': nep.logit_pred(m['top'], nep.design(r)),
          'FORMAL_BOTTOM3': r['static']}
    top3 = {r['hs'].index(h) for h in r['top']}
    for name, s in sc.items():
        ex = [i for i in np.argsort(s) if i not in heads][:3]
        qm = harville_q(p, set(ex)); hit = not (set(ex) & top3)
        rows.setdefault(name, []).append((qm, hit))

for name, v in rows.items():
    qm = np.array([x[0] for x in v]); y = np.array([x[1] for x in v], float)
    n = len(v); exp = qm.sum(); obs = y.sum()
    # one-sided-free check: Poisson-binomial ~ normal
    var = (qm * (1 - qm)).sum(); z = (obs - exp) / math.sqrt(var)
    print(f"{name:15s} R={n}  実測q {100*obs/n:5.1f}%  市場が示すq {100*exp/n:5.1f}%  差 {100*(obs-exp)/n:+5.1f}pt  z={z:+.2f}")
