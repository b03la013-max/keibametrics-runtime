"""P1-01 history model H (KM-LOCAL-HQ22-P0P1P2-20261228-R1). Research only, NON-PRODUCTION.

Learns the finishing order directly from every NAR start since 2023-01 (Owner-downloaded official CSVs) instead of from
the 29 indices of about 1,500 races. Every feature of a start uses days strictly before its race day: the state is
updated only after the whole day was featurised. No odds, popularity of the race itself, or result is an input.
"""
from __future__ import annotations

import csv
import json
import math
from collections import defaultdict, deque
from datetime import date
from pathlib import Path

import numpy as np

VENUE = {'盛岡': 'MOR', '水沢': 'MIZ', '浦和': 'URW', '船橋': 'FNB', '大井': 'OHI', '川崎': 'KAW', '金沢': 'KNZ', '笠松': 'KSM',
         '名古屋': 'NGY', '園田': 'SON', '姫路': 'HMJ', '高知': 'KOC', '佐賀': 'SAG', '門別': 'MON'}
VID = {v: i for i, v in enumerate(sorted(VENUE.values()))}
FEATURES = ['rating', 'rating_n', 'spd_last', 'spd_best5', 'spd_avg5', 'spd_wavg', 'spd_dist', 'spd_going', 'l3f_avg5', 'fin_last', 'fin_avg5',
            'fin2', 'win_rate', 'top3_rate', 'starts', 'pop_last', 'pop_avg5', 'beat_pop', 'early_avg5', 'late_gain5', 'lead_share', 'days', 'dist_chg',
            'same_venue', 'venue_top3', 'dist_top3', 'prize_avg5', 'prize_last', 'prize_chg', 'load', 'load_chg', 'bw', 'bw_chg', 'age', 'sex_f',
            'frame', 'no_rel', 'jk_win', 'jk_top3', 'jk_venue', 'tr_win', 'tr_top3', 'jk_horse', 'jk_chg', 'jk_up', 'draw_bias', 'pace_press']
REL = ['rating', 'spd_last', 'spd_best5', 'spd_avg5', 'spd_wavg', 'l3f_avg5', 'fin_avg5', 'top3_rate', 'pop_avg5', 'early_avg5', 'prize_avg5',
       'load', 'jk_win', 'jk_top3', 'tr_top3', 'bw']
CONTEXT = ['venue', 'distance', 'wet', 'field']
NAN = float('nan')


def _i(x):
    try:
        return int(str(x).strip())
    except ValueError:
        return None


def _f(x):
    s = ''.join(c for c in str(x or '') if c in '0123456789.')
    try:
        return float(s)
    except ValueError:
        return None


def clock(x):
    """NAR 'タイム' is M SS t without separators: 1040 = 1:04.0, 540 = 54.0."""
    x = str(x or '').strip()
    if not x.isdigit() or int(x) == 0:
        return None
    t = int(x)
    return t // 1000 * 60 + (t % 1000) / 10


def _corner(s):
    import re
    pos, k = {}, 0
    for tok in re.findall(r'\([^)]*\)|\d+', str(s or '')):
        n = [int(v) for v in re.findall(r'\d+', tok)]
        for h in n:
            pos.setdefault(h, k + 1)
        k += len(n)
    return pos


def _csv(p):
    b = Path(p).read_bytes()
    try:
        t = b.decode('utf-8-sig')
    except UnicodeDecodeError:
        t = b.decode('cp932')
    return csv.DictReader(t.splitlines())


