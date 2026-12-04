"""B7 n271: does the ◎ value flag (engine.py tan_ev >= 0.10) carry real win edge?  (evidence only)

Drive source: 【リメイク版#1】競馬AI開発 #21 20:14-24:30 (favorite-longshot bias) / #22 22:39, read 2026-11-30.
engine.py decides `value = p_win * win_odds - 1 >= 0.10` for the ◎ with an UNCALIBRATED p_win (B7 n270 found the
p_model half over-confident at the top). Here, per frozen <KEY>.json of a day (◎ = ranking[0], i.e. res['order'][0]):
  tan_ev = stored prediction.tan_ev, else recomputed from the frozen p_win and win odds (same formula);
  value  = tan_ev >= 0.10 (None when the ◎ had no odds at the freeze -> group NO_ODDS);
  p_market = 1/odds normalised over the runners with odds at the freeze (same as engine.py / calibration.py).
Outcome = winner and the official WIN payout (backfill results first, else result.json payouts; never estimated).
Groups: value True / False, and each crossed with p_win band and frozen-odds band. Per group:
  n, wins, A/E_market = wins / sum(p_market), A/E_model = wins / sum(p_win), Wilson 95 % of the win rate,
  win PFS = sum(official payout) / (100 x races with a known payout) for a flat 100-yen ◎ win bet (paper, not bought).
Read-out rule (not applied anywhere): if value=True shows no A/E_market lift over value=False, whether to drop the
value split from the quadrant is an OWNER_DECISION.  Nothing here is read back by engine / quad / tickets / KRS / MEC /
60-point cap / capital / promotion.
"""
from __future__ import annotations

import json
from datetime import date, timedelta
from pathlib import Path

from runtime.local_autopilot.calibration import DATE_RE, KEY_RE, _days_upto, _int, _j, wilson

PROFILE = 'KM-LOCAL-B7-VALUE-AE-v1.0-20261204'
VALUE_EV = 0.10                      # engine.py
PWIN_BANDS = ((0.0, 0.10), (0.10, 0.20), (0.20, 0.35), (0.35, 1.01))
ODDS_BANDS = ((1.0, 2.0), (2.0, 4.0), (4.0, 8.0), (8.0, 15.0), (15.0, 1e9))


def _band(v, bands):
    if v is None:
        return 'NA'
    for lo, hi in bands:
        if lo <= v < hi:
            return f'{lo:g}-{hi:g}' if hi < 1e8 else f'{lo:g}+'
    return 'NA'


def honmei(pred):
    """(no, p_win, odds, p_market, tan_ev, value) of the frozen ◎; None when there is no ranking. Input untouched."""
    rk = pred.get('ranking') or []
    if not rk or rk[0].get('no') is None:
        return None
    h = rk[0]
    imp = {x.get('no'): 1 / x['win'] for x in rk if x.get('win')}
    tot = sum(imp.values())
    odds = h.get('win') or None
    pm = h.get('p_market') if h.get('p_market') is not None else (imp[h['no']] / tot if odds and tot else None)
    pw = h.get('p_win')
    ev = pred.get('tan_ev')
    if ev is None and odds and pw is not None:
        ev = pw * odds - 1
    if not odds:
        ev = None
    return {'no': h['no'], 'p_win': pw, 'odds': odds, 'p_market': pm, 'tan_ev': ev,
            'value': None if ev is None else ev >= VALUE_EV}


def day_rows(day_dir, backfill_root=None):
    dd = Path(day_dir)
    bdir = (Path(backfill_root) if backfill_root else dd.parent / 'backfill' / 'results') / dd.name
    rows = []
    for f in sorted(dd.glob('*.json')):
        key = f.name[:-5]
        if not KEY_RE.match(key):
            continue
        h = honmei(((_j(f) or {}).get('prediction')) or {})
        if h is None:
            continue
        bf = ((_j(bdir / f'{key}.json') or {}).get('result')) or {}
        res = _j(dd / f'{key}.result.json') or {}
        order = bf.get('order') or res.get('order') or []
        if not order:
            continue
        won = _int(order[0]) == h['no']
        win_pay = ((bf.get('payouts') or {}).get('WIN')) or ((res.get('payouts') or {}).get('WIN')) or {}
        pay = None
        if win_pay:
            pay = _int(win_pay.get(str(h['no']))) if won else 0   # missing winner payout stays None
        elif not won:
            pay = 0                   # a loser pays 0 even without the payout table
        rows.append({'race': f'{dd.name}/{key}', 'venue': key[:3], **h, 'won': won, 'payout': pay,
                     'value_group': 'NO_ODDS' if h['value'] is None else ('VALUE' if h['value'] else 'NOT_VALUE'),
                     'pwin_band': _band(h['p_win'], PWIN_BANDS), 'odds_band': _band(h['odds'], ODDS_BANDS)})
    return rows


