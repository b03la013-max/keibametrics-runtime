"""XDI-G 外部指数と内部順位の食い違いの再点検フラグ（B5 監査・記録の基盤; Drive 精読 n9,
ケイバメトリクス司令部_情報源台帳_20260805「外部指数上位3頭なのに内部下位半分なら再点検」）.

Evidence only. For each frozen PAPER prediction (<day>/<KEY>.json, prediction.ranking[] in internal order), every
external indicator column already recorded at the freeze (VMI 水分ボンバー, TMI 競馬ブック TM印, KBA 競馬ブック能力表)
is ranked inside the race (higher value = better, ties share the better rank). A runner is flagged XDI_G when some
external column puts it in the top XDI_TOP while the internal order puts it in the bottom half
(internal rank > ceil(field / 2)). A column needs values for at least MIN_N runners; missing stays missing.
With the official order (backfill results, else <KEY>.result.json) the flagged runners' win / top-3 rates are
compared with the other bottom-half runners (Wilson 95%). Nothing is read back: indices, weights, ranking, KRS,
MEC, the 60-point cap and tickets are unchanged. Using the flag in production is an Owner decision.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

from runtime.local_autopilot.calibration import DATE_RE, KEY_RE, _days_upto, _int, _j, wilson

PROFILE = 'KM-LOCAL-XDI-G-v1.0-20261216'
EXT_COLS = ('VMI', 'TMI', 'KBA')
XDI_TOP = 3
MIN_N = 5


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def race_flags(pred):
    rk = [r for r in (pred.get('ranking') or []) if isinstance(r, dict) and _int(r.get('no')) is not None]
    field = len(rk)
    if field < 4:
        return {'field': field, 'columns': [], 'flags': []}
    half = math.ceil(field / 2)
    internal = {_int(r['no']): i + 1 for i, r in enumerate(rk)}
    ext_rank, cols = {}, []
    for c in EXT_COLS:
        vals = [(_int(r['no']), float(r[c])) for r in rk if _num(r.get(c))]
        if len(vals) < MIN_N:
            continue
        cols.append(c)
        for no, v in vals:
            ext_rank.setdefault(no, {})[c] = 1 + sum(1 for _, w in vals if w > v)
    flags = []
    for no, ir in internal.items():
        if ir <= half:
            continue
        hit = {c: r for c, r in (ext_rank.get(no) or {}).items() if r <= XDI_TOP}
        if hit:
            flags.append({'no': no, 'internal_rank': ir, 'external_ranks': hit})
    return {'field': field, 'half': half, 'columns': cols, 'flags': flags,
            'bottom_half': [no for no, ir in internal.items() if ir > half]}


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
        o = race_flags(pred)
        bf = ((_j(bdir / f'{key}.json') or {}).get('result')) or {}
        res = _j(dd / f'{key}.result.json') or {}
        order = [x for x in (_int(o_) for o_ in (bf.get('order') or res.get('order') or [])) if x is not None]
        o.update(race=f'{dd.name}/{key}', order=order[:3] if len(order) >= 3 else None)
        out.append(o)
    return out


def summarize(rows, scope):
    measured = [r for r in rows if r['columns']]
    flagged = [(r, f) for r in measured for f in r['flags']]
    settled = [r for r in measured if r.get('order')]

    def rate(pairs):
        n = len(pairs)
        w = sum(1 for r, no in pairs if r['order'][0] == no)
        t3 = sum(1 for r, no in pairs if no in r['order'])
        return {'runners': n, 'win': w, 'top3': t3, 'win_rate': round(w / n, 4) if n else None,
                'top3_rate': round(t3 / n, 4) if n else None, 'top3_ci95': wilson(t3, n)}
    fl = [(r, f['no']) for r in settled for f in r['flags']]
    fset = {(r['race'], f['no']) for r in settled for f in r['flags']}
    other = [(r, no) for r in settled for no in r.get('bottom_half') or [] if (r['race'], no) not in fset]
    by_col = {}
    for c in EXT_COLS:
        by_col[c] = {'races_measured': sum(1 for r in measured if c in r['columns']),
                     'flags': sum(1 for _, f in flagged if c in f['external_ranks'])}
    return {'profile': PROFILE, 'scope': scope, 'production_effect': 'NONE (evidence only)',
            'rule': {'external_top': XDI_TOP, 'internal': 'bottom half (rank > ceil(field/2))', 'min_n': MIN_N,
                     'columns': list(EXT_COLS)},
            'races': len(rows), 'races_measured': len(measured), 'races_with_flag': sum(1 for r in measured if r['flags']),
            'flags': len(flagged), 'by_column': by_col,
            'settled_races': len(settled), 'flagged_result': rate(fl), 'other_bottom_half_result': rate(other),
            'list': [{'race': r['race'], **f} for r, f in flagged][:200]}


def md(o):
    a, b = o['flagged_result'], o['other_bottom_half_result']
    pct = lambda x: '—' if x is None else f'{100 * x:.1f}%'
    L = [f"# {o['scope']} XDI-G 外部指数上位×内部下位の再点検（証拠のみ）", '',
         f"- 規則：外部指数（{'/'.join(o['rule']['columns'])}）のどれかでレース内上位{o['rule']['external_top']}頭なのに、"
         f"内部順位が下位半分。指数・順位・券面は変えない（本番で使うかは Owner 判断）。",
         f"- 対象 {o['races']}R、外部指数が{o['rule']['min_n']}頭以上あるレース {o['races_measured']}R、"
         f"該当 {o['flags']}頭（{o['races_with_flag']}R）。列別：" + '／'.join(
             f"{k} {v['flags']}頭（{v['races_measured']}R）" for k, v in o['by_column'].items()),
         f"- 結果あり {o['settled_races']}R：該当馬 {a['runners']}頭 1着 {a['win']}（{pct(a['win_rate'])}）・3着内 {a['top3']}"
         f"（{pct(a['top3_rate'])}、95% {a['top3_ci95']}）／他の下位半分 {b['runners']}頭 1着 {pct(b['win_rate'])}・"
         f"3着内 {pct(b['top3_rate'])}（95% {b['top3_ci95']}）"]
    if o['list']:
        L += ['', '| レース | 馬番 | 内部順位 | 外部順位 |', '|---|---|---|---|']
        for x in o['list'][:40]:
            L.append(f"| {x['race']} | {x['no']} | {x['internal_rank']} | "
                     + ' '.join(f"{k}={v}" for k, v in x['external_ranks'].items()) + ' |')
    return '\n'.join(L) + '\n'


def write_one(day_dir, backfill_root=None):
    dd = Path(day_dir)
    rows = day_rows(dd, backfill_root)
    cum = [r for p in _days_upto(dd.parent, dd.name) for r in (rows if p == dd else day_rows(p, backfill_root))]
    o = {'day': summarize(rows, dd.name), 'cumulative': summarize(cum, f'〜{dd.name} 累計')}
    rv = dd / 'review'
    rv.mkdir(parents=True, exist_ok=True)
    (rv / 'xdi_gate.json').write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
    (rv / 'xdi_gate.md').write_text(md(o['day']) + '\n' + md(o['cumulative']))
    return o


def write_daily(day_dir, backfill_root=None):
    return write_one(day_dir, backfill_root)
