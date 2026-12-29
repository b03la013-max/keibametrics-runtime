"""Score the frozen pre-race cards (signed SOURCE receipts) with the history model H. Research only, no request."""
from __future__ import annotations

import json
import re
from pathlib import Path

import numpy as np

from research.hq22_20261226 import hist_model as H


def jockey(x):
    return re.sub(r'\s*[(（].*', '', str(x or '')).lstrip('☆▲△◇★').strip()


def card(receipt, result=None):
    a = receipt['artifact']
    c, h = a['source_race_context'], a['rakuten_card_header']
    if h.get('surface') != 'DIRT':
        return None
    order = [int(x) for x in (result or {}).get('order') or []]
    gone = {int(x) for x in ((result or {}).get('non_starters') or []) + ((result or {}).get('non_starters_inferred') or [])}
    rn = [{'no': int(x['horse_no']), 'frame': x.get('frame_no'), 'name': x['name'].strip(), 'sex': None, 'age': None, 'jockey': jockey(x.get('jockey')),
           'trainer': None, 'load': x.get('load'), 'bw': x.get('body_weight'), 'time': None, 'l3f': None, 'pop': None, 'odds': x.get('win_odds'),
           'fin': order.index(int(x['horse_no'])) + 1 if int(x['horse_no']) in order else None}
          for x in a['active_runner_universe']['runners'] if int(x['horse_no']) not in gone]
    return {'day': c['race_date'], 'venue': c['venue_id'], 'no': int(c['race_no']), 'distance': int(h['distance']), 'going': h.get('going') or '',
            'prize': None, 'early': {}, 'late': {}, 'runners': rn, 'key': f"{c['venue_id']}_{int(c['race_no']):02d}"}


def december(root, since='2026-12-01'):
    out = []
    for p in sorted(Path(root).glob('20*/formal/*.source_receipt.json')):
        d = p.parent.parent
        if d.name < since:
            continue
        rp = d / f"{p.name.split('.')[0]}.result.json"
        r = card(json.loads(p.read_text()), json.loads(rp.read_text()) if rp.exists() else None)
        if r and r['venue'] in H.VID:
            out.append(r)
    return out


def learned(nar):
    """State after every NAR day given."""
    st, i = H.State(), 0
    nar = [dict(r, prize=r['prize'] if r['prize'] and r['prize'] > 0 else None) for r in nar]
    while i < len(nar):
        j = i
        while j < len(nar) and nar[j]['day'] == nar[i]['day']:
            j += 1
        st.learn(nar[i:j]); i = j
    return st


def score(nar, cards, booster, view=lambda c: c, state=None):
    """{(day, key): {horse_no: win prob}}; each day is learned (order only, no times) after it was scored."""
    st = state or learned([r for r in nar if r['day'] < min(c['day'] for c in cards)])
    out, seen = {}, [0, 0, 0]
    for d in sorted({c['day'] for c in cards}):
        day = [c for c in cards if c['day'] == d]
        for c in day:
            p = H.softmax(booster.predict(st.feats(view(c)).astype(np.float32)))
            out[(d, c['key'])] = {x['no']: float(q) for x, q in zip(c['runners'], p)}
            for x in c['runners']:
                seen[0] += 1; seen[1] += x['name'] in st.h; seen[2] += st.jk[x['jockey']][0] >= 30
        st.learn([c for c in day if sum(x['fin'] is not None for x in c['runners']) >= 4])
    return out, seen


def morning(paper, scratched=()):
    """The card of the 朝版 (previous evening): no carried weight, body weight or going yet."""
    a = paper['race']
    if a.get('surface') != 'DIRT':
        return None
    rn = [{'no': int(x['no']), 'frame': x.get('frame'), 'name': x['name'].strip(), 'sex': None, 'age': None, 'jockey': jockey(x.get('jockey')), 'trainer': None,
           'load': None, 'bw': None, 'time': None, 'l3f': None, 'pop': None, 'fin': None} for x in sorted(paper['prediction']['ranking'], key=lambda x: int(x['no']))]
    return {'day': a['race_date'], 'venue': a['venue_id'], 'no': int(a['race_no']), 'distance': int(a['distance']), 'going': '', 'prize': None, 'early': {},
            'late': {}, 'runners': rn, 'key': f"{a['venue_id']}_{int(a['race_no']):02d}"}


def blind(c):
    """A frozen T-13 card reduced to what the 朝版 knows (to measure the cost of the early freeze)."""
    return dict(c, going='', runners=[dict(x, load=None, bw=None) for x in c['runners']])
