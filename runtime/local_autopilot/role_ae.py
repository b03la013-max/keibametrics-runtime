"""B7 n269: metrics for the region we actually bought (W / P2 / P3 roles and the ticket set).  (evidence only)

Drive source: 【リメイク版#1】競馬AI開発 #52 05:31-07:41 (read 2026-11-23): only ~4 % of runners have EV > 1, and a
whole-field logloss gain (0.2073 -> 0.2071) went together with a worse return (the video's claim, unverified here).
So a whole-field metric getting better is NOT a reason to promote anything; we also look at the bought region.

Per frozen <KEY>.json of a day (ranking = the delivered mark order, roles as engine.py assigns them):
  1. role A/E: runners grouped by role W (1着候補) / P2 (2着候補) / P3 (3着候補) / X (×).  Per group:
     n, wins, top-3, A/E_market = wins / sum(p_market), A/E_p_win = wins / sum(p_win), top-3 rate (Wilson 95 %),
     and top3 A/E = top-3 count / sum(Harville P(in top 3) from p_win).
  2. ticket hit vs Harville: for every delivered combo (単勝/複勝/ワイド/馬連/馬単/三連複/三連単), the Harville
     probability from the frozen p_win (normalised over the ranking) is summed per bet type and compared with the
     actual number of hit combos -> ratio hits / expected.  Dead heats are not modelled (first 3 of the order).
  3. boundary: top-3 rate of the lowest-ranked horse inside the ticket set vs the best-ranked horse left out of it
     (評価順位で前後1つ), and of rank 6 vs rank 7 of the mark order (role edge).
Outcome = backfill result order first, else <KEY>.result.json.  Nothing here is read back by engine / roles / tickets /
KRS / MEC / 60-point cap / capital / promotion.  Read-out: a whole-field improvement without a lift in these rows is
not promotion evidence (注記のみ).
"""
from __future__ import annotations

import json
from datetime import date, timedelta
from itertools import permutations
from pathlib import Path

from runtime.local_autopilot.calibration import DATE_RE, KEY_RE, _days_upto, _int, _j, wilson
from runtime.local_autopilot.ticket_tree import ORDERED, parse

PROFILE = 'KM-LOCAL-B7-ROLE-AE-v1.0-20261204'
ROLE_OF = {'1着候補': 'W', '2着候補': 'P2', '3着候補': 'P3', '×': 'X'}
ROLES = ('W', 'P2', 'P3', 'X')
NOTE = '全体の指標（logloss 等）だけが良くなっても、買った域（W/P2/P3・券面）の A/E と的中/見積もり比が伴わなければ昇格の根拠にしない'


def _norm(ranking):
    p = {x['no']: float(x['p_win']) for x in ranking if x.get('no') is not None and x.get('p_win') is not None}
    s = sum(p.values())
    return {k: v / s for k, v in p.items()} if s > 0 else {}


def p_seq(p, seq):
    """Harville probability that `seq` are 1st, 2nd, ... in that order."""
    out, left = 1.0, 1.0
    for h in seq:
        if h not in p or left <= 1e-12:
            return 0.0
        out *= p[h] / left
        left -= p[h]
    return out


def p_in_top(p, horses, k):
    """P(all of `horses` finish in the first k), any order (Harville)."""
    horses = tuple(horses)
    others = [h for h in p if h not in horses]
    tot = 0.0
    extra = k - len(horses)
    if extra < 0:
        return 0.0
    fillers = [()] if extra == 0 else [c for c in permutations(others, extra)]
    for f in fillers:
        for seq in permutations(horses + f):
            tot += p_seq(p, seq)
    if extra:          # each unordered filler set was counted once per filler permutation
        fact = 1
        for i in range(2, extra + 1):
            fact *= i
        tot /= fact
    return tot


def combo_prob(kind, combo, p):
    c = tuple(combo)
    if kind == '単勝':
        return p.get(c[0], 0.0)
    if kind == '複勝':
        return p_in_top(p, c, 3)
    if kind == 'ワイド':
        return p_in_top(p, c, 3)
    if kind == '馬連':
        return p_in_top(p, c, 2)
    if kind == '三連複':
        return p_in_top(p, c, 3)
    if kind in ORDERED:
        return p_seq(p, c)
    return None


def combo_hit(kind, combo, order):
    c, top = tuple(combo), [o for o in order[:3]]
    if kind == '単勝':
        return order[:1] == [c[0]]
    if kind in ('複勝', 'ワイド', '三連複'):
        return set(c) <= set(top)
    if kind == '馬連':
        return set(c) == set(order[:2])
    if kind in ORDERED:
        return list(c) == order[:len(c)]
    return None


