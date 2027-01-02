"""HQ22-F04: same race, same MEC candidates, same number of trifectas, ordered by H + market (record only).

    python -m research.hq22_20261226.mec_select <data>/output
Only the trifectas are compared; exactas of the R54 face stay as they are. H comes from the HQ22-F02 pre-race freeze,
the odds from the signed pre-race card, the candidates from the signed MEC list."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

from research.hq22_20261226 import hist_eval, roles as R, value_eval as V

HERE, T = Path(__file__).parent, 'TRIFECTA'


def _live(r, t):
    return t[0] == T and all(x in r['A'] for x in t[1])


def formal(r):
    return [t for t in r['r54'] if _live(r, t)]


def pool(r):
    out, seen = [], set()
    for t in list(r['r54']) + list(r['mec']):
        if _live(r, t) and tuple(t[1]) not in seen:
            seen.add(tuple(t[1]))
            out.append(t)
    return out


def select(r):
    hs, p = V.mix(r, V.W)
    p = dict(zip(hs, p))
    return sorted(pool(r), key=lambda t: (-R.score(p, V.LAM, t), list(t[1])))[:len(formal(r))]


def evaluate(root, freeze_dir=HERE / 'h' / 'freeze', pre=None):
    pre = pre or json.loads((HERE / 'PREREG_HQ22_F04.json').read_text())
    rows = [r for r in hist_eval.rows_of(root, freeze_dir, pre['forward_from'])[0] if r['MKT'] and set(r['MKT']) == set(r['A']) and formal(r)]
    out = {'id': pre['id'], 'settled': len(rows), 'days': len({r['day'] for r in rows}), 'production_effect': 'NONE'}
    if not rows:
        return dict(out, status='NOT_STARTED')
    a, b, c = R.pfs(rows, select), R.pfs(rows, formal), R.pfs(rows, pool)
    d = [x[1] - x[0] - y[1] + y[0] for x, y in zip(a.pop('rows'), b.pop('rows'))]
    c.pop('rows')
    out.update(SELECT=a, FORMAL=b, ALL_MEC=c, yen_per_race=float(np.mean(d)), yen_ci90=R.day_ci(rows, d))
    if len(rows) < pre['decision']['min_races'] or out['days'] < pre['decision']['min_days']:
        return dict(out, status='MEASURING')
    if out['yen_per_race'] <= 0:
        return dict(out, status='REJECTED')
    return dict(out, status='REPRODUCED' if out['yen_ci90'][0] > 0 and a['pfs_wo3'] > b['pfs_wo3'] else 'INCONCLUSIVE')


if __name__ == '__main__':
    print(json.dumps(evaluate(sys.argv[1]), ensure_ascii=False, indent=1))