def group_stats(rows):
    n = len(rows)
    if not n:
        return {'n': 0}
    k = sum(r['won'] for r in rows)
    pm = [r['p_market'] for r in rows if r['p_market'] is not None]
    pw = [r['p_win'] for r in rows if r['p_win'] is not None]
    km = sum(r['won'] for r in rows if r['p_market'] is not None)
    paid = [r['payout'] for r in rows if r['payout'] is not None]
    return {'n': n, 'wins': k, 'rate': round(k / n, 4), 'ci95': wilson(k, n),
            'ae_market': round(km / sum(pm), 3) if pm and sum(pm) else None,
            'ae_model': round(sum(r['won'] for r in rows if r['p_win'] is not None) / sum(pw), 3) if pw and sum(pw) else None,
            'mean_p_market': round(sum(pm) / len(pm), 4) if pm else None,
            'mean_p_win': round(sum(pw) / len(pw), 4) if pw else None,
            'pfs_win': round(sum(paid) / (100 * len(paid)), 3) if paid else None, 'pfs_n': len(paid)}


def summarize(rows, scope):
    def by(*keys):
        g = {}
        for r in rows:
            g.setdefault('/'.join(str(r[k]) for k in keys), []).append(r)
        return {k: group_stats(v) for k, v in sorted(g.items())}
    vg = by('value_group')
    lift = None
    if vg.get('VALUE', {}).get('ae_market') is not None and vg.get('NOT_VALUE', {}).get('ae_market') is not None:
        lift = round(vg['VALUE']['ae_market'] - vg['NOT_VALUE']['ae_market'], 3)
    return {'profile': PROFILE, 'scope': scope, 'races': len(rows), 'all': group_stats(rows), 'by_value': vg,
            'by_value_pwin': by('value_group', 'pwin_band'), 'by_value_odds': by('value_group', 'odds_band'),
            'ae_market_lift_value_minus_not': lift,
            'readout': 'VALUE の A/E_market が NOT_VALUE を上回らない状態が続くなら、value 判定（quad の分け方）を外すかは Owner 判断',
            'production_effect': 'NONE (evidence only; value / quad / tickets / KRS / MEC unchanged)'}


def md(o):
    def row(name, s):
        if not s.get('n'):
            return f'| {name} | 0 | | | | | | |'
        ci = '—' if s['ci95'] is None else f"{s['ci95'][0]:.3f}–{s['ci95'][1]:.3f}"
        f = lambda v: '—' if v is None else v
        return (f"| {name} | {s['n']} | {s['wins']} | {s['rate']:.3f}（{ci}） | {f(s['mean_p_market'])} | "
                f"{f(s['ae_market'])} | {f(s['ae_model'])} | {f(s['pfs_win'])} |")
    hdr = ['| 区分 | R | ◎勝ち | 勝率（95%） | 平均 p_market | A/E 市場 | A/E p_win | 単勝 PFS |', '|---|---|---|---|---|---|---|---|']
    L = [f"# {o['scope']} ◎の value 判定（tan_ev≥{VALUE_EV}）の実績（証拠のみ）", '',
         f"- 対象 {o['races']}R。A/E 市場＝実勝数÷p_market 合計（1.0 なら市場どおり）。単勝 PFS は◎単勝100円の紙上計算（公式払戻のみ）。",
         f"- VALUE − NOT_VALUE の A/E 市場差：{o['ae_market_lift_value_minus_not']}", '', *hdr, row('全体', o['all'])]
    L += [row(k, v) for k, v in o['by_value'].items()]
    L += ['', '## p_win 帯別', '', *hdr] + [row(k, v) for k, v in o['by_value_pwin'].items()]
    L += ['', '## オッズ帯別（凍結時の単勝）', '', *hdr] + [row(k, v) for k, v in o['by_value_odds'].items()]
    L += ['', f"- 読み方：{o['readout']}。", '- value 判定・quad・券面・KRS・MEC・60点上限・精算・昇格判定は変えない。']
    return '\n'.join(L) + '\n'


def write_one(day_dir, backfill_root=None):
    dd = Path(day_dir)
    rows = day_rows(dd, backfill_root)
    cum = [r for p in _days_upto(dd.parent, dd.name) for r in (rows if p == dd else day_rows(p, backfill_root))]
    o = {'day': summarize(rows, dd.name), 'cumulative': summarize(cum, f'〜{dd.name} 累計')}
    rv = dd / 'review'
    rv.mkdir(parents=True, exist_ok=True)
    (rv / 'value_ae.json').write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
    (rv / 'value_ae.md').write_text(md(o['day']) + '\n' + md(o['cumulative']))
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