def race_rows(pred, order):
    """(runner rows, ticket rows, boundary dict) for one race; input untouched."""
    rk = [x for x in (pred.get('ranking') or []) if x.get('no') is not None]
    p = _norm(rk)
    imp = {x['no']: 1 / x['win'] for x in rk if x.get('win')}
    tot = sum(imp.values())
    top3 = set(order[:3])
    runners = []
    for i, x in enumerate(rk):
        pm = x.get('p_market') if x.get('p_market') is not None else (imp[x['no']] / tot if x['no'] in imp and tot else None)
        runners.append({'no': x['no'], 'rank': i + 1, 'role': ROLE_OF.get(x.get('role'), 'X'), 'p_win': x.get('p_win'),
                        'p_market': pm, 'p_top3': p_in_top(p, (x['no'],), 3) if x['no'] in p else None,
                        'won': bool(order) and order[0] == x['no'], 'top3': x['no'] in top3})
    tickets, inset = [], set()
    for t in pred.get('tickets') or []:
        kind = t.get('k')
        try:
            combos = parse(kind, t.get('b', ''))
        except (TypeError, ValueError):
            continue
        for c in combos:
            inset.update(c)
            pr = combo_prob(kind, c, p) if p else None
            hit = combo_hit(kind, c, order)
            if pr is None or hit is None:
                continue
            tickets.append({'kind': kind, 'combo': list(c), 'p': pr, 'hit': hit})
    ranks = [r for r in runners]
    b = {}
    ins = [r for r in ranks if r['no'] in inset]
    outs = [r for r in ranks if r['no'] not in inset]
    if ins and outs:
        b['ticket_in_last'] = ins[-1]['top3']
        b['ticket_out_first'] = outs[0]['top3']
    if len(ranks) >= 7:
        b['rank6'] = ranks[5]['top3']
        b['rank7'] = ranks[6]['top3']
    return runners, tickets, b


def day_rows(day_dir, backfill_root=None):
    dd = Path(day_dir)
    bdir = (Path(backfill_root) if backfill_root else dd.parent / 'backfill' / 'results') / dd.name
    out = []
    for f in sorted(dd.glob('*.json')):
        key = f.name[:-5]
        if not KEY_RE.match(key):
            continue
        pred = (_j(f) or {}).get('prediction') or {}
        if not pred.get('ranking'):
            continue
        bf = ((_j(bdir / f'{key}.json') or {}).get('result')) or {}
        res = _j(dd / f'{key}.result.json') or {}
        order = [_int(o) for o in (bf.get('order') or res.get('order') or [])]
        order = [o for o in order if o is not None]
        if len(order) < 3:
            continue
        r, t, b = race_rows(pred, order)
        out.append({'race': f'{dd.name}/{key}', 'runners': r, 'tickets': t, 'boundary': b})
    return out


def _role_stats(rs):
    n = len(rs)
    if not n:
        return {'n': 0}
    w = sum(r['won'] for r in rs)
    t3 = sum(r['top3'] for r in rs)
    pm = [r for r in rs if r['p_market'] is not None]
    pw = [r for r in rs if r['p_win'] is not None]
    pt = [r for r in rs if r['p_top3'] is not None]
    spm, spw, spt = (sum(r['p_market'] for r in pm), sum(r['p_win'] for r in pw), sum(r['p_top3'] for r in pt))
    return {'n': n, 'wins': w, 'top3': t3, 'top3_rate': round(t3 / n, 4), 'top3_ci95': wilson(t3, n),
            'ae_market': round(sum(r['won'] for r in pm) / spm, 3) if spm else None,
            'ae_p_win': round(sum(r['won'] for r in pw) / spw, 3) if spw else None,
            'ae_top3_harville': round(sum(r['top3'] for r in pt) / spt, 3) if spt else None}


def _ticket_stats(ts):
    if not ts:
        return {'n': 0}
    hits = sum(t['hit'] for t in ts)
    exp = sum(t['p'] for t in ts)
    return {'n': len(ts), 'hits': hits, 'hit_rate': round(hits / len(ts), 4), 'expected_hits': round(exp, 3),
            'hits_over_harville': round(hits / exp, 3) if exp > 0 else None}


