"""B7 n270: reliability of p_model / p_market / p_win on the frozen PAPER predictions (evidence only).

Drive source: 【リメイク版#1】競馬AI開発 #21 (04:05-15:55 キャリブレーション・プロット) / #22, read 2026-11-30.
engine.py mixes p_win = 0.5 * p_model + 0.5 * p_market (both uncalibrated); until 2026-12-03 the frozen ranking kept only
p_win and the win odds. Here, per horse of every frozen <KEY>.json:
  p_market = 1/odds normalised over the runners that had odds at the freeze (same as engine.py),
  p_model  = stored value when present (run.py saves it from 2026-12-03), otherwise DERIVED = 2 * p_win - p_market
             (exact inverse of the mix; horses without odds at the freeze keep p_model = p_win as engine.py does).
Outcome = winner (result.json order[0], else backfill results). For each of the three probabilities:
quantile 10 bins (equal count, sorted by the prediction) with mean prediction, wins, n, observed rate and Wilson 95 %,
Brier (per horse, binary), winner log loss (one-of-N), ECE. Eligibility per venue x distance band follows
較正・検証運用条項 第12条 (>= 100 runners and >= 20 target events): below it the stratum stays UNCALIBRATED and
no EV / Kelly is computed.

Nothing here is read back by engine / tickets / KRS / MEC / 60-point cap / capital / promotion.
"""
from __future__ import annotations

import json
import math
import re
from datetime import date, timedelta
from pathlib import Path

PROFILE = 'KM-LOCAL-B7-CALIBRATION-RELIABILITY-v1.0-20261203'
KEY_RE = re.compile(r'^[A-Z]{3}_\d{2}$')
DATE_RE = re.compile(r'^\d{4}-\d{2}-\d{2}$')
BINS = 10
MIN_N, MIN_EVENTS = 100, 20          # 較正・検証運用条項 第12条
EPS = 1e-6
KINDS = ('p_model', 'p_market', 'p_win')


