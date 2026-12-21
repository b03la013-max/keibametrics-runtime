"""Frozen odds vs closing (確定) odds ledger (B5 監査・記録の基盤; Drive 精読 n262, YouTube #8/#23/#30/#34
「確定オッズで検証すると回収率が下がる（単勝131%→約120%、動画内の主張・未検証）」).

Evidence only: the production indices, ranking, KRS, MEC, the 60-point cap, the tickets, the PAPER settlement,
forward_oos and auto_promote are untouched; nothing here is read back by them.

For each settled formal race it joins
  - the frozen prediction (<day>/<KEY>.json: prediction.ranking with each runner's win odds at the freeze, in the
    order W, P2, P3, ...),
  - the overnight backfill copy of the official result page (backfill/results/<day>/<KEY>.json: rows[].rank = the
    closing popularity, rows[].order = the finish), and
  - the settlement (<KEY>.result.json: order, payouts.WIN = the closing win dividend of the winner).
Per runner: frozen odds and frozen popularity (rank of the frozen odds among the ranked runners), closing popularity,
popularity shift (frozen − closing; positive = backed after the freeze), finish, in-3.
Per winner: closing odds (WIN dividend / 100) / frozen odds; SHORTENED_25 when ≤ 0.75.
Only the winner's closing odds are on the result page, so for the other runners the popularity shift is the proxy
(no closing odds are guessed). The W win return is shown both at the frozen odds and at the real dividend, which is
the check the video asks for. Missing inputs stay UNKNOWN.
"""
from __future__ import annotations

import json
import re
import math
import sys
from datetime import date, timedelta
from pathlib import Path

PROFILE = 'KM-LOCAL-ODDS-DRIFT-v1.0-20261202'
KEY_RE = re.compile(r'^[A-Z]{3}_\d{2}$')
ROLES = ('W', 'P2', 'P3')
BANDS = ((1, 1, '1'), (2, 3, '2-3'), (4, 6, '4-6'), (7, 99, '7+'))
SHIFT_UP, SHIFT_DOWN = 2, -2


