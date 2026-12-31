"""HQ22-F02 scorer: settles only races frozen before their start. python -m research.hq22_20261226.hist_eval <data>/output"""
from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path

import numpy as np

from research.hq22_20261226 import roles as R

HERE = Path(__file__).parent


def rows_of(root, freeze_dir, forward_from):
    files = {f.stem: f for f in sorted(Path(freeze_dir).glob('20*.json'))}            # 12/29: frozen by hand
    files.update({f.parent.parent.name: f for f in sorted(Path(root).glob('20*/research/HQ22_F02.json')) if f.parent.parent.name not in files})
    fz = {(dy, k): (o.get('written_at') or o['frozen_at'], v) for dy, o in ((d, json.loads(f.read_text())) for d, f in files.items()) for k, v in o['races'].items()}
    drops, rows, status = [], [], {}
    for r in R.load(root, drops, since=forward_from) if files else []:
        x = fz.get((r['day'], r['key']))
        if not x or r['day'] < forward_from or x[1]['status'] != 'FROZEN' or datetime.fromisoformat(x[0]) >= datetime.fromisoformat(x[1]['post']):
            continue
        p = {int(h): v for h, v in x[1]['p'].items() if int(h) in r['A']}
        if set(p) != set(r['A']):
            status[(r['day'], r['key'])] = 'FIELD_CHANGED'
            continue
        z = sum(p.values())
        rows.append(dict(r, H={h: v / z for h, v in p.items()}, h60=[(b, s) for b, s in x[1]['tickets']]))
    return rows, fz, drops, status


def evaluate(root, freeze_dir=HERE / 'h' / 'freeze', pre=None):
    pre = pre or json.loads((HERE / 'PREREG_HQ22_F02.json').read_text())
    rows, fz, drops, status = rows_of(root, freeze_dir, pre['forward_from'])
    out = {'id': pre['id'], 'planned': len(fz), 'frozen': sum(v['status'] == 'FROZEN' for _, v in fz.values()), 'settled': len(rows),
           'days': len({r['day'] for r in rows}), 'left_out': {f'{d} {k}': w for d, k, w in drops if (d, k) in fz} | {f'{d} {k}': w for (d, k), w in status.items()}}
    if not rows:
        return dict(out, status='NOT_STARTED')
    g = [float(np.log(max(r['H'][r['o3'][0]], 1e-9) / max(r['A'][r['o3'][0]], 1e-9))) for r in rows]
    a, b = R.pfs(rows, lambda r: r['h60']), R.pfs(rows, lambda r: r['r54'])
    d = [x[1] - x[0] - y[1] + y[0] for x, y in zip(a.pop('rows'), b.pop('rows'))]
    out.update(logloss_gain=float(np.mean(g)), logloss_ci90=R.day_ci(rows, g), H60=a, R54_60=b, yen_per_race=float(np.mean(d)), yen_ci90=R.day_ci(rows, d),
               top3={'H': sum(r['o3'][0] in R.top(r['H'], 3) for r in rows), 'A': sum(r['o3'][0] in R.top(r['A'], 3) for r in rows)})
    if len(rows) < 300 or out['days'] < 10:
        return dict(out, status='MEASURING')
    if out['logloss_gain'] <= 0 or out['yen_per_race'] <= 0:
        return dict(out, status='REJECTED')
    return dict(out, status='REPRODUCED' if out['logloss_ci90'][0] > 0 and a['pfs_wo3'] > b['pfs_wo3'] else 'INCONCLUSIVE')


if __name__ == '__main__':
    print(json.dumps(evaluate(sys.argv[1]), ensure_ascii=False, indent=1))
