"""Per-race index diagnosis (Owner 上濵さん 2026-12-01 00:48 「1レースずつ反省改善してますか？」 — the per-race review only
said "ROLE_W_MISS" etc.; ChatGPT's per-race reflections name the indices: "15指数が勝ち馬を上位3頭に評価していたが総合4位"
(金沢6R), "市場1番人気を16位" (大井10R)). For every settled race and for the 1st / 2nd / 3rd horse:

  - formal rank (the ranking that was delivered: Rev2 frozen values where Rev2 took effect),
  - in how many of the 29 indices the horse was in the race's top 3 (RISK indices counted from the low side, DIAG
    indices excluded — direction table of index_health),
  - DRAG: neutralising which index (race mean, through the derived indices — kiep.ranking, the real consumer) lifts the
    horse most in the formal ranking; SUPPORT: which one drops it most,
  - a verdict: RANK (the indices did not see it: <3 indices top-3), INTEGRATION (>=5 indices saw it top-3 yet formal
    rank >=4: the combination lost it), MIXED.

Venue use (venue_improve.generate): the index that most often DRAGs winners at a venue over 14 days becomes that venue's
candidate GEN:IDXABL:drop=<n> (the same family KIEP uses); it is adopted or not by the venue rule (60 races).
Measurement only on its own: nothing in the prediction changes here.
"""
from __future__ import annotations

import json
from pathlib import Path

PROFILE = 'KM-LOCAL-RACE-DIAG-v1.0-20261201'
RISK = {'RSI', 'W-AKI', 'P2-AKI', 'P3-AKI'}
DIAG = {'DCR', 'OPI-V', 'PRI', 'DRS', 'URP'}


def _load(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def _src(dd, key):
    eff = dd / 'formal' / 'rev2'
    d = eff if (eff / f'{key}.full29.json').exists() and (eff / f'{key}.result.json').exists() else dd / 'formal'
    fu = _load(d / f'{key}.full29.json')
    ec = _load(d / f'{key}.ext_connection.json') or {}
    return fu, ec.get('runners') or {}, d.name == 'rev2'


def _idx_top3(full29, horse):
    """-> (count of indices where the horse is top 3, {index: rank})"""
    rows = [(int(x.get('no') or x.get('horse_no') or x.get('runner_id')), x.get('indices') or {}) for x in full29['runners']]
    ranks, n = {}, 0
    for idx in (rows[0][1].keys() if rows else []):
        if idx in DIAG:
            continue
        vals = [(h, v[idx]) for h, v in rows if isinstance(v.get(idx), (int, float))]
        if len(vals) < 4:
            continue
        rev = idx not in RISK
        order = [h for h, _ in sorted(vals, key=lambda x: -x[1] if rev else x[1])]
        if horse in order:
            ranks[idx] = order.index(horse) + 1
            n += ranks[idx] <= 3
    return n, ranks


def race(full29, ext, order):
    from runtime.local_autopilot import kiep
    base = kiep.ranking(full29, ext)
    abl = {}
    for i, idx in enumerate(kiep.INDEX_IDS):
        try:
            abl[idx] = kiep.ranking(full29, ext, idx)
        except Exception:
            continue
    out = []
    for pos, h in enumerate(order[:3], 1):
        if h not in base:
            continue
        r0 = base.index(h) + 1
        shift = {idx: r0 - (rk.index(h) + 1) for idx, rk in abl.items() if h in rk}   # >0: neutralising lifts the horse
        drag = sorted(((k, v) for k, v in shift.items() if v > 0), key=lambda x: -x[1])[:3]
        sup = sorted(((k, v) for k, v in shift.items() if v < 0), key=lambda x: x[1])[:3]
        n3, ranks = _idx_top3(full29, h)
        verdict = ('OK' if r0 <= 3 else 'INTEGRATION' if n3 >= 5 else 'RANK' if n3 < 3 else 'MIXED')
        out.append({'pos': pos, 'horse': h, 'formal_rank': r0, 'indices_top3': n3, 'indices_counted': len(ranks),
                    'drag': drag, 'support': sup, 'verdict': verdict})
    return {'base_ranking': base, 'finishers': out}


def day(root, day_):
    dd = Path(root) / day_
    res_all = {}
    for rp in sorted((dd / 'formal').glob('*.summary.json')):
        key = rp.name.split('.')[0]
        res = _load(dd / f'{key}.result.json')
        fu, ext, rev2 = _src(dd, key)
        if not res or not res.get('order') or not fu:
            continue
        gone = set(res.get('non_starters') or []) | set(res.get('non_starters_inferred') or [])
        order = [int(x) for x in res['order'] if int(x) not in gone]
        try:
            r = race(fu, ext, order)
        except Exception as exc:
            r = {'error': f'{type(exc).__name__}:{str(exc)[:120]}'}
        r['revision'] = 2 if rev2 else 1
        stored = [int(x) for x in (_load((dd / 'formal' / 'rev2' if rev2 else dd / 'formal') / f'{key}.ext_connection.json') or {}).get('ranking') or []]
        if stored and r.get('base_ranking'):   # does the re-computation reproduce the delivered ranking? (ChatGPT 12/01 P0-01)
            r['reproduced'] = r['base_ranking'][:len(stored)] == stored
        res_all[key] = r
    out = {'profile': PROFILE, 'day': day_, 'races': res_all,
           'not_reproduced': sorted(k for k, r in res_all.items() if r.get('reproduced') is False)}
    (dd / 'review').mkdir(exist_ok=True)
    (dd / 'review' / 'race_diag.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n')
    return out


VJ = {'OK': '上位', 'INTEGRATION': '統合で脱落', 'RANK': '指数が見落とし', 'MIXED': '一部の指数のみ'}


def line(r):
    """One cell for the per-race ledger."""
    if not r or r.get('error'):
        return '—'
    parts = []
    for f in r['finishers']:
        s = f"{f['pos']}着{f['horse']}番 正式{f['formal_rank']}位・上位3の指数{f['indices_top3']}/{f['indices_counted']}（{VJ[f['verdict']]}）"
        if f['formal_rank'] > 3 and f['drag']:
            s += '・足を引っ張った指数 ' + '、'.join(f"{k}(+{v})" for k, v in f['drag'])
        parts.append(s)
    return '<br>'.join(parts)


def venue_drag(root, today, venue, days=14):
    """-> [(index, count)] the indices that most often dragged a 1st/2nd horse ranked 4th or lower at the venue."""
    from datetime import date, timedelta
    d0 = (date.fromisoformat(today) - timedelta(days=days - 1)).isoformat()
    cnt = {}
    for dd in sorted(Path(root).glob('20??-??-??')):
        if not (d0 <= dd.name <= today):
            continue
        rd = _load(dd / 'review' / 'race_diag.json') or {}
        for key, r in (rd.get('races') or {}).items():
            if key.split('_')[0] != venue:
                continue
            for f in r.get('finishers') or []:
                if f['pos'] <= 2 and f['formal_rank'] > 3 and f['drag']:
                    k = f['drag'][0][0]
                    cnt[k] = cnt.get(k, 0) + 1
    return sorted(cnt.items(), key=lambda x: -x[1])
