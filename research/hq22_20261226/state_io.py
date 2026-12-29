"""State of the history model at CSV_THROUGH as plain JSON, so the freeze runs on any worker (P0 2026-12-29: the Mac disk
was full, the GitHub fallback has no NAR CSV and the 12/30 freeze was skipped). Derived aggregates, not the source rows."""
from __future__ import annotations

import gzip
import json
from collections import deque
from datetime import date
from pathlib import Path

from research.hq22_20261226 import hist_model as H

RUN = ('d', 'spd', 'dist', 'venue', 'wet', 'fp', 'pp', 'l3f', 'ep', 'lp', 'pz', 'load', 'bw', 'jk')


def dump(st, path):
    o = {'h': {n: [s.rating, s.n, s.wins, s.top3, [[q[k].isoformat() if k == 'd' else q[k] for k in RUN] for q in s.runs],
                   [[k, v] for k, v in s.venue.items()], [[list(k), v] for k, v in s.dist.items()], [[k, v] for k, v in s.jk.items()], s.meta]
               for n, s in st.h.items()},
         'par': [[list(k), list(v)] for k, v in st.par.items()], 'parv': [[list(k), list(v)] for k, v in st.parv.items()],
         'jk': dict(st.jk), 'tr': dict(st.tr), 'jv': [[list(k), v] for k, v in st.jv.items()], 'draw': [[list(k), v] for k, v in st.draw.items()]}
    b = json.dumps(o, ensure_ascii=False, separators=(',', ':')).encode()
    Path(path).write_bytes(gzip.compress(b, 9, mtime=0))


def load(path):
    o, st = json.loads(gzip.decompress(Path(path).read_bytes())), H.State()
    for n, (rating, k, wins, top3, runs, ven, dist, jk, meta) in o['h'].items():
        s = st.h[n] = H.Horse()
        s.rating, s.n, s.wins, s.top3, s.meta = rating, k, wins, top3, meta
        s.runs.extend(dict(zip(RUN, [date.fromisoformat(q[0])] + q[1:])) for q in runs)
        s.venue.update({a: b for a, b in ven}); s.dist.update({tuple(a): b for a, b in dist}); s.jk.update({a: b for a, b in jk})
    for k, v in o['par']:
        st.par[tuple(k)] = deque(v, maxlen=600)
    st.parv = {tuple(k): tuple(v) for k, v in o['parv']}
    st.jk.update(o['jk']); st.tr.update(o['tr'])
    st.jv.update({tuple(k): v for k, v in o['jv']}); st.draw.update({tuple(k): v for k, v in o['draw']})
    return st
