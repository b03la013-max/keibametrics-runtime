"""HQ22-F02 side-by-side scorer (evidence only; Drive HQ3_LOCAL_CP087 / L102, n521).

hist_eval.evaluate re-normalises H over the horses still running but keeps A (stat model) as roles.load left it:
A has the scratched horses removed and is *not* re-normalised.  When a scratched horse still carried weight in A,
the same forecast placed on both sides scores a false gain of -log(sum A) for H.  CP087 measured +0.003270 on 273R
(max +0.333888, 12/26 高知3R).

This module does not touch hist_eval.py (frozen in SHA256SUMS for the pre-registration).  It rebuilds the same rows
and reports the original gain next to the symmetric one (both sides normalised over the same runners).  Which one
the single F02 decision uses is an Owner decision; nothing here changes a status, a ticket or a coefficient.

python -m research.hq22_20261226.hist_eval_sym <data>/output
"""
from __future__ import annotations

import json
import math
import sys
from datetime import datetime
from pathlib import Path

import numpy as np

from research.hq22_20261226 import hist_eval as E
from research.hq22_20261226 import roles as R

EPS = 1e-9


def _norm(p):
    s = math.fsum(p.values())
    if not p or not s > 0 or any(not isinstance(v, (int, float)) or v < 0 for v in p.values()):
        return None
    return {h: v / s for h, v in p.items()}


def _rows(root, freeze_dir, pre):
    files = {f.stem: f for f in sorted(Path(freeze_dir).glob('20*.json'))}
    files.update({f.parent.parent.name: f for f in sorted(Path(root).glob('20*/research/HQ22_F02.json')) if f.parent.parent.name not in files})
    fz = {(dy, k): (o.get('written_at') or o['frozen_at'], v)
          for dy, o in ((d, json.loads(f.read_text())) for d, f in files.items()) for k, v in o['races'].items()}
    out = []
    for r in R.load(root, [], since=pre['forward_from']) if files else []:
        x = fz.get((r['day'], r['key']))
        if not x or r['day'] < pre['forward_from'] or x[1]['status'] != 'FROZEN' or datetime.fromisoformat(x[0]) >= datetime.fromisoformat(x[1]['post']):
            continue
        p = {int(h): v for h, v in x[1]['p'].items() if int(h) in r['A']}
        if set(p) != set(r['A']):
            continue                                   # FIELD_CHANGED in hist_eval as well
        out.append((r, p))
    return out


def evaluate(root, freeze_dir=E.HERE / 'h' / 'freeze', pre=None):
    pre = pre or json.loads((E.HERE / 'PREREG_HQ22_F02.json').read_text())
    orig = E.evaluate(root, freeze_dir, pre)
    pairs = _rows(root, freeze_dir, pre)
    out = {'id': pre['id'], 'evidence_only': True, 'source': 'Drive HQ3_LOCAL_CP087 (L102)', 'settled': len(pairs),
           'original': {k: orig.get(k) for k in ('logloss_gain', 'logloss_ci90', 'status')}}
    if not pairs:
        return dict(out, symmetric=None, a_mass_below_1=0, false_gain_mean=None)
    rows, g_sym, g_orig, fake, low = [], [], [], [], 0
    for r, p in pairs:
        H, A = _norm(p), _norm(r['A'])
        w = r['o3'][0]
        if H is None or A is None:
            continue
        m = math.fsum(r['A'].values())
        low += m < 1 - 1e-6
        rows.append(r)
        g_sym.append(float(np.log(max(H[w], EPS) / max(A[w], EPS))))
        g_orig.append(float(np.log(max(H[w], EPS) / max(r['A'][w], EPS))))
        fake.append(float(-np.log(m)) if m > 0 else None)
    out.update(symmetric={'logloss_gain': float(np.mean(g_sym)), 'logloss_ci90': R.day_ci(rows, g_sym), 'n': len(rows)},
               original_recomputed=float(np.mean(g_orig)), a_mass_below_1=int(low),
               false_gain_mean=float(np.mean([f for f in fake if f is not None])) if any(f is not None for f in fake) else None)
    return out


if __name__ == '__main__':
    print(json.dumps(evaluate(sys.argv[1]), ensure_ascii=False, indent=1))
