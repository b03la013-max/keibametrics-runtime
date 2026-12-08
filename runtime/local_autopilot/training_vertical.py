"""B6 調教の縦比較（同じ馬の前回調教との比較）— EVIDENCE ONLY.

Drive 精読 B6（n31 調教・追い切り評価運用資料／n38 競馬入門【調教編】／n39 調教の見方３選）:
  * n38: 同じ馬の今回と前回の調教比較（同コース・同強度）
  * n39: 自身の過去ベスト比、その日の一番時計比
  * n31: 馬ごとの過去調教履歴（競馬ブックの調教欄、2026-11-15 から private に蓄積）

競馬ブックの調教欄は「(前回)<前走前の最終追切> <今回の追切…>」の形で前回分を同じ欄に載せるので、
1ページだけで縦比較ができる。過去の取得日の同じ馬の追切も自己ベストに使う（取得日より前の日付だけ）。

This module never touches F3S / roles / tickets. The derived codes are written only to the PRIVATE
repository (Keibabook times are paid data) and the measurement table carries counts and rates only.

    python -m runtime.local_autopilot.training_vertical --private <private checkout> \
        [--data <local-autopilot-data checkout>] [--out <json>]
"""
from __future__ import annotations

import argparse
import gzip
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

PROFILE = 'KM-LOCAL-TRAINING-VERTICAL-v1 (B6, evidence only, 2026-12-09)'
GOINGS = '良稍重不'
# one workout: "10/24 大井外 良馬なり52.937.6<partner text>"
WORK_RE = re.compile(r'(\d{1,2})/(\d{1,2})\s+(\S+?)\s+([良稍重不])([^\d\s]*?)((?:\d{1,3}\.\d)+)')
SPLIT_RE = re.compile(r'\d{1,2}\.\d')
UP_DOWN = 0.5            # 上がり（最後の区間）の差が 0.5 秒以上で UP / DOWN
INTENSITY_ORDER = {'馬なり': 0, '強め': 1, '末強め': 1, '直強め': 1, '一杯': 2, '直一杯': 2}


def _splits(s):
    """'70.857.843.6' -> [70.8, 57.8, 43.6]; '24.311.7' -> [24.3, 11.7]."""
    return [float(x) for x in SPLIT_RE.findall(s)]


def parse_detail(detail):
    """Parse the 調教 detail cell -> {'prev': workout|None, 'cur': [workouts]} (date order kept)."""
    if not detail:
        return {'prev': None, 'cur': []}
    txt = str(detail)
    has_prev = txt.lstrip().startswith('(前回)')
    works = []
    for m in WORK_RE.finditer(txt):
        sp = _splits(m.group(6))
        if not sp:
            continue
        works.append({'md': (int(m.group(1)), int(m.group(2))), 'course': m.group(3), 'going': m.group(4),
                      'intensity': m.group(5) or '', 'splits': sp, 'last': sp[-1], 'n_splits': len(sp)})
    if has_prev and works:
        return {'prev': works[0], 'cur': works[1:]}
    return {'prev': None, 'cur': works}


def _same_kind(a, b):
    return a['course'] == b['course'] and a['n_splits'] == b['n_splits']


def compare(parsed, history=()):
    """Vertical comparison codes for one horse (numbers stay private).

    history: earlier workouts of the same horse from earlier capture days (same dict shape)."""
    prev, cur = parsed['prev'], parsed['cur']
    out = {'tv_code': 'NA', 'tv_basis': None}
    if not cur:
        out['tv_reason'] = 'NO_CURRENT_WORK'
        return out
    final = cur[-1]
    if prev is None:
        out['tv_reason'] = 'NO_PREV_WORK'
    else:
        same_int = INTENSITY_ORDER.get(prev['intensity'], -1) == INTENSITY_ORDER.get(final['intensity'], -2)
        same_course = prev['course'] == final['course']
        if same_course:
            d = round(final['last'] - prev['last'], 1)
            out['tv_d_last'] = d
            out['tv_basis'] = 'SAME_COURSE_SAME_INTENSITY' if same_int else 'SAME_COURSE'
            out['tv_code'] = 'UP' if d <= -UP_DOWN else 'DOWN' if d >= UP_DOWN else 'FLAT'
            if INTENSITY_ORDER.get(final['intensity'], 1) > INTENSITY_ORDER.get(prev['intensity'], 1) and d < 0:
                out['tv_note'] = 'STRONGER_AND_FASTER'
            elif INTENSITY_ORDER.get(final['intensity'], 1) < INTENSITY_ORDER.get(prev['intensity'], 1) and d < 0:
                out['tv_note'] = 'LIGHTER_AND_FASTER'
        else:
            out['tv_reason'] = 'COURSE_CHANGED'
    pool = [w for w in list(history) + ([prev] if prev else []) + cur[:-1] if w and w['course'] == final['course']]
    if pool:
        best = min(w['last'] for w in pool)
        out['tv_self_best_gap'] = round(final['last'] - best, 1)
        out['tv_self_best'] = final['last'] <= best
    return out


def day_fastest(races):
    """一番時計（取得したページの範囲内）: (course, md, n_splits) -> fastest first split."""
    best = {}
    for r in races:
        for h in r.values():
            for w in h['parsed']['cur']:
                k = (w['course'], w['md'], w['n_splits'])
                if k not in best or w['splits'][0] < best[k]:
                    best[k] = w['splits'][0]
    return best


