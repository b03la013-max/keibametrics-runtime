"""B7 n275: condition labels measured separately for 1着率 and 3着内率 -> head vs partner split.  (evidence only)

Drive source: 【2026年版】ジャパンカップ完全攻略 (read 2026-11-27): 「外枠は2-3着までは来るが勝ち切れない」.
The same label can be good for 相手 (top-3) and bad for 頭 (win).  So every label value gets two A/E numbers,
measured against the frozen model probabilities of the day (no new fit, nothing learned here):
  ae_win  = wins  / sum(p_win normalised over the ranking)
  ae_top3 = top-3 / sum(Harville P(in top 3) from the same p_win)
A label value is flagged when n >= MIN_N and the two A/E sit on opposite sides of 1 by >= MIN_GAP each:
  PARTNER_TYPE (ae_top3 > 1 > ae_win)  -> 相手向き（頭固定・単勝軸には向かない）の候補
  HEAD_TYPE    (ae_win > 1 > ae_top3)  -> 頭向き（単勝・頭固定）の候補
Labels are pre-registered here before any read-out (2026-12-04) and come only from the frozen <KEY>.json:
  GATE   馬番の位置 内 / 中 / 外（頭数の 1/3 ずつ。8頭以下は 内=1-2, 外=最後の2頭）
  EARLY  前走の初角位置 前 / 中 / 後（content_positions[0] / 前走頭数）, 前走なし=NONE
  INTV   前走からの間隔 <=14 / 15-35 / 36-90 / 91+ 日（b3_labels.interval_band と同じ帯）
  DIST   前走からの距離 短縮 / 同 / 延長（±100m 未満は同）
Outcome = backfill result order first, else <KEY>.result.json.  Nothing here is read back by engine / roles / tickets /
KRS / MEC / 60-point cap / capital / promotion.  A flag is a measurement to hand to the B3 label route (EXT weekly hold-out)
or to an Owner decision, never a rule by itself.
"""
from __future__ import annotations

import json
from datetime import date, timedelta
from pathlib import Path

from runtime.local_autopilot.b3_labels import interval_band
from runtime.local_autopilot.calibration import DATE_RE, KEY_RE, _days_upto, _int, _j, wilson
from runtime.local_autopilot.role_ae import _norm, p_in_top

PROFILE = 'KM-LOCAL-B7-LABEL-SPLIT-v1.0-20261204'
PREREG = {'registered': '2026-12-04', 'bundle': 'B7', 'gap': 'n275', 'labels': ['GATE', 'EARLY', 'INTV', 'DIST'],
          'min_n': 30, 'min_gap': 0.10, 'rule': 'flag only; adoption only through the B3 / EXT hold-out route or an Owner decision'}
MIN_N, MIN_GAP = PREREG['min_n'], PREREG['min_gap']
LABELS = tuple(PREREG['labels'])


def gate_band(no, n):
    if not no or not n or no > n:
        return None
    if n <= 8:
        return '内' if no <= 2 else '外' if no > n - 2 else '中'
    return '内' if no <= n / 3 else '外' if no > 2 * n / 3 else '中'


def early_band(run):
    if not run:
        return 'NONE'
    pos, fs = run.get('content_positions') or [], _int(run.get('field_size'))
    first = _int(pos[0]) if pos else None
    if not first or not fs:
        return None
    r = first / fs
    return '前' if r <= 1 / 3 else '後' if r > 2 / 3 else '中'


def _pdate(s):
    try:
        y, m, d = (int(x) for x in str(s).split('.'))
        return date(2000 + y if y < 100 else y, m, d)
    except (TypeError, ValueError):
        return None


def dist_band(cur, run):
    a, b = _int(cur), _int((run or {}).get('distance'))
    if not a or not b:
        return None
    return '同' if abs(a - b) < 100 else '短縮' if a < b else '延長'


def horse_labels(x, n, prior, race_day, cur_dist):
    run = (prior or [None])[0] if prior else None
    lab = {'GATE': gate_band(x.get('no'), n), 'EARLY': early_band(run)}
    d0 = _pdate((run or {}).get('date'))
    lab['INTV'] = interval_band((race_day - d0).days) if (run and d0 and race_day) else ('NONE' if not run else None)
    lab['DIST'] = dist_band(cur_dist, run) if run else 'NONE'
    return lab


def race_rows(pred, order, race_day=None):
    rk = [x for x in (pred.get('ranking') or []) if x.get('no') is not None]
    p = _norm(rk)
    if not p:
        return []
    pr = pred.get('prior_runs') or {}
    dist = (pred.get('race_cond') or {}).get('distance')
    top3 = set(order[:3])
    out = []
    for x in rk:
        no = x['no']
        if no not in p:
            continue
        out.append({'no': no, 'p_win': p[no], 'p_top3': p_in_top(p, (no,), 3), 'won': order[0] == no, 'top3': no in top3,
                    'labels': horse_labels(x, len(rk), pr.get(str(no)) or pr.get(no), race_day, dist)})
    return out