def _bin(vals):
    v = [x for x in vals if x is not None]
    return {'n': len(v), 'top3': sum(v), 'rate': round(sum(v) / len(v), 4) if v else None, 'ci95': wilson(sum(v), len(v))}


def summarize(races, scope):
    run = [r for x in races for r in x['runners']]
    tk = [t for x in races for t in x['tickets']]
    kinds = sorted({t['kind'] for t in tk})
    bd = lambda k: _bin([x['boundary'].get(k) for x in races if k in x['boundary']])
    return {'profile': PROFILE, 'scope': scope, 'races': len(races),
            'by_role': {r: _role_stats([u for u in run if u['role'] == r]) for r in ROLES},
            'bought_region': _role_stats([u for u in run if u['role'] in ('W', 'P2', 'P3')]),
            'tickets_all': _ticket_stats(tk), 'tickets_by_kind': {k: _ticket_stats([t for t in tk if t['kind'] == k]) for k in kinds},
            'boundary': {'ticket_in_last': bd('ticket_in_last'), 'ticket_out_first': bd('ticket_out_first'),
                         'rank6': bd('rank6'), 'rank7': bd('rank7')},
            'note': NOTE, 'production_effect': 'NONE (evidence only; roles / tickets / KRS / MEC / promotion unchanged)'}


def md(o):
    f = lambda v: '—' if v is None else v
    L = [f"# {o['scope']} 買った域（W/P2/P3・券面）の指標（証拠のみ）", '', f"- 対象 {o['races']}R。注記：{o['note']}。", '',
         '| 役割 | 頭数 | 勝ち | 3着内 | 3着内率（95%） | A/E 市場 | A/E p_win | 3着内 A/E（Harville） |', '|---|---|---|---|---|---|---|---|']
    for k, s in list(o['by_role'].items()) + [('W+P2+P3', o['bought_region'])]:
        if not s.get('n'):
            L.append(f'| {k} | 0 | | | | | | |')
            continue
        ci = '—' if s['top3_ci95'] is None else f"{s['top3_ci95'][0]:.3f}–{s['top3_ci95'][1]:.3f}"
        L.append(f"| {k} | {s['n']} | {s['wins']} | {s['top3']} | {s['top3_rate']:.3f}（{ci}） | {f(s['ae_market'])} | "
                 f"{f(s['ae_p_win'])} | {f(s['ae_top3_harville'])} |")
    L += ['', '## 券面の的中と Harville 見積もり', '', '| 券種 | 組数 | 的中 | 的中率 | 見積もり的中数 | 的中÷見積もり |', '|---|---|---|---|---|---|']
    for k, s in [('全体', o['tickets_all'])] + list(o['tickets_by_kind'].items()):
        if s.get('n'):
            L.append(f"| {k} | {s['n']} | {s['hits']} | {s['hit_rate']:.3f} | {s['expected_hits']} | {f(s['hits_over_harville'])} |")
    L += ['', '## 境界付近の3着内率', '', '| 位置 | R | 3着内 | 率 |', '|---|---|---|---|']
    names = {'ticket_in_last': '券面内の最下位', 'ticket_out_first': '券面外の最上位', 'rank6': '印順6位', 'rank7': '印順7位'}
    for k, s in o['boundary'].items():
        L.append(f"| {names[k]} | {s['n']} | {s['top3']} | {f(s['rate'])} |")
    L += ['', '- 役割・券面・KRS・MEC・60点上限・精算・昇格判定は変えない。']
    return '\n'.join(L) + '\n'


def write_one(day_dir, backfill_root=None):
    dd = Path(day_dir)
    rows = day_rows(dd, backfill_root)
    cum = [r for p in _days_upto(dd.parent, dd.name) for r in (rows if p == dd else day_rows(p, backfill_root))]
    o = {'day': summarize(rows, dd.name), 'cumulative': summarize(cum, f'〜{dd.name} 累計')}
    rv = dd / 'review'
    rv.mkdir(parents=True, exist_ok=True)
    (rv / 'role_ae.json').write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
    (rv / 'role_ae.md').write_text(md(o['day']) + '\n' + md(o['cumulative']))
    return o


def write_daily(day_dir, backfill_root=None):
    dd = Path(day_dir)
    out = [write_one(dd, backfill_root)]
    try:
        prev = dd.parent / (date.fromisoformat(dd.name) - timedelta(days=1)).isoformat()
    except ValueError:
        prev = None
    if prev is not None and prev.is_dir() and DATE_RE.match(prev.name):
        out.append(write_one(prev, backfill_root))
    return out