def nar_races(root):
    races = {}
    for m in sorted(Path(root).glob('20????')):
        for r in _csv(next(m.glob('*_racelist.csv'))):
            v = VENUE.get(r['競馬場'].strip())
            if not v or '芝' in r['芝ダート区分']:
                continue
            c = [r[f'コーナー通過順{i}'] for i in range(1, 9) if r[f'コーナー通過順{i}']]
            d = r['競走年月日']
            races[(v, d, _i(r['レース番号']))] = {
                'day': f'{d[:4]}-{d[4:6]}-{d[6:]}', 'venue': v, 'no': _i(r['レース番号']), 'distance': _i(r['距離']) or 0, 'going': r['馬場'].strip(),
                'prize': _f(r['1着賞金(円)']), 'early': _corner(c[0]) if c else {}, 'late': _corner(c[-1]) if c else {}, 'runners': []}
        for h in _csv(next(m.glob('*_horselist.csv'))):
            r = races.get((VENUE.get(h['競馬場'].strip()), h['競走年月日'], _i(h['レース番号'])))
            t = h['着順'].strip()
            if r is None or '取' in t or '除' in t or not t:
                continue
            r['runners'].append({'no': _i(h['馬番']), 'frame': _i(h['枠番']), 'name': h['馬名'].strip(), 'sex': h['性'].strip(), 'age': _i(h['齢']),
                                 'jockey': h['騎手名'].strip(), 'trainer': h['調教師'].strip(), 'load': _f(h['負担重量']), 'bw': _f(h['馬体重']),
                                 'fin': _i(t), 'time': clock(h['タイム']), 'l3f': _f(h['上がり3F']), 'pop': _i(h['人気'])})
    return sorted((r for r in races.values() if len(r['runners']) >= 4), key=lambda r: (r['day'], r['venue'], r['no']))


class Horse:
    __slots__ = ('rating', 'n', 'runs', 'wins', 'top3', 'venue', 'dist', 'jk', 'meta')

    def __init__(self):
        self.rating, self.n, self.runs, self.wins, self.top3 = 0.0, 0, deque(maxlen=12), 0, 0
        self.venue, self.dist, self.jk, self.meta = defaultdict(lambda: [0, 0]), defaultdict(lambda: [0, 0]), defaultdict(lambda: [0, 0]), {}


def _mean(v):
    v = [x for x in v if x is not None and x == x]
    return sum(v) / len(v) if v else NAN


