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
from runtime.local_autopilot import stat_model as SM

HERE = Path(__file__).parent
MODEL = HERE / 'h' / 'H_v1.txt.gz'
JST = timezone(timedelta(hours=9))
LAM = (0.9, 0.75)


def freeze(nar_root, root, day, now=None, out_dir=HERE / 'h' / 'freeze', booster=None):
    import lightgbm as lgb
    now, dst = now or datetime.now(JST), Path(out_dir) / f'{day}.json'
    if dst.exists():
        raise FileExistsError(dst)
    q = json.loads((Path(root) / day / 'queue.json').read_text())['races']
    raw = gzip.decompress(MODEL.read_bytes()) if booster is None else b''
    booster = booster or lgb.Booster(model_str=raw.decode())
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
    past = [c for c in L.december(root) if c['day'] < day]
    if cards:
        P, _ = L.score(H.nar_races(nar_root), past + cards, booster, L.blind)
        for c in cards:
            p = P[(day, c['key'])]
            rec[c['key']]['p'] = {str(h): round(v, 6) for h, v in p.items()}
            rec[c['key']]['tickets'] = [[b, s] for b, s in SM.tickets(np.array(list(p.values())), list(p), LAM)]
    out = {'id': 'HQ22-F02', 'day': day, 'frozen_at': now.isoformat(), 'model_sha256': hashlib.sha256(raw).hexdigest() if raw else None,
           'state_through': max((c['day'] for c in past), default=None), 'planned': len(q), 'frozen': len(cards),
           'production_effect': 'NONE', 'races': rec}
    dst.parent.mkdir(parents=True, exist_ok=True)
    with open(dst, 'x') as f:
        json.dump(out, f, ensure_ascii=False, indent=0)
    return out


if __name__ == '__main__':
    o = freeze(*sys.argv[1:4])
    print({k: v for k, v in o.items() if k != 'races'})
