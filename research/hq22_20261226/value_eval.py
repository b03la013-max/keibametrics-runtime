"""HQ22-F03: H + market value selection, scored on unseen races only (record only, no order, no production effect).

Win probability = H^0.67 * MKT^0.46 (weights fitted on 12/4-16). MKT = odds of the signed pre-race card in statmodel.json.
A ticket is preferred when its model probability is at least 1.5 times the one implied by the market with the same
Harville discount; preferred tickets first (by probability), then the rest by probability, up to 18 exacta + 42 trifecta.
    python -m research.hq22_20261226.value_eval <data>/output"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

from research.hq22_20261226 import hist_eval, roles as R
from runtime.local_autopilot import stat_model as SM

HERE = Path(__file__).parent
W, LAM, RATIO, POINTS, EXACTA = {'H': 0.67, 'MKT': 0.46}, (0.9, 0.75), 1.5, 60, 18


def mix(r, w):
    hs = list(r['A'])
    v = np.array([sum(c * np.log(max(r[k][h], 1e-6)) for k, c in w.items()) for h in hs])
    v = np.exp(v - v.max())
    return hs, v / v.sum()


def tickets(r, ratio=RATIO):
    hs, p = mix(r, W)
    _, q = mix(r, {'MKT': 1})
    (ex, tri), (qe, qt) = SM.orders(p, *LAM), SM.orders(q, *LAM)

    def pick(a, b, n):
        m = {x[1:]: x[0] for x in b}
        good = [x for x in a if x[0] / m[x[1:]] >= ratio]
        seen = set(good)
        return (good + [x for x in a if x not in seen])[:n]
    nt = min(len(tri), POINTS - min(len(ex), EXACTA))
    ne = min(len(ex), POINTS - nt)
    return ([('EXACTA', [hs[i] for i in x[1:]]) for x in pick(ex, qe, ne)] + [('TRIFECTA', [hs[i] for i in x[1:]]) for x in pick(tri, qt, nt)])


def evaluate(root, freeze_dir=HERE / 'h' / 'freeze', pre=None):
    pre = pre or json.loads((HERE / 'PREREG_HQ22_F03.json').read_text())
    rows = hist_eval.rows_of(root, freeze_dir, pre['forward_from'])[0]
    no_market = [f"{r['day']} {r['key']}" for r in rows if not r['MKT'] or set(r['MKT']) != set(r['A'])]
    rows = [r for r in rows if f"{r['day']} {r['key']}" not in no_market]
    out = {'id': pre['id'], 'settled': len(rows), 'days': len({r['day'] for r in rows}), 'no_market': no_market, 'production_effect': 'NONE'}
    if not rows:
        return dict(out, status='NOT_STARTED')
    a, b = R.pfs(rows, tickets), R.pfs(rows, lambda r: r['r54'])
    d = [x[1] - x[0] - y[1] + y[0] for x, y in zip(a.pop('rows'), b.pop('rows'))]
    g = []
    for r in rows:
        hs, p = mix(r, W)
        g.append(float(np.log(p[hs.index(r['o3'][0])] / mix(r, {'MKT': 1})[1][hs.index(r['o3'][0])])))
    out.update(V60=a, R54_60=b, yen_per_race=float(np.mean(d)), yen_ci90=R.day_ci(rows, d), logloss_gain_vs_market=float(np.mean(g)), logloss_ci90=R.day_ci(rows, g))
    c = pre['decision']
    if len(rows) < c['min_races'] or out['days'] < c['min_days']:
        return dict(out, status='MEASURING')
    if out['yen_per_race'] <= 0 or out['logloss_gain_vs_market'] <= 0:
        return dict(out, status='REJECTED')
    return dict(out, status='REPRODUCED' if out['yen_ci90'][0] > 0 and a['pfs_wo3'] > b['pfs_wo3'] else 'INCONCLUSIVE')


if __name__ == '__main__':
    print(json.dumps(evaluate(sys.argv[1]), ensure_ascii=False, indent=1))