def day_rows(day_dir, backfill_root=None):
    dd = Path(day_dir)
    bdir = (Path(backfill_root) if backfill_root else dd.parent / 'backfill' / 'results') / dd.name
    try:
        rday = date.fromisoformat(dd.name)
    except ValueError:
        rday = None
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
        order = [o for o in (_int(v) for v in (bf.get('order') or res.get('order') or [])) if o is not None]
        if len(order) < 3:
            continue
        out.append({'race': f'{dd.name}/{key}', 'runners': race_rows(pred, order, rday)})
    return out


def cell(rs):
    n = len(rs)
    if not n:
        return {'n': 0}
    w, t3 = sum(r['won'] for r in rs), sum(r['top3'] for r in rs)
    ew, et = sum(r['p_win'] for r in rs), sum(r['p_top3'] for r in rs)
    o = {'n': n, 'wins': w, 'top3': t3, 'win_rate': round(w / n, 4), 'top3_rate': round(t3 / n, 4),
         'win_ci95': wilson(w, n), 'top3_ci95': wilson(t3, n),
         'ae_win': round(w / ew, 3) if ew > 0 else None, 'ae_top3': round(t3 / et, 3) if et > 0 else None}
    o['split'] = split_flag(o)
    return o


def split_flag(c):
    aw, at = c.get('ae_win'), c.get('ae_top3')
    if c.get('n', 0) < MIN_N or aw is None or at is None:
        return None
    if at >= 1 + MIN_GAP and aw <= 1 - MIN_GAP:
        return 'PARTNER_TYPE'
    if aw >= 1 + MIN_GAP and at <= 1 - MIN_GAP:
        return 'HEAD_TYPE'
    return None


def summarize(races, scope):
    run = [r for x in races for r in x['runners']]
    tab, flags = {}, []
    for lab in LABELS:
        vals = sorted({r['labels'].get(lab) for r in run if r['labels'].get(lab) is not None})
        tab[lab] = {v: cell([r for r in run if r['labels'].get(lab) == v]) for v in vals}
        tab[lab]['(未判定)'] = cell([r for r in run if r['labels'].get(lab) is None])
        flags += [{'label': lab, 'value': v, 'split': c['split'], 'n': c['n'], 'ae_win': c['ae_win'], 'ae_top3': c['ae_top3']}
                  for v, c in tab[lab].items() if c.get('split')]
    return {'profile': PROFILE, 'prereg': PREREG, 'scope': scope, 'races': len(races), 'runners': len(run),
            'all': cell(run), 'labels': tab, 'flags': flags,
            'production_effect': 'NONE (evidence only; roles / tickets / KRS / MEC / promotion unchanged)'}


def md(o):
    f = lambda v: '—' if v is None else v
    L = [f"# {o['scope']} 条件ラベルの 1着率と3着内率の分離（証拠のみ）", '',
         f"- 対象 {o['races']}R・{o['runners']}頭。A/E はその日の凍結 p_win（正規化）と Harville の3着内確率に対する実績。",
         f"- 旗：n≥{MIN_N} で A/E が1を挟んで {MIN_GAP} 以上ずつ逆向き（PARTNER_TYPE＝相手向き、HEAD_TYPE＝頭向き）。", '']
    for lab, tab in o['labels'].items():
        L += [f'## {lab}', '', '| 値 | 頭数 | 勝ち | 3着内 | 1着率 | 3着内率 | A/E 1着 | A/E 3着内 | 旗 |', '|---|---|---|---|---|---|---|---|---|']
        for v, c in tab.items():
            if not c.get('n'):
                continue
            L.append(f"| {v} | {c['n']} | {c['wins']} | {c['top3']} | {c['win_rate']:.3f} | {c['top3_rate']:.3f} | "
                     f"{f(c['ae_win'])} | {f(c['ae_top3'])} | {c['split'] or ''} |")
        L.append('')
    L += ['## 旗の一覧', ''] + ([f"- {x['label']}={x['value']}：{x['split']}（n={x['n']}, A/E 1着 {x['ae_win']}, 3着内 {x['ae_top3']}）"
                                for x in o['flags']] or ['- なし'])
    L += ['', '- 役割・券面・KRS・MEC・60点上限・精算・昇格判定は変えない（採否は B3 ラベル経路の保留期間か Owner 判断）。']
    return '\n'.join(L) + '\n'


def write_one(day_dir, backfill_root=None):
    dd = Path(day_dir)
    rows = day_rows(dd, backfill_root)
    cum = [r for p in _days_upto(dd.parent, dd.name) for r in (rows if p == dd else day_rows(p, backfill_root))]
    o = {'day': summarize(rows, dd.name), 'cumulative': summarize(cum, f'〜{dd.name} 累計')}
    rv = dd / 'review'
    rv.mkdir(parents=True, exist_ok=True)
    (rv / 'label_split.json').write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
    (rv / 'label_split.md').write_text(md(o['day']) + '\n' + md(o['cumulative']))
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