class State:
    """Everything known at the start of a day. feats() reads it, learn() is called once per finished day."""
    def __init__(self):
        self.h, self.par = {}, defaultdict(lambda: deque(maxlen=600))
        self.jk, self.tr, self.jv = (defaultdict(lambda: [0.0, 0.0, 0.0]) for _ in range(3))
        self.draw, self.parv = defaultdict(lambda: [0.0, 0.0]), {}

    @staticmethod
    def rate(c, i, prior, m):
        return (c[i] + prior * m) / (c[0] + m)

    def feats(self, r):
        rn, D = r['runners'], date.fromisoformat(r['day'])
        wet = 1.0 if any(k in (r['going'] or '') for k in '重不') else 0.0
        n, X = len(rn), []
        for x in rn:
            s = self.h.get(x['name'])
            f = dict.fromkeys(FEATURES, NAN)
            if s:
                R = list(s.runs)[::-1]
                sp = [q['spd'] for q in R]
                sp5 = [v for v in sp[:5] if v is not None]
                f.update(rating=s.rating, rating_n=min(s.n, 40), starts=s.n, win_rate=(s.wins + .1) / (s.n + 1), top3_rate=(s.top3 + .3) / (s.n + 1),
                         spd_last=next((v for v in sp[:2] if v is not None), NAN), spd_best5=max(sp5) if sp5 else NAN, spd_avg5=_mean(sp5),
                         spd_wavg=sum(v * .7 ** i for i, v in enumerate(sp5)) / sum(.7 ** i for i in range(len(sp5))) if sp5 else NAN,
                         spd_dist=_mean([q['spd'] for q in R if abs(q['dist'] - r['distance']) <= 100]), spd_going=_mean([q['spd'] for q in R if q['wet'] == wet]),
                         l3f_avg5=_mean([q['l3f'] for q in R[:5]]), fin_last=R[0]['fp'] if R else NAN, fin_avg5=_mean([q['fp'] for q in R[:5]]),
                         fin2=_mean([q['fp'] for q in R[:2]]), pop_last=R[0]['pp'] if R and R[0]['pp'] is not None else NAN, pop_avg5=_mean([q['pp'] for q in R[:5]]),
                         beat_pop=_mean([q['pp'] - q['fp'] for q in R[:5] if q['pp'] is not None]), early_avg5=_mean([q['ep'] for q in R[:5]]),
                         late_gain5=_mean([q['ep'] - q['lp'] for q in R[:5] if q['ep'] is not None and q['lp'] is not None]),
                         lead_share=_mean([float(q['ep'] == 0) for q in R[:5] if q['ep'] is not None]),
                         prize_avg5=_mean([q['pz'] for q in R[:5]]), prize_last=next((q['pz'] for q in R if q['pz'] is not None), NAN))
                if R:
                    f.update(days=min((D - R[0]['d']).days, 400), dist_chg=r['distance'] - R[0]['dist'], same_venue=float(R[0]['venue'] == r['venue']),
                             load_chg=(x['load'] - R[0]['load']) if x.get('load') and R[0]['load'] else NAN,
                             bw_chg=(x['bw'] - R[0]['bw']) if x.get('bw') and R[0]['bw'] else NAN, jk_chg=float(R[0]['jk'] != x['jockey']),
                             jk_up=self.rate(self.jk[x['jockey']], 2, .3, 30) - self.rate(self.jk[R[0]['jk']], 2, .3, 30))
                a, b, c = s.venue[r['venue']], s.dist[(r['venue'], r['distance'])], s.jk[x['jockey']]
                f.update(venue_top3=(a[1] + .9) / (a[0] + 3), dist_top3=(b[1] + .9) / (b[0] + 3), jk_horse=(c[1] + .9) / (c[0] + 3))
            meta = s.meta if s else {}
            tr = x.get('trainer') or meta.get('trainer')
            age, sex = x.get('age'), x.get('sex') or meta.get('sex')
            if age is None and meta.get('born'):
                age = D.year - meta['born']
            db = self.draw[(r['venue'], r['distance'], min(x['no'], 14))]
            f.update(load=x.get('load') or NAN, bw=x.get('bw') or meta.get('bw') or NAN, age=age if age is not None else NAN, sex_f=float(sex == '牝') if sex else NAN,
                     frame=x['frame'] or NAN, no_rel=x['no'] / n, jk_win=self.rate(self.jk[x['jockey']], 1, .1, 30), jk_top3=self.rate(self.jk[x['jockey']], 2, .3, 30),
                     jk_venue=self.rate(self.jv[(x['jockey'], r['venue'])], 2, .3, 30), draw_bias=db[1] / (db[0] + 50))
            if tr:
                f.update(tr_win=self.rate(self.tr[tr], 1, .1, 30), tr_top3=self.rate(self.tr[tr], 2, .3, 30))
            X.append(f)
        fronts = [f['early_avg5'] for f in X]
        for i, f in enumerate(X):   # rivals that usually race as far forward as this horse
            f['pace_press'] = sum(1 for j, e in enumerate(fronts) if j != i and e == e and e <= .25)
            f['prize_chg'] = f['prize_avg5'] - (r['prize'] if r.get('prize') else _mean([g['prize_avg5'] for g in X]))
        A = np.array([[f[k] for k in FEATURES] for f in X], float)
        J = [FEATURES.index(k) for k in REL]
        with np.errstate(all='ignore'):
            ok = ~np.isnan(A[:, J])
            mu = np.where(ok.any(0), np.nansum(A[:, J], 0) / np.maximum(ok.sum(0), 1), np.nan)
        ctx = np.tile([VID[r['venue']], r['distance'], wet, n], (n, 1))
        return np.hstack([A, A[:, J] - mu, ctx])

    def learn(self, day):
        by = defaultdict(list)
        for r in day:
            by[r['venue']].append(r)
        for v, rs in by.items():
            dev, var = {}, []
            for r in rs:
                p = self.par[(v, r['distance'])]
                if len(p) >= 30:
                    k = (v, r['distance'])
                    if k not in self.parv or self.parv[k][0] != len(p) // 25:
                        self.parv[k] = (len(p) // 25, float(np.median(p)))
                    m = self.parv[k][1]
                    for x in r['runners']:
                        if x.get('time') and .85 < x['time'] / m < 1.2:
                            dev[id(x)] = (m - x['time']) / m * 1000
                            s = self.h.get(x['name'])
                            q = [y['spd'] for y in list(s.runs)[-5:] if y['spd'] is not None] if s else []
                            if q:
                                var.append(dev[id(x)] - sum(q) / len(q))
            var = float(np.median(var)) * len(var) / (len(var) + 10) if var else 0.0   # track variant of the day, shrunk
            for r in rs:
                rn = [x for x in r['runners']]
                n = len(rn)
                l3 = [x['l3f'] for x in rn if x.get('l3f')]
                l3m = _mean(l3)
                sts = [self.h.setdefault(x['name'], Horse()) for x in rn]
                rt = [s.rating for s in sts]
                fin = [x['fin'] or n for x in rn]
                for i, (x, s) in enumerate(zip(rn, sts)):
                    g = sum((1.0 if fin[i] < fin[j] else .5 if fin[i] == fin[j] else 0.0) - 1 / (1 + math.exp(rt[j] - rt[i])) for j in range(n) if j != i) / (n - 1)
                    s.rating = rt[i] + g * max(.35, 1.2 / math.sqrt(1 + s.n * .5))
                    fp = (fin[i] - 1) / (n - 1)
                    e, l = r['early'].get(x['no']), r['late'].get(x['no'])
                    s.runs.append({'d': date.fromisoformat(r['day']), 'spd': dev[id(x)] - var if id(x) in dev else None, 'dist': r['distance'], 'venue': v,
                                   'wet': 1.0 if any(k in (r['going'] or '') for k in '重不') else 0.0, 'fp': fp, 'pp': (x['pop'] - 1) / (n - 1) if x.get('pop') else None,
                                   'l3f': l3m - x['l3f'] if x.get('l3f') else None, 'ep': (e - 1) / (n - 1) if e else None, 'lp': (l - 1) / (n - 1) if l else None,
                                   'pz': math.log(r['prize']) if r.get('prize') else None, 'load': x.get('load'), 'bw': x.get('bw'), 'jk': x['jockey']})
                    w, t3 = float(fin[i] == 1), float(fin[i] <= 3)
                    s.n += 1; s.wins += w; s.top3 += t3
                    for d, k in ((s.venue, v), (s.dist, (v, r['distance'])), (s.jk, x['jockey'])):
                        d[k][0] += 1; d[k][1] += t3
                    if x.get('trainer'):
                        s.meta['trainer'] = x['trainer']
                    if x.get('sex'):
                        s.meta['sex'] = x['sex']
                    if x.get('age'):
                        s.meta['born'] = int(r['day'][:4]) - x['age']
                    if x.get('bw'):
                        s.meta['bw'] = x['bw']
                    for c in (self.jk[x['jockey']], self.jv[(x['jockey'], v)], self.tr[x.get('trainer') or s.meta.get('trainer') or '?']):
                        c[0] += 1; c[1] += w; c[2] += t3
                    b = self.draw[(v, r['distance'], min(x['no'], 14))]
                    b[0] += 1; b[1] += .5 - fp
                    if x.get('time'):
                        self.par[(v, r['distance'])].append(x['time'])


def featurise(races, start):
    """Chronological pass. A day is learned only after all its races were featurised."""
    st, out, i = State(), [], 0
    while i < len(races):
        j = i
        while j < len(races) and races[j]['day'] == races[i]['day']:
            j += 1
        for r in races[i:j]:
            if r['prize'] is not None:
                r['prize'] = r['prize'] if r['prize'] > 0 else None
            if r['day'] >= start:
                q = dict(r, prize=math.log(r['prize']) if r.get('prize') else None)
                out.append((r, st.feats(q).astype(np.float32)))
        st.learn(races[i:j])
        i = j
    return out


def pl_objective(sizes, fins, w=(1.0, .6, .4)):
    """Plackett-Luce on the first three places, as a LightGBM objective (race = softmax group)."""
    edge = np.concatenate([[0], np.cumsum(sizes)[:-1]])
    grp = np.repeat(np.arange(len(sizes)), sizes)

    def f(pred, _=None):
        m = np.maximum.reduceat(pred, edge)[grp]
        e = np.exp(pred - m)
        g, h = np.zeros_like(pred), np.zeros_like(pred)
        for k, wk in enumerate(w, 1):
            y = (fins == k).astype(float)
            has = np.add.reduceat(y, edge)[grp] == 1          # a dead heat or a missing place gives no stage
            a = e * (fins >= k)
            p = a / np.maximum(np.add.reduceat(a, edge)[grp], 1e-12)
            g += wk * np.where(has, p - y, 0)
            h += wk * np.where(has, p * (1 - p), 0)
        return g, np.maximum(h, 1e-6)
    return f


def softmax(s):
    e = np.exp(s - np.max(s))
    return e / e.sum()
