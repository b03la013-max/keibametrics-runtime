"""HQ22-F02: freeze the next day's H predictions and 60-point research faces from the 朝版 cards (record only).

    python -m research.hq22_20261226.hist_freeze <nar_csv_root> <data>/output <YYYY-MM-DD>
Exclusive create: an existing freeze is never rewritten. A race whose start has passed is recorded as AFTER_START."""
from __future__ import annotations

import gzip
import hashlib
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np

from research.hq22_20261226 import hist_live as L
from research.hq22_20261226 import hist_model as H
from research.hq22_20261226 import state_io
from research.hq22_20261226.tree_np import Booster
from runtime.local_autopilot import stat_model as SM

HERE = Path(__file__).parent
MODEL = HERE / 'h' / 'H_v1.txt.gz'
STATE = HERE / 'h' / 'state_20261130.json.gz'
JST = timezone(timedelta(hours=9))
LAM = (0.9, 0.75)
CSV_THROUGH = '2026-11-30'   # HQ22-F02 is one fixed setup: later CSV months are not read during the test
OPEN = ('ABANDONED', 'RESULT_UNAVAILABLE')


def freeze(nar_root, root, day, now=None, out_dir=HERE / 'h' / 'freeze', booster=None, name=None):
    now, dst = now or datetime.now(JST), Path(out_dir) / f'{name or day}.json'
    if dst.exists():
        raise FileExistsError(dst)
    q = json.loads((Path(root) / day / 'queue.json').read_text())['races']
    raw = gzip.decompress(MODEL.read_bytes()) if booster is None else b''
    booster = booster or Booster(raw.decode())
    cards, rec = [], {}
    for k, r in sorted(q.items()):
        p = Path(root) / day / f'{k}.json'
        why = 'AFTER_START' if datetime.fromisoformat(r['post_current']) <= now else 'NO_MORNING_CARD' if not p.exists() else None
        d = json.loads(p.read_text()) if not why else None
        c = L.morning(d) if d else None
        why = why or (None if c and c['venue'] in H.VID and len(c['runners']) >= 4 else 'NOT_ELIGIBLE')
        rec[k] = {'post': r['post_current'], 'status': why or 'FROZEN'}
        if not why:
            rec[k]['card_sha256'], rec[k]['card_saved_at'] = hashlib.sha256(p.read_bytes()).hexdigest(), d['saved_at']
            cards.append(c)
    past = [c for c in L.december(root) if CSV_THROUGH < c['day'] < day]
    if cards:
        st = state_io.load(STATE) if nar_root is None else L.learned([r for r in H.nar_races(nar_root) if r['day'] <= CSV_THROUGH])
        P, _ = L.score(None, past + cards, booster, L.blind, state=st)
        for c in cards:
            p = P[(day, c['key'])]
            rec[c['key']]['p'] = {str(h): round(v, 6) for h, v in p.items()}
            rec[c['key']]['tickets'] = [[b, s] for b, s in SM.tickets(np.array(list(p.values())), list(p), LAM)]
    out = {'id': 'HQ22-F02', 'day': day, 'frozen_at': now.isoformat(), 'model_sha256': hashlib.sha256(raw).hexdigest() if raw else None,
           'state_through': max((c['day'] for c in past), default=None), 'planned': len(q), 'frozen': len(cards),
           'production_effect': 'NONE', 'races': rec}
    dst.parent.mkdir(parents=True, exist_ok=True)
    out['written_at'] = datetime.now(JST).isoformat()
    tmp = dst.with_suffix('.tmp')                 # a killed run never leaves half a freeze behind
    tmp.write_text(json.dumps(out, ensure_ascii=False, indent=0))
    if dst.exists():
        raise FileExistsError(dst)
    tmp.rename(dst)
    return out


def path(root, day):
    return Path(root) / day / 'research' / 'HQ22_F02.json'


def due(root, now):
    """The day to freeze now, or None. Tomorrow from 23:00 once today is closed; otherwise today until its first start.
    A planned race without its 朝版 is waited for until 60 minutes before the first start."""
    for day, night in (((now + timedelta(days=1)).date().isoformat(), True), (now.date().isoformat(), False)):
        qp = Path(root) / day / 'queue.json'
        if (night and now.hour < 23) or path(root, day).exists() or (HERE / 'h' / 'freeze' / f'{day}.json').exists() or not qp.exists():
            continue
        q = json.loads(qp.read_text())['races']
        if not q:
            continue
        if night:
            tp = Path(root) / now.date().isoformat() / 'queue.json'
            if tp.exists() and any(not r.get('settlement') and r.get('status') not in OPEN for r in json.loads(tp.read_text())['races'].values()):
                continue
        first = min(datetime.fromisoformat(r['post_current']) for r in q.values())
        if now >= max(datetime.fromisoformat(r['post_current']) for r in q.values()):
            continue
        if any(not (Path(root) / day / f'{k}.json').exists() for k in q) and (first - now).total_seconds() > 3600:
            continue
        return day
    return None


def auto(root, nar, now=None):
    """Worker entry: at most one freeze per call, then the score of the closed days. Never raises into the worker."""
    import signal
    now = now or datetime.now(JST)
    day = due(root, now)
    if not day:
        return None
    if nar is None and not STATE.exists():       # per-horse history stays out of this public repository
        print('HQ22_F02 SKIP: no history on this worker', flush=True)
        return None
    if hasattr(signal, 'SIGALRM'):
        signal.alarm(300)            # the race work comes first: give up rather than run long
    o = freeze(nar, root, day, now=now, out_dir=path(root, day).parent, name='HQ22_F02')
    print('HQ22_F02_FREEZE', {k: v for k, v in o.items() if k != 'races'}, flush=True)
    from research.hq22_20261226 import hist_eval
    s = hist_eval.evaluate(root)
    dst = Path(root) / 'research'
    dst.mkdir(exist_ok=True)
    (dst / 'HQ22_F02_status.json').write_text(json.dumps(s, ensure_ascii=False, indent=1))
    print('HQ22_F02_STATUS', s['status'], s['settled'], s['days'], flush=True)
    return day


if __name__ == '__main__':
    if sys.argv[1] == '--auto':
        import os
        nar = os.environ.get('KM_NAR_ROOT')      # the Mac's own CSVs; the GitHub fallback has none and skips
        auto(sys.argv[2], Path(nar) / 'hist' / 'nar' if nar else None)
    else:
        o = freeze(None if sys.argv[1] == '-' else sys.argv[1], *sys.argv[2:4])
        print({k: v for k, v in o.items() if k != 'races'})
