"""Exclusion (reverse-direction) replay on frozen LOCAL inputs (ChatGPT 12/08). Walk-forward weekly; REPLAY/DIAGNOSTIC only.
Usage: python -m runtime.local_autopilot.exclusion_replay <output root>   (results in KM_LOCAL_FORWARD_OOS_PREREG_20261208_R19)"""
import json, sys, math
from pathlib import Path
from datetime import date, timedelta
import numpy as np

from runtime.local_autopilot import stat_rank as sr

ROOT = Path(sys.argv[1])

def load(p):
    try: return json.loads(Path(p).read_text())
    except Exception: return None

races = []
for dd in sorted(ROOT.glob('20??-??-??')):
    for sp in sorted((dd / 'formal').glob('*.summary.json')):
        key = sp.name.split('.')[0]
        res = load(dd / f'{key}.result.json') or {}
        if not res.get('order'): continue
        f, odds = sr.race_src(dd, key)
        if not f: continue
        hs, X, mk = sr.features(f, odds)
        gone = set(res.get('non_starters') or []) | set(res.get('non_starters_inferred') or [])
        order = [int(h) for h in res['order'] if int(h) not in gone and int(h) in hs]
        if len(order) < 8 or len(hs) < 8 or np.all(mk == mk[0]): continue
        hs = [h for h in hs]
        n = len(hs)
        pos = np.array([order.index(h) + 1 if h in order else n for h in hs], float)
        num = None
        for fd in (dd / 'formal' / 'rev2', dd / 'formal'):
            nm = load(fd / f'{key}.numerical_prediction.json')
            if nm and (fd.name != 'rev2' or (fd / f'{key}.result.json').exists()):
                sc = {int(r['runner_id']): float(r['w_score']) for r in nm.get('runner_scores') or [] if r.get('w_score') is not None}
                if sc:
                    m = np.mean(list(sc.values())); num = np.array([sc.get(h, m) for h in hs]); break
        if num is None: continue
        races.append(dict(day=dd.name, key=key, hs=hs, X=X, mk=mk, pos=pos, n=n, static=num, top=order[:3]))

def monday(d):
    x = date.fromisoformat(d); return (x - timedelta(days=x.weekday())).isoformat()

def design(r):   # indices + market + within-race rank of market
    Z = np.column_stack([r['X'], r['mk']])
    return Z

def logit_fit(Z, y, l2=1.0, it=300):
    Z1 = np.column_stack([Z, np.ones(len(Z))]); w = np.zeros(Z1.shape[1])
    for _ in range(it):
        p = 1 / (1 + np.exp(-Z1 @ w)); g = Z1.T @ (p - y) / len(y) + l2 * np.r_[w[:-1], 0] / len(y)
        H = (Z1.T * (p * (1 - p))) @ Z1 / len(y) + l2 * np.eye(len(w)) / len(y)
        w -= np.linalg.solve(H + 1e-6 * np.eye(len(w)), g)
    return w

def logit_pred(w, Z): return 1 / (1 + np.exp(-(np.column_stack([Z, np.ones(len(Z))]) @ w)))

def target_bottom(r):   # reverse direction: finishes in the lower part (position > ceil(n/2))
    return (r['pos'] > math.ceil(r['n'] / 2)).astype(float)

def target_top3(r): return (r['pos'] <= 3).astype(float)

cuts = sorted({monday(r['day']) for r in races})
ev = [r for r in races if monday(r['day']) > cuts[0]]
models = {}
for c in cuts[1:]:
    tr = [r for r in races if r['day'] < c]
    if len(tr) < 80: continue
    Z = np.vstack([design(r) for r in tr])
    models[c] = dict(bot=logit_fit(Z, np.concatenate([target_bottom(r) for r in tr])),
                     top=logit_fit(Z, np.concatenate([target_top3(r) for r in tr])),
                     pl=sr.fit([(r['day'], r['key'], r['hs'], r['X'], r['mk'], r['top']) for r in tr], 'BOTH'),
                     plown=sr.fit([(r['day'], r['key'], r['hs'], r['X'], r['mk'], r['top']) for r in tr], 'OWN'))

def keep_scores(r, m):   # higher = more likely to come (keep); exclusion = lowest k
    Z = design(r)
    return {'C_FORMAL_STATIC': r['static'], 'C_MARKET': r['mk'],
            'D_REVERSE_BOTTOM': -logit_pred(m['bot'], Z),
            'E_FORWARD_TOP3': logit_pred(m['top'], Z),
            'E2_PL_BOTH': sr.design(r['X'], r['mk'], 'BOTH') @ m['pl'],
            'D2_PL_OWN_INDICES': sr.design(r['X'], r['mk'], 'OWN') @ m['plown'],
            'F_BIDIR': None}

res = {}
PAIR = {}
used = 0
for r in ev:
    m = models.get(monday(r['day']))
    if not m: continue
    used += 1
    S = keep_scores(r, m)
    # bidirectional = rank-average of forward top3 and reverse bottom
    from scipy.stats import rankdata
    S['F_BIDIR'] = rankdata(S['E_FORWARD_TOP3']) + rankdata(S['D_REVERSE_BOTTOM'])
    top3 = set(r['top']); w = r['top'][0]
    for name, s in S.items():
        if s is None: continue
        o = np.argsort(s)   # ascending: worst first
        for k in (2, 3, 4, 5):
            ex = {r['hs'][i] for i in o[:k]}
            d = res.setdefault(name, {}).setdefault(k, dict(races=0, any_top3=0, winner=0, second=0, third=0, horses_top3=0, trio_keep=0.0))
            d['races'] += 1; d['any_top3'] += bool(ex & top3); d['winner'] += w in ex
            d['second'] += len(r['top']) > 1 and r['top'][1] in ex; d['third'] += len(r['top']) > 2 and r['top'][2] in ex
            d['horses_top3'] += len(ex & top3)
            PAIR.setdefault((name, k), []).append(bool(ex & top3))
            n = r['n']; d['trio_keep'] += math.comb(n - k, 3) / math.comb(n, 3)

print('races total', len(races), 'evaluated', used, 'days', ev[0]['day'] if ev else None, '..', races[-1]['day'])
for k in (2, 3, 4, 5):
    print(f'--- exclude {k} (field>=8)')
    for name, v in res.items():
        d = v[k]; R = d['races']
        print(f"{name:20s} R={R} 3着内馬を誤除外したレース率 {100*d['any_top3']/R:5.1f}%  勝ち馬 {100*d['winner']/R:4.1f}%  2着 {100*d['second']/R:4.1f}%  3着 {100*d['third']/R:4.1f}%  三連複残存 {100*d['trio_keep']/R:4.1f}%")
json.dump({n: v for n, v in res.items()}, open('exclusion_replay_result.json', 'w'), ensure_ascii=False, indent=1)

from scipy.stats import binomtest
for k in (2, 3):
    for a, b in (('E_FORWARD_TOP3', 'C_MARKET'), ('D_REVERSE_BOTTOM', 'E_FORWARD_TOP3'), ('F_BIDIR', 'E_FORWARD_TOP3'), ('E2_PL_BOTH', 'C_MARKET'), ('E_FORWARD_TOP3', 'C_FORMAL_STATIC')):
        x, y = PAIR[(a, k)], PAIR[(b, k)]
        ab = sum(1 for i, j in zip(x, y) if i and not j); ba = sum(1 for i, j in zip(x, y) if j and not i)
        p = binomtest(ab, ab + ba).pvalue if ab + ba else 1
        print(f"k={k} {a} vs {b}: {a}だけ誤除外 {ab}R / {b}だけ {ba}R  McNemar p={p:.3f}")
