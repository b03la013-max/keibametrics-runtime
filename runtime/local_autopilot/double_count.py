"""Double-count overlap measurement of external indicators (B5 監査・記録の基盤; Drive 精読 n60,
入力分担・情報収集運用条項 v1.1「二重加点禁止」: 水分ボンバー・競馬ブック能力表・対戦成績が同じ過去走を見ている).

Evidence only. engine adds VMI (水分ボンバー) and KBA (競馬ブック能力表) to F3S-L with separate fixed weights, and
ext_connect adds TMI as well. This module only measures how strongly they move together inside each race (Spearman
rank correlation over the runners where both values are known), so a reviewer can see whether the same past runs
are being counted twice. No weight, index, ranking, KRS, MEC, 60-point cap or ticket is changed here; any change
of weights is an Owner decision.

Per race (<day>/<KEY>.json, frozen prediction.ranking[]): for each pair in PAIRS, rho and n (common runners).
rho is None when n < MIN_N or one side has no spread (missing stays missing, never 0).
Flag HIGH_OVERLAP_<A>_<B> when rho >= HIGH_RHO. Daily: per pair races measured, median / mean rho, flagged races.

OFOI (Drive 精読 n71, ケイバメトリクス中央版 v2.3 第99条・第183条 One-Fact-One-Impact, B5 due 2026-12-12): the same
raw fact must not count as several independent votes. ofoi_groups() measures EVERY pair of numeric index columns in
the frozen ranking (not only the three external ones), takes the median within-race rho over the day, and joins
indices whose median rho >= HIGH_RHO (over >= OFOI_MIN_RACES races) into one correlation group. nominal = number of
index columns seen, effective = number of groups. Evidence only: no weight or index changes.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

PROFILE = 'KM-LOCAL-DOUBLE-COUNT-v1.0-20261201'
PAIRS = (('VMI', 'KBA'), ('VMI', 'TMI'), ('KBA', 'TMI'))
MIN_N = 5
HIGH_RHO = 0.80
OFOI_MIN_RACES = 5
NON_INDEX = {'mark', 'no', 'name', 'jockey', 'win', 'role', 'frame', 'bw', 'bw_change', 'place_low'}
KEY_RE = re.compile(r'^[A-Z]{3}_\d{2}$')


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        avg = (i + j) / 2 + 1
        for k in range(i, j + 1):
            r[order[k]] = avg
        i = j + 1
    return r


def spearman(a, b):
    """Spearman rho with average ranks for ties; None if fewer than MIN_N pairs or no spread."""
    if len(a) != len(b) or len(a) < MIN_N:
        return None
    ra, rb = _ranks(list(a)), _ranks(list(b))
    ma, mb = sum(ra) / len(ra), sum(rb) / len(rb)
    sab = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    saa = sum((x - ma) ** 2 for x in ra)
    sbb = sum((y - mb) ** 2 for y in rb)
    if saa == 0 or sbb == 0:
        return None
    return round(sab / (saa * sbb) ** 0.5, 4)


def race_overlap(pred_doc):
    rk = [r for r in ((pred_doc.get('prediction') or {}).get('ranking') or []) if isinstance(r, dict)]
    out = {'edition': pred_doc.get('edition') or '', 'pairs': {}, 'flags': []}
    for a, b in PAIRS:
        common = [(r[a], r[b]) for r in rk if _num(r.get(a)) and _num(r.get(b))]
        rho = spearman([x for x, _ in common], [y for _, y in common]) if common else None
        out['pairs'][f'{a}-{b}'] = {'rho': rho, 'n': len(common)}
        if rho is not None and rho >= HIGH_RHO:
            out['flags'].append(f'HIGH_OVERLAP_{a}_{b}')
    return out


def _j(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def _median(xs):
    xs = sorted(xs)
    if not xs:
        return None
    m = len(xs) // 2
    return round(xs[m] if len(xs) % 2 else (xs[m - 1] + xs[m]) / 2, 4)


def _index_cols(rk):
    cols = set()
    for r in rk:
        for k, v in r.items():
            if k in NON_INDEX or k.startswith('p_') or not _num(v):
                continue
            cols.add(k)
    return sorted(cols)


def ofoi_groups(pred_docs):
    """pred_docs: frozen prediction docs of one day. Returns per-pair median rho and the correlation groups."""
    per = {}
    for doc in pred_docs:
        rk = [r for r in ((doc.get('prediction') or {}).get('ranking') or []) if isinstance(r, dict)]
        cols = _index_cols(rk)
        for i, a in enumerate(cols):
            for b in cols[i + 1:]:
                common = [(r[a], r[b]) for r in rk if _num(r.get(a)) and _num(r.get(b))]
                rho = spearman([x for x, _ in common], [y for _, y in common]) if common else None
                if rho is not None:
                    per.setdefault((a, b), []).append(rho)
    cols = sorted({c for k in per for c in k})
    pairs = {f'{a}-{b}': {'median_rho': _median(v), 'races': len(v)} for (a, b), v in sorted(per.items())}
    parent = {c: c for c in cols}

    def find(c):
        while parent[c] != c:
            parent[c] = parent[parent[c]]
            c = parent[c]
        return c
    linked = []
    for (a, b), v in sorted(per.items()):
        m = _median(v)
        if len(v) >= OFOI_MIN_RACES and m is not None and m >= HIGH_RHO:
            linked.append(f'{a}-{b}')
            parent[find(a)] = find(b)
    groups = {}
    for c in cols:
        groups.setdefault(find(c), []).append(c)
    gl = sorted((sorted(g) for g in groups.values()), key=lambda g: (-len(g), g))
    return {'nominal': len(cols), 'effective': len(gl), 'groups': [g for g in gl if len(g) > 1],
            'linked_pairs': linked, 'pairs': pairs, 'min_races': OFOI_MIN_RACES, 'high_rho': HIGH_RHO}


def day(day_dir):
    dd = Path(day_dir)
    races = []
    docs = []
    for f in sorted(dd.glob('*.json')):
        key = f.name[:-5]
        if not KEY_RE.match(key):
            continue
        doc = _j(f)
        if not isinstance(doc, dict) or 'prediction' not in doc:
            continue
        docs.append(doc)
        o = race_overlap(doc)
        o['race'] = key
        races.append(o)
    summary = {}
    for a, b in PAIRS:
        k = f'{a}-{b}'
        rhos = [r['pairs'][k]['rho'] for r in races if r['pairs'][k]['rho'] is not None]
        summary[k] = {'races_measured': len(rhos), 'races_unmeasured': len(races) - len(rhos),
                      'median_rho': _median(rhos), 'mean_rho': round(sum(rhos) / len(rhos), 4) if rhos else None,
                      'high_overlap_races': sum(1 for x in rhos if x >= HIGH_RHO)}
    return {'profile': PROFILE, 'day': dd.name, 'production_effect': 'NONE (evidence only)',
            'thresholds': {'min_n': MIN_N, 'high_rho': HIGH_RHO}, 'races_total': len(races),
            'summary': summary, 'races': races, 'ofoi': ofoi_groups(docs)}


def md(o):
    L = [f"# {o['day']} 外部指数の重なり（二重加点の点検・証拠のみ）", '',
         f"- 対象 {o['races_total']}R。各レース内で両方の値がある馬（{MIN_N}頭以上）の順位相関（Spearman）。"
         f"{HIGH_RHO} 以上を『重なり大』。重み・指数・券面は変えない（変えるかは Owner 判断）。", '',
         '| 組 | 計測R | 未計測R | 中央値 | 平均 | 重なり大R |', '|---|---|---|---|---|---|']
    for k, s in o['summary'].items():
        f = lambda v: '—' if v is None else v
        L.append(f"| {k} | {s['races_measured']} | {s['races_unmeasured']} | {f(s['median_rho'])} | "
                 f"{f(s['mean_rho'])} | {s['high_overlap_races']} |")
    of = o.get('ofoi')
    if of:
        L += ['', f"## 同一事実の多重票（OFOI・全指数の組）", '',
              f"- 指数の列 {of['nominal']} 本 → 順位相関の中央値 {of['high_rho']} 以上（{of['min_races']}R 以上）でまとめると "
              f"{of['effective']} 組（独立に数えてよい票の目安）。"]
        for g in of['groups']:
            L.append(f"- 同じ組：{' / '.join(g)}")
    hi = [r for r in o['races'] if r['flags']]
    if hi:
        L += ['', '| レース | 版 | 該当 |', '|---|---|---|']
        for r in hi:
            L.append(f"| {r['race']} | {r['edition']} | {' '.join(r['flags'])} |")
    return '\n'.join(L) + '\n'


def write_daily(day_dir):
    o = day(day_dir)
    rv = Path(day_dir) / 'review'
    rv.mkdir(parents=True, exist_ok=True)
    (rv / 'double_count.json').write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
    (rv / 'double_count.md').write_text(md(o))
    return o