def horses_from_pages(race):
    """{horse_no: {'name', 'parsed'}} from one race's collected 調教 page."""
    out = {}
    for t in (race.get('pages', {}).get('調教') or {}).get('tables') or []:
        if 'cyokyo' not in (t.get('cls') or ''):
            continue
        rows = t['rows']
        for i, row in enumerate(rows):
            if len(row) >= 4 and str(row[1]).isdigit():
                det = rows[i + 1][0] if i + 1 < len(rows) and len(rows[i + 1]) == 1 else None
                out[int(row[1])] = {'name': row[2], 'parsed': parse_detail(det)}
    return out


def build(private_root):
    """Walk local/<day>/keibabook_pages_*.json.gz (pre-race captures only, the latest per race of the day)."""
    root = Path(private_root) / 'local'
    days = sorted(p for p in root.iterdir() if p.is_dir() and re.match(r'\d{4}-\d{2}-\d{2}$', p.name))
    seen_hist = defaultdict(list)   # horse name -> workouts from earlier days
    out = {}
    for day in days:
        per_race = {}
        for f in sorted(day.glob('keibabook_pages_*.json.gz')):
            if '_PD' in f.name:
                continue
            try:
                doc = json.loads(gzip.decompress(f.read_bytes()))
            except (OSError, ValueError):
                continue
            for r in doc.get('races') or []:
                hs = horses_from_pages(r)
                if hs:
                    per_race[(r['venue'], r['race_no'])] = hs   # later capture of the day wins
        fastest = day_fastest(per_race.values())
        day_rows = {}
        for (venue, rno), hs in per_race.items():
            rr = {}
            for no, h in hs.items():
                c = compare(h['parsed'], seen_hist.get(h['name'], ()))
                if h['parsed']['cur']:
                    w = h['parsed']['cur'][-1]
                    k = (w['course'], w['md'], w['n_splits'])
                    if k in fastest:
                        c['tv_day_fastest_gap'] = round(w['splits'][0] - fastest[k], 1)
                rr[str(no)] = c
            day_rows[f'{venue}|{rno}'] = rr
        for hs in per_race.values():
            for h in hs.values():
                seen_hist[h['name']].extend(w for w in ([h['parsed']['prev']] + h['parsed']['cur']) if w)
        if day_rows:
            out[day.name] = day_rows
    return out


def measure(codes, data_root):
    """Join with settled results (data branch): counts/rates by tv_code, overall and within the TRI band."""
    out_dir = Path(data_root) / 'output'
    tab = defaultdict(lambda: {'n': 0, 'top3': 0, 'win': 0, 'p_market': 0.0})
    for day, races in codes.items():
        d = out_dir / day
        if not d.is_dir():
            continue
        for f in d.glob('*_[0-9][0-9].json'):
            res = f.with_name(f.stem + '.result.json')
            if not res.exists():
                continue
            try:
                pred, rs = json.loads(f.read_text()), json.loads(res.read_text())
            except (OSError, ValueError):
                continue
            race = pred.get('race') or {}
            rows = codes.get(day, {}).get(f"{race.get('venue_name')}|{race.get('race_no')}")
            order = rs.get('order') or []
            if not rows or not order:
                continue
            rk = (pred.get('prediction') or {}).get('ranking') or []
            inv = {x.get('no'): 1.0 / x['win'] for x in rk if isinstance(x.get('win'), (int, float)) and x['win'] > 0}
            tot = sum(inv.values())
            for x in rk:
                c = rows.get(str(x.get('no')))
                if not c:
                    continue
                pos = order.index(x['no']) + 1 if x['no'] in order else None
                tri = {66.0: 'VS', 59.0: 'S', 52.0: 'N', 45.0: 'C'}.get(x.get('TRI'), 'N')
                for key in (('ALL', c['tv_code']), ('TRI_' + tri, c['tv_code']),
                            ('SELF_BEST', 'YES' if c.get('tv_self_best') else 'NO')):
                    t = tab[key]
                    t['n'] += 1
                    t['top3'] += int(pos is not None and pos <= 3)
                    t['win'] += int(pos == 1)
                    t['p_market'] += inv.get(x['no'], 0.0) / tot if tot else 0.0   # 単勝オッズの逆数を正規化
    rows = []
    for (grp, code), t in sorted(tab.items()):
        rows.append({'group': grp, 'code': code, 'n': t['n'], 'top3_rate': round(t['top3'] / t['n'], 3) if t['n'] else None,
                     'win': t['win'], 'win_ae_market': round(t['win'] / t['p_market'], 2) if t['p_market'] else None})
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--private', required=True)
    ap.add_argument('--data')
    ap.add_argument('--out')
    a = ap.parse_args(argv)
    codes = build(a.private)
    doc = {'profile': PROFILE, 'evidence_only': True, 'days': len(codes),
           'horses': sum(len(r) for d in codes.values() for r in d.values()), 'codes': codes}
    if a.data:
        doc['measure'] = measure(codes, a.data)
    if a.out:
        Path(a.out).write_text(json.dumps(doc, ensure_ascii=False))
    print(json.dumps({k: v for k, v in doc.items() if k != 'codes'}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