def _j(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def _int(v):
    s = str(v if v is not None else '').strip()
    return int(s) if s.isdigit() else None


def band(pop):
    if pop is None:
        return None
    for lo, hi, lab in BANDS:
        if lo <= pop <= hi:
            return lab
    return None


def _pop_rank(odds):
    """{no: odds} -> {no: popularity}; ties share the better rank."""
    vals = sorted(v for v in odds.values() if v is not None)
    return {n: (1 + sum(1 for x in vals if x < v)) if v is not None else None for n, v in odds.items()}


def race_drift(pred, result, bf):
    """-> dict (no I/O)."""
    if not isinstance(pred, dict) or not isinstance(result, dict) or not isinstance(bf, dict):
        return {'status': 'UNKNOWN'}
    ranking = [r for r in ((pred.get('prediction') or {}).get('ranking') or []) if isinstance(r, dict)]
    rows = [r for r in (bf.get('rows') or []) if isinstance(r, dict)]
    if not ranking or not rows:
        return {'status': 'UNKNOWN'}
    frozen = {}
    for r in ranking:
        n = _int(r.get('no'))
        w = r.get('win')
        if n is not None:
            frozen[n] = float(w) if type(w) in (int, float) and 0 < w <= sys.float_info.max / 100.0 and math.isfinite(w) else None
    fpop = _pop_rank(frozen)
    cpop = {_int(r.get('number')): _int(r.get('rank')) for r in rows}
    order = [int(x) for x in (result.get('order') or []) if str(x).isdigit()]
    fin = {h: i + 1 for i, h in enumerate(order)}
    roles = {}
    for i, r in enumerate(ranking[:3]):
        n = _int(r.get('no'))
        if n is not None:
            roles[n] = ROLES[i]
    horses = []
    for r in ranking:
        n = _int(r.get('no'))
        if n is None:
            continue
        fp, cp = fpop.get(n), cpop.get(n)
        horses.append({'no': n, 'role': roles.get(n, 'OTHER'), 'frozen_odds': frozen.get(n), 'frozen_pop': fp,
                       'close_pop': cp, 'pop_shift': (fp - cp) if fp is not None and cp is not None else None,
                       'finish': fin.get(n), 'in3': (fin.get(n) or 99) <= 3 if order else None})
    win = ((result.get('payouts') or {}).get('WIN') or {})
    winner = None
    if order and len(win) == 1:
        (k, pay), = win.items()
        wn = _int(k)
        fo = frozen.get(wn)
        if wn is not None and isinstance(pay, (int, float)):
            co = pay / 100.0
            ratio = round(co / fo, 4) if fo else None
            winner = {'no': wn, 'role': roles.get(wn, 'OTHER'), 'frozen_odds': fo, 'close_odds': co, 'ratio': ratio,
                      'shortened_25': ratio is not None and ratio <= 0.75}
    w_no = next((h for h, r in roles.items() if r == 'W'), None)
    w_ret = None
    if w_no is not None and order:
        fo = frozen.get(w_no)
        # n421 (#819 follow-up): every valid WIN dividend counts on the close side (a dead heat pays each
        # winner); an empty/invalid WIN table stays unknown instead of a 0 return, and with a dead heat
        # the frozen side is unknown (the single-winner price at the freeze does not apply).
        paid = {}
        for k, pay in win.items():
            kn = _int(k)
            if kn is not None and type(pay) in (int, float) and math.isfinite(pay) and pay > 0:
                paid[kn] = pay
        if not paid:
            w_ret = {'no': w_no, 'hit': None, 'frozen_odds': fo, 'return_at_frozen': None,
                     'return_at_close': None, 'dead_heat': None}
        else:
            hit = w_no in paid
            dead = len(paid) > 1
            if not hit:
                rf = 0 if fo is not None else None
            else:
                rf = None if (fo is None or dead) else round(100 * fo)
            w_ret = {'no': w_no, 'hit': hit, 'frozen_odds': fo, 'return_at_frozen': rf,
                     'return_at_close': round(paid[w_no]) if hit else 0, 'dead_heat': dead}
    return {'status': 'OK', 'horses': horses, 'winner': winner, 'w_win': w_ret}


def _rate(xs):
    xs = [x for x in xs if x is not None]
    return round(sum(1 for x in xs if x) / len(xs), 4) if xs else None


def _mean(xs):
    xs = [x for x in xs if x is not None]
    return round(sum(xs) / len(xs), 4) if xs else None


def summarize(races):
    ok = [r for r in races if r.get('status') == 'OK']
    hs = [h for r in ok for h in r['horses']]
    by_role = {}
    for role in ROLES + ('OTHER',):
        g = [h for h in hs if h['role'] == role]
        by_role[role] = {'n': len(g), 'pop_shift_mean': _mean([h['pop_shift'] for h in g]),
                         'backed_rate': _rate([h['pop_shift'] >= SHIFT_UP if h['pop_shift'] is not None else None for h in g]),
                         'drifted_rate': _rate([h['pop_shift'] <= SHIFT_DOWN if h['pop_shift'] is not None else None for h in g]),
                         'in3_rate': _rate([h['in3'] for h in g])}
    moves = {}
    for h in hs:
        a, b = band(h['frozen_pop']), band(h['close_pop'])
        if a and b:
            moves.setdefault(a, {}).setdefault(b, 0)
            moves[a][b] += 1
    shift = {}
    for lab, cond in (('backed(+2以上)', lambda s: s >= SHIFT_UP), ('stable', lambda s: SHIFT_DOWN < s < SHIFT_UP),
                      ('drifted(-2以下)', lambda s: s <= SHIFT_DOWN)):
        g = [h for h in hs if h['pop_shift'] is not None and cond(h['pop_shift'])]
        shift[lab] = {'n': len(g), 'in3_rate': _rate([h['in3'] for h in g])}
    wins = [r['winner'] for r in ok if r.get('winner') and r['winner'].get('ratio') is not None]
    ww = [r['w_win'] for r in ok if r.get('w_win')]
    n_w = len(ww)
    paired = [x for x in ww if x.get('frozen_odds') is not None and x.get('return_at_frozen') is not None
              and x.get('return_at_close') is not None]
    n_p = len(paired)
    rf = sum(x['return_at_frozen'] for x in paired)
    cp = sum(x['return_at_close'] for x in paired)
    known = [x for x in ww if x.get('return_at_close') is not None]
    rc = sum(x['return_at_close'] for x in known)
    return {'races': len(races), 'compared': len(ok), 'unknown': len(races) - len(ok), 'runners': len(hs),
            'by_role': by_role, 'band_moves': moves, 'shift_groups': shift,
            'winners': {'n': len(wins), 'ratio_mean': _mean([w['ratio'] for w in wins]),
                        'shortened_25_rate': _rate([w['shortened_25'] for w in wins]),
                        'lengthened_rate': _rate([w['ratio'] > 1.0 for w in wins])},
            'w_win': {'bets': n_w, 'hits': sum(1 for x in ww if x['hit']),
                      'close_unknown_n': n_w - len(known),
                      'dead_heat_n': sum(1 for x in ww if x.get('dead_heat')),
                      'return_rate_at_frozen': round(rf / (100 * n_w), 4) if n_w and n_p == n_w else None,
                      'paired_n': n_p, 'missing_price_n': n_w - n_p,
                      'paired_frozen': round(rf / (100 * n_p), 4) if n_p else None,
                      'paired_close': round(cp / (100 * n_p), 4) if n_p else None,
                      'return_rate_at_close': round(rc / (100 * n_w), 4) if n_w and len(known) == n_w else None}}


def day(day_dir, backfill_root=None):
    dd = Path(day_dir)
    bdir = (Path(backfill_root) if backfill_root else dd.parent / 'backfill' / 'results') / dd.name
    races = []
    for f in sorted(dd.glob('*.result.json')):
        key = f.name.split('.')[0]
        if not KEY_RE.match(key):
            continue
        res = _j(f)
        if not isinstance(res, dict) or not res.get('order'):
            continue
        e = race_drift(_j(dd / f'{key}.json'), res, _j(bdir / f'{key}.json'))
        e['race'] = key
        races.append(e)
    return dict({'profile': PROFILE, 'day': dd.name, 'production_effect': 'NONE (evidence only)'},
                **summarize(races), detail=races)


def md(o):
    f = lambda v: '—' if v is None else v
    w = o['w_win']
    L = [f"# {o['day']} 凍結時オッズと確定オッズ（証拠のみ）", '',
         f"- 精算済み {o['races']}R、照合 {o['compared']}R（結果ページ未取得 {o['unknown']}R）、出走 {o['runners']}頭。",
         f"- PAPER 予想の首位（W。正式版の W とは別工程）の単勝 {w['bets']}R・的中 {w['hits']}：凍結時オッズで回収 {f(w['return_rate_at_frozen'])}、"
         f"確定配当で回収 {f(w['return_rate_at_close'])}（PAPER 精算・券面・昇格判定は変えない）。",
         f"- 同一標本 {w['paired_n']}R、凍結時価格欠測 {w['missing_price_n']}R、"
         f"確定配当不明 {w.get('close_unknown_n', 0)}R、1着同着 {w.get('dead_heat_n', 0)}R。"
         f"価格ありの仮想回収 {f(w['paired_frozen'])}、同じ対象の確定配当 {f(w['paired_close'])}。",
         f"- 勝ち馬 {o['winners']['n']}頭：確定÷凍結 平均 {f(o['winners']['ratio_mean'])}、25%以上縮んだ割合 "
         f"{f(o['winners']['shortened_25_rate'])}、伸びた割合 {f(o['winners']['lengthened_rate'])}。",
         '- 勝ち馬以外の確定オッズは結果ページに無いので、人気順の変化（凍結時の人気−確定人気、+は凍結後に売れた）で見る。', '',
         '| 役割 | 頭 | 人気変化平均 | +2以上売れた | -2以下売れなかった | 3着内率 |', '|---|---|---|---|---|---|']
    for role, a in o['by_role'].items():
        L.append(f"| {role} | {a['n']} | {f(a['pop_shift_mean'])} | {f(a['backed_rate'])} | {f(a['drifted_rate'])} | {f(a['in3_rate'])} |")
    L += ['', '| 人気の動き | 頭 | 3着内率 |', '|---|---|---|']
    for lab, a in o['shift_groups'].items():
        L.append(f"| {lab} | {a['n']} | {f(a['in3_rate'])} |")
    if o['band_moves']:
        labs = [b[2] for b in BANDS]
        L += ['', '| 凍結時人気帯＼確定人気帯 | ' + ' | '.join(labs) + ' |', '|---|' + '---|' * len(labs)]
        for a in labs:
            row = o['band_moves'].get(a, {})
            L.append(f"| {a} | " + ' | '.join(str(row.get(b, 0)) for b in labs) + ' |')
    return '\n'.join(L) + '\n'


def write_one(day_dir, backfill_root=None):
    o = day(day_dir, backfill_root)
    rv = Path(day_dir) / 'review'
    rv.mkdir(parents=True, exist_ok=True)
    (rv / 'odds_drift.json').write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
    (rv / 'odds_drift.md').write_text(md(o))
    return o


def write_daily(day_dir, backfill_root=None):
    """Today (usually UNKNOWN: the backfill copy arrives after midnight) and the previous day."""
    dd = Path(day_dir)
    out = [write_one(dd, backfill_root)]
    try:
        prev = dd.parent / (date.fromisoformat(dd.name) - timedelta(days=1)).isoformat()
    except ValueError:
        prev = None
    if prev is not None and prev.is_dir():
        out.append(write_one(prev, backfill_root))
    return out


def period(root, backfill_root=None):
    root = Path(root)
    races = []
    for d in sorted(p for p in root.iterdir() if re.match(r'^\d{4}-\d{2}-\d{2}$', p.name)):
        races += day(d, backfill_root)['detail']
    return dict({'profile': PROFILE, 'production_effect': 'NONE (evidence only)'}, **summarize(races))


if __name__ == '__main__':
    import sys
    print(json.dumps(period(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None), ensure_ascii=False, indent=1))