def _j(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def _int(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return None


def dist_band(d):
    d = _int(d)
    if d is None:
        return 'UNKNOWN'
    return 'S' if d <= 1200 else 'M' if d <= 1600 else 'L'


def wilson(k, n, z=1.96):
    if not n:
        return None
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return [round(max(0.0, c - h), 4), round(min(1.0, c + h), 4)]


def race_probs(ranking):
    """[(no, p_model, p_market, p_win, source)] from a frozen ranking; never modifies the input."""
    imp = {x.get('no'): 1 / x['win'] for x in ranking if x.get('win')}
    tot = sum(imp.values())
    out = []
    for x in ranking:
        pw = x.get('p_win')
        if pw is None or x.get('no') is None:
            continue
        pm = imp[x['no']] / tot if (x['no'] in imp and tot) else None
        if x.get('p_model') is not None:
            a, src = x['p_model'], 'STORED'
        elif pm is not None:
            a, src = max(0.0, 2 * pw - pm), 'DERIVED'
        else:
            a, src = pw, 'NO_MARKET'
        out.append((x['no'], a, x['p_market'] if x.get('p_market') is not None else pm, pw, src))
    return out


def day_rows(day_dir, backfill_root=None):
    dd = Path(day_dir)
    bdir = (Path(backfill_root) if backfill_root else dd.parent / 'backfill' / 'results') / dd.name
    rows = []
    for f in sorted(dd.glob('*.json')):
        key = f.name[:-5]
        if not KEY_RE.match(key):
            continue
        rec = _j(f) or {}
        pred = rec.get('prediction') or {}
        res = _j(dd / f'{key}.result.json') or {}
        order = res.get('order') or ((_j(bdir / f'{key}.json') or {}).get('result') or {}).get('order') or []
        if not order:
            continue
        win = _int(order[0])
        dist = (pred.get('race_cond') or {}).get('distance') or (rec.get('race') or {}).get('distance')
        for no, a, m, w, src in race_probs(pred.get('ranking') or []):
            rows.append({'race': f'{dd.name}/{key}', 'venue': key[:3], 'band': dist_band(dist), 'no': no,
                         'p_model': a, 'p_market': m, 'p_win': w, 'src': src, 'won': no == win})
    return rows


def reliability(rows, kind):
    s = sorted((r for r in rows if r[kind] is not None), key=lambda r: r[kind])
    n = len(s)
    if not n:
        return {'n': 0}
    bins, ece = [], 0.0
    for b in range(BINS):
        part = s[b * n // BINS:(b + 1) * n // BINS]
        if not part:
            continue
        k = sum(r['won'] for r in part)
        mp = sum(r[kind] for r in part) / len(part)
        ece += len(part) / n * abs(mp - k / len(part))
        bins.append({'bin': b + 1, 'n': len(part), 'mean_pred': round(mp, 4), 'wins': k,
                     'rate': round(k / len(part), 4), 'ci95': wilson(k, len(part)),
                     'covered': None if wilson(k, len(part)) is None else wilson(k, len(part))[0] <= mp <= wilson(k, len(part))[1]})
    brier = sum((r[kind] - r['won']) ** 2 for r in s) / n
    races = {}
    for r in s:
        races.setdefault(r['race'], []).append(r)
    ll = [-math.log(max(EPS, w[kind])) for rr in races.values() for w in rr if w['won']]
    return {'n': n, 'wins': sum(r['won'] for r in s), 'races': len(races), 'brier': round(brier, 5),
            'winner_log_loss': round(sum(ll) / len(ll), 4) if ll else None, 'ece': round(ece, 4), 'bins': bins}


def strata(rows):
    g = {}
    for r in rows:
        g.setdefault(f"{r['venue']}/{r['band']}", []).append(r)
    out = {}
    for k, v in sorted(g.items()):
        ev = sum(r['won'] for r in v)
        ok = len(v) >= MIN_N and ev >= MIN_EVENTS
        out[k] = {'n': len(v), 'events': ev, 'status': 'ELIGIBLE' if ok else 'UNCALIBRATED',
                  'brier': {kd: reliability(v, kd).get('brier') for kd in KINDS} if ok else None}
    return out


# OD-LOCAL-PWIN-MIX (Owner 2026-12-07「本番は変えず、混合比を変えた案を事前登録の候補として比べる」):
# profiles/KM_LOCAL_FORWARD_OOS_PREREG_20261208_R20_PWINMIX.json. Fixed weights (nothing fitted, so no leakage):
# p = lam * p_model + (1 - lam) * p_market (p_model alone when the horse had no odds, as engine.py does).
PWIN_MIX_PREREG = 'KM-LOCAL-FORWARD-OOS-PREREG-20261208-R20-PWINMIX'
PWIN_MIX_FIRST_DAY = '2026-12-08'
PWIN_MIX_BASE = 'MIX50'
PWIN_MIX_ARMS = {'MIX50': 0.5, 'MIX25': 0.25, 'MIX10': 0.1, 'MKT': 0.0}
PWIN_MIX_MIN_RACES, PWIN_MIX_MIN_VENUES, PWIN_MIX_BOOT = 300, 2, 2000


def _mix(a, m, lam):
    return a if m is None else lam * a + (1 - lam) * m


def pwin_mix_forward(rows, first_day=PWIN_MIX_FIRST_DAY):
    """Paired per-race winner log loss and Brier of each fixed mix against MIX50 on races from first_day on."""
    import random
    races = {}
    for r in rows:
        if r['race'][:10] >= first_day and r['p_model'] is not None:
            races.setdefault(r['race'], []).append(r)
    races = {k: v for k, v in races.items() if any(x['won'] for x in v)}
    per = {}
    for k, v in sorted(races.items()):
        per[k] = {}
        for arm, lam in PWIN_MIX_ARMS.items():
            ps = [(_mix(x['p_model'], x['p_market'], lam), x['won']) for x in v]
            ll = -math.log(max(EPS, next(p for p, w in ps if w)))
            br = sum((p - w) ** 2 for p, w in ps)
            per[k][arm] = (ll, br)
    keys = sorted(per)
    venues = sorted({k.split('/')[1][:3] for k in keys})
    out = {'prereg': PWIN_MIX_PREREG, 'first_day': first_day, 'races': len(keys), 'venues': venues,
           'base': PWIN_MIX_BASE, 'arms': {}, 'production_effect': 'NONE (record only; engine.py keeps 0.5)'}
    rnd = random.Random(20261208)
    boots = [[rnd.randrange(len(keys)) for _ in keys] for _ in range(PWIN_MIX_BOOT)] if keys else []
    for arm in PWIN_MIX_ARMS:
        if not keys:
            out['arms'][arm] = {'races': 0}
            continue
        d_ll = [per[k][arm][0] - per[k][PWIN_MIX_BASE][0] for k in keys]
        d_br = [per[k][arm][1] - per[k][PWIN_MIX_BASE][1] for k in keys]
        bm = sorted(sum(d_ll[i] for i in b) / len(b) for b in boots)
        lo, hi = bm[int(0.025 * len(bm))], bm[int(0.975 * len(bm)) - 1]
        by_v = {v: round(sum(d for k, d in zip(keys, d_ll) if k.split('/')[1][:3] == v) /
                         max(1, sum(1 for k in keys if k.split('/')[1][:3] == v)), 4) for v in venues}
        a = {'races': len(keys), 'winner_log_loss': round(sum(per[k][arm][0] for k in keys) / len(keys), 4),
             'brier_per_race': round(sum(per[k][arm][1] for k in keys) / len(keys), 5),
             'd_log_loss_vs_base': round(sum(d_ll) / len(keys), 4), 'd_log_loss_ci95': [round(lo, 4), round(hi, 4)],
             'd_brier_vs_base': round(sum(d_br) / len(keys), 5), 'd_log_loss_by_venue': by_v}
        if arm != PWIN_MIX_BASE:
            ok = (len(keys) >= PWIN_MIX_MIN_RACES and len(venues) >= PWIN_MIX_MIN_VENUES and hi < 0
                  and a['d_brier_vs_base'] <= 0 and sum(1 for x in by_v.values() if x < 0) >= PWIN_MIX_MIN_VENUES)
            a['status'] = ('ELIGIBLE_REPORT_TO_OWNER' if ok else
                           'EVALUATING' if len(keys) < PWIN_MIX_MIN_RACES else 'NOT_BETTER')
        out['arms'][arm] = a
    return out


def summarize(rows, scope):
    src = {}
    for r in rows:
        src[r['src']] = src.get(r['src'], 0) + 1
    return {'profile': PROFILE, 'scope': scope, 'runners': len(rows), 'races': len({r['race'] for r in rows}),
            'p_model_source': src, 'reliability': {k: reliability(rows, k) for k in KINDS},
            'strata': strata(rows), 'thresholds': {'min_runners': MIN_N, 'min_events': MIN_EVENTS},
            'pwin_mix_forward': pwin_mix_forward(rows),
            'production_effect': 'NONE (evidence only; mix weights, EV, tickets unchanged)'}


def md(o):
    L = [f"# {o['scope']} 確率の較正（p_model / p_market / p_win、証拠のみ）", '',
         f"- 対象 {o['races']}R・{o['runners']}頭。p_model の出所 {o['p_model_source']}"
         '（DERIVED は p_win=0.5×p_model+0.5×p_market の逆算）。', '',
         '| 確率 | 頭数 | 勝ち | Brier | 勝ち馬 logloss | ECE |', '|---|---|---|---|---|---|']
    for k in KINDS:
        r = o['reliability'][k]
        if r.get('n'):
            L.append(f"| {k} | {r['n']} | {r['wins']} | {r['brier']} | {r['winner_log_loss']} | {r['ece']} |")
    for k in KINDS:
        r = o['reliability'][k]
        if not r.get('n'):
            continue
        L += ['', f"## {k}（10分位）", '', '| ビン | 件数 | 予測平均 | 勝ち | 実勝率 | 95%区間 | 区間内 |', '|---|---|---|---|---|---|---|']
        for b in r['bins']:
            ci = '—' if b['ci95'] is None else f"{b['ci95'][0]:.3f}–{b['ci95'][1]:.3f}"
            L.append(f"| {b['bin']} | {b['n']} | {b['mean_pred']:.3f} | {b['wins']} | {b['rate']:.3f} | {ci} | "
                     f"{'○' if b['covered'] else '×'} |")
    el = [k for k, v in o['strata'].items() if v['status'] == 'ELIGIBLE']
    L += ['', f"- 第12条（{MIN_N}頭以上・勝ち{MIN_EVENTS}件以上）を満たす場×距離帯：{len(el)}/{len(o['strata'])}"
          f"（{', '.join(el) if el else 'なし'}）。満たさない層は UNCALIBRATED のまま（EV・Kelly は出さない）。",
          '- 混合の重み・value 判定・券面・KRS・MEC・60点上限・精算・昇格判定は変えない。']
    f = o.get('pwin_mix_forward') or {}
    if f:
        L += ['', f"## p_win 混合比の前向き比較（事前登録 {f['prereg']}、{f['first_day']} から・記録のみ）", '',
              f"- 対象 {f['races']}R・{len(f['venues'])}場。基準 {f['base']}（本番の 0.5）。"
              f"判定：{PWIN_MIX_MIN_RACES}R 以上・{PWIN_MIX_MIN_VENUES}場以上で logloss 差の95%区間上限 < 0・Brier 悪化なし"
              f"・{PWIN_MIX_MIN_VENUES}場以上で改善 → 上濵さんに報告（本番は変えない）。", '',
              '| 案 | λ(p_model) | R | 勝ち馬 logloss | 差（基準比） | 95%区間 | Brier差 | 状態 |', '|---|---|---|---|---|---|---|---|']
        for arm, lam in PWIN_MIX_ARMS.items():
            a = f['arms'].get(arm) or {}
            if not a.get('races'):
                L.append(f'| {arm} | {lam} | 0 | — | — | — | — | 記録待ち |')
                continue
            L.append(f"| {arm} | {lam} | {a['races']} | {a['winner_log_loss']} | {a['d_log_loss_vs_base']} | "
                     f"{a['d_log_loss_ci95'][0]}〜{a['d_log_loss_ci95'][1]} | {a['d_brier_vs_base']} | {a.get('status', '基準')} |")
    return '\n'.join(L) + '\n'


def _days_upto(out_root, day):
    return [p for p in sorted(Path(out_root).iterdir()) if p.is_dir() and DATE_RE.match(p.name) and p.name <= day]


def write_one(day_dir, backfill_root=None):
    dd = Path(day_dir)
    rows = day_rows(dd, backfill_root)
    cum = [r for p in _days_upto(dd.parent, dd.name) for r in (rows if p == dd else day_rows(p, backfill_root))]
    o = {'day': summarize(rows, dd.name), 'cumulative': summarize(cum, f'〜{dd.name} 累計')}
    rv = dd / 'review'
    rv.mkdir(parents=True, exist_ok=True)
    (rv / 'calibration.json').write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
    (rv / 'calibration.md').write_text(md(o['day']) + '\n' + md(o['cumulative']))
    return o


def write_daily(day_dir, backfill_root=None):
    dd = Path(day_dir)
    out = [write_one(dd, backfill_root)]
    try:
        prev = dd.parent / (date.fromisoformat(dd.name) - timedelta(days=1)).isoformat()
    except ValueError:
        prev = None
    if prev is not None and prev.is_dir():
        out.append(write_one(prev, backfill_root))
    return out
