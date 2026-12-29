"""HQ22-F01: forward measurement of same-width W and same-width P2|winner by the frozen stat model A (record only).

    python -m research.hq22_20261226.forward <data>/output
Reads the records the race-day loop already froze before each start; never changes tickets, roles or the loop."""
from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path

from research.hq22_20261226 import roles as R

PREREG = Path(__file__).with_name('PREREG_HQ22_F01.json')


def frozen_before_post(root, r):
    m = json.loads((Path(root) / r['day'] / 'formal' / f"{r['key']}.statmodel.json").read_text())
    return bool(m.get('post_time')) and datetime.fromisoformat(m['written_at']) < datetime.fromisoformat(m['post_time'])


def evaluate(root, pre=None):
    pre = pre or json.loads(PREREG.read_text())
    drops = []
    rows = [r for r in R.load(root, drops) if r['day'] >= pre['forward_from'] and frozen_before_post(root, r)]
    out = {'id': pre['id'], 'races': len(rows), 'days': len({r['day'] for r in rows}),
           'excluded': [d for d in drops if d[0] >= pre['forward_from']], 'production_effect': 'NONE'}
    if not rows:
        return dict(out, status='NOT_STARTED')
    lam = pre['harville_lambda']['P2']
    p2 = lambda r: [h for h in r['p2'] if h != r['o3'][0]]
    out['W'] = R.cover(rows, lambda r: r['o3'][0] in r['w'], lambda r: r['o3'][0] in R.top(r['A'], len(r['w'])))
    out['P2_GIVEN_W'] = R.cover(rows, lambda r: r['o3'][1] in p2(r),
                                lambda r: r['o3'][1] in R.top(R.cond(r['A'], r['o3'][:1], lam), len(p2(r))))
    if out['races'] < pre['decision']['min_races'] or out['days'] < pre['decision']['min_days']:
        return dict(out, status='MEASURING')
    ok = all(out[k]['ci90'][0] > 0 for k in ('W', 'P2_GIVEN_W'))
    return dict(out, status='REPRODUCED' if ok else 'NOT_REPRODUCED')


if __name__ == '__main__':
    print(json.dumps(evaluate(sys.argv[1]), ensure_ascii=False, indent=1))
