"""Train-serving skew audit: frozen card vs the official result page (B5 監査・記録の基盤; Drive 精読 n265,
YouTube #37「学習時と推論時の入力の一致」).

Evidence only: the production indices, ranking, KRS, MEC, the 60-point cap, the tickets, the PAPER settlement,
forward_oos and auto_promote are untouched. For each settled formal race it compares what the prediction was frozen
on (pred.race: distance / surface / going / race_name, pred.active_runners, pred.scratched, the ranked runners) with the overnight
backfill copy of the official result page (backfill/results/<day>/<KEY>.json: header + rows, where a non-starter row
has order '-' and its status 取消 / 除外 / 中止 in the 'lead' column), and with how the settlement filed each runner.

Per race:
  - field mismatches   : DISTANCE / SURFACE / RACE_NAME (should never differ: a different race or a misread card),
                         GOING (an intraday change of the track condition between freeze and post; expected, n307)
  - FIELD_SIZE         : frozen active runners != runners on the result page minus pre-freeze 取消/除外
  - NONSTARTER_AS_DNF  : a horse that was frozen as a runner, is 取消/除外 on the result page, but the settlement filed
                         it under did_not_finish (競走中止). A 取消/除外 horse's combinations are refunded, so the
                         report adds the refund the settlement did not count (refund_missed_yen, 100 yen/combination)
  - PRE_FREEZE_LABEL   : a horse already out at the freeze (pred.scratched, or not among the ranked runners) filed as
                         did_not_finish (a label only: no ticket contains it, no money)
Missing inputs (no backfill yet, old predictions without active_runners) stay UNKNOWN, never guessed.
"""
from __future__ import annotations

import json
import re
from datetime import date, timedelta
from pathlib import Path

PROFILE = 'KM-LOCAL-INPUT-SKEW-v1.0-20261202'
KEY_RE = re.compile(r'^[A-Z]{3}_\d{2}$')
FIELDS = ('distance', 'surface', 'going', 'race_name')
NONSTART = ('取消', '除外')


def _j(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def _norm(v):
    return re.sub(r'\s+', ' ', v).strip() if isinstance(v, str) else v


def _combos(b):
    out = []
    for c in str(b or '').split('/'):
        nums = [int(x) for x in re.split(r'[-→>＞,\s]+', c.strip()) if x.isdigit()]
        if nums:
            out.append(nums)
    return out


def race_skew(pred, result, bf):
    """-> dict (no I/O). pred/result/bf may be None."""
    if not isinstance(bf, dict) or not isinstance(pred, dict):
        return {'status': 'UNKNOWN', 'reasons': [], 'diff': {}}
    race = pred.get('race') or {}
    hdr = bf.get('header') or {}
    reasons, diff = [], {}
    for k in FIELDS:
        a, b = _norm(race.get(k)), _norm(hdr.get(k))
        if a is None or b is None:
            continue
        if a != b:
            reasons.append(k.upper())
            diff[k] = [a, b]
    rows = [r for r in (bf.get('rows') or []) if isinstance(r, dict)]
    status = {}
    for r in rows:
        n = str(r.get('number') or '')
        if n.isdigit() and not str(r.get('order') or '').isdigit():
            status[int(n)] = str(r.get('lead') or '')
    frozen_scr = {int(x) for x in (pred.get('scratched') or []) if str(x).isdigit()}
    res = result if isinstance(result, dict) else {}
    pre = frozen_scr | {int(x) for x in (res.get('non_starters_pre_freeze') or []) if str(x).isdigit()}
    ranked = {r.get('no') for r in ((pred.get('prediction') or {}).get('ranking') or []) if isinstance(r, dict)}
    ranked = {int(x) for x in ranked if str(x).isdigit()}
    if ranked:   # a 取消/除外 horse that is not among the frozen runners was already out at the freeze
        pre |= {h for h, s in status.items() if s in NONSTART and h not in ranked}
    dnf = {int(x) for x in (res.get('did_not_finish') or []) if str(x).isdigit()}
    ar = pred.get('active_runners')
    if isinstance(ar, int) and rows:
        on_page = len(rows) - sum(1 for h, s in status.items() if s in NONSTART and h in pre)
        if ar != on_page:
            reasons.append('FIELD_SIZE')
            diff['field_size'] = [ar, on_page]
    as_dnf = sorted(h for h, s in status.items() if s in NONSTART and h in dnf and h not in pre)
    pre_lab = sorted(h for h, s in status.items() if s in NONSTART and h in dnf and h in pre)
    missed = 0
    if as_dnf:
        reasons.append('NONSTARTER_AS_DNF')
        diff['nonstarter_as_dnf'] = as_dnf
        for t in res.get('tickets') or []:
            missed += 100 * sum(1 for c in _combos(t.get('b')) if any(h in c for h in as_dnf))
    if pre_lab:
        reasons.append('PRE_FREEZE_LABEL')
        diff['pre_freeze_label'] = pre_lab
    return {'status': 'MATCH' if not reasons else 'MISMATCH', 'reasons': reasons, 'diff': diff,
            'refund_missed_yen': missed}


def _agg(rs):
    p = [r['pfs'] for r in rs if isinstance(r.get('pfs'), (int, float))]
    w = [r['win_hit'] for r in rs if r.get('win_hit') is not None]
    return {'races': len(rs), 'pfs_mean': round(sum(p) / len(p), 4) if p else None,
            'win_rate': round(sum(w) / len(w), 4) if w else None}


def day(day_dir, backfill_root=None):
    dd = Path(day_dir)
    bdir = Path(backfill_root) if backfill_root else dd.parent / 'backfill' / 'results'
    bdir = bdir / dd.name
    races = []
    for f in sorted(dd.glob('*.result.json')):
        key = f.name.split('.')[0]
        if not KEY_RE.match(key):
            continue
        res = _j(f)
        if not isinstance(res, dict) or not res.get('order'):
            continue
        e = race_skew(_j(dd / f'{key}.json'), res, _j(bdir / f'{key}.json'))
        e['race'] = key
        e['pfs'] = res.get('pfs') if isinstance(res.get('pfs'), (int, float)) else None
        e['win_hit'] = bool(res['win_hit']) if res.get('win_hit') is not None else None
        races.append(e)
    counts = {}
    for r in races:
        for x in r['reasons']:
            counts[x] = counts.get(x, 0) + 1
    known = [r for r in races if r['status'] != 'UNKNOWN']
    hard = [r for r in known if set(r['reasons']) - {'GOING', 'PRE_FREEZE_LABEL'}]
    clean = [r for r in known if r not in hard]
    return {'profile': PROFILE, 'day': dd.name, 'production_effect': 'NONE (evidence only)',
            'settled': len(races), 'compared': len(known), 'unknown': len(races) - len(known),
            'mismatch': sum(1 for r in known if r['status'] == 'MISMATCH'),
            'mismatch_rate_by_field': {k: round(v / len(known), 4) for k, v in sorted(counts.items())} if known else {},
            'reason_counts': counts,
            'refund_missed_yen': sum(r.get('refund_missed_yen') or 0 for r in races),
            'all': _agg(known), 'without_hard_mismatch': _agg(clean), 'hard_mismatch_only': _agg(hard),
            'races': races}


def md(o):
    f = lambda v: '—' if v is None else v
    L = [f"# {o['day']} 凍結出馬表と結果ページの入力一致（train-serving skew・証拠のみ）", '',
         f"- 精算済み {o['settled']}R、照合 {o['compared']}R（結果ページ未取得・旧形式 {o['unknown']}R）、不一致 {o['mismatch']}R。"
         + ('項目別：' + '、'.join(f'{k} {v}R' for k, v in sorted(o['reason_counts'].items())) if o['reason_counts'] else ''),
         f"- 取消・除外なのに競走中止として精算された組合せの返還漏れ：{o['refund_missed_yen']}円（PAPER 精算・券面・昇格判定は変えない）。",
         '- GOING（発走までの馬場状態の変化）と PRE_FREEZE_LABEL（凍結前の取消の表記だけ）は入力のずれとして数えない。', '',
         '| 区分 | R | PFS平均 | ◎単勝的中率 |', '|---|---|---|---|']
    for lab, k in (('照合済み全体', 'all'), ('入力のずれを除く', 'without_hard_mismatch'), ('入力のずれのみ', 'hard_mismatch_only')):
        a = o[k]
        L.append(f"| {lab} | {a['races']} | {f(a['pfs_mean'])} | {f(a['win_rate'])} |")
    ng = [r for r in o['races'] if r['status'] == 'MISMATCH']
    if ng:
        L += ['', '| レース | 項目 | 凍結 → 結果 | 返還漏れ |', '|---|---|---|---|']
        for r in ng:
            L.append(f"| {r['race']} | {' '.join(r['reasons'])} | "
                     f"{'; '.join(f'{k}: {v}' for k, v in r['diff'].items())} | {r.get('refund_missed_yen') or 0}円 |")
    return '\n'.join(L) + '\n'


def write_one(day_dir, backfill_root=None):
    o = day(day_dir, backfill_root)
    rv = Path(day_dir) / 'review'
    rv.mkdir(parents=True, exist_ok=True)
    (rv / 'input_skew.json').write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
    (rv / 'input_skew.md').write_text(md(o))
    return o


def write_daily(day_dir, backfill_root=None):
    """Today (usually UNKNOWN: the backfill copy arrives after midnight) and the previous day, now comparable."""
    dd = Path(day_dir)
    out = [write_one(dd, backfill_root)]
    try:
        prev = dd.parent / (date.fromisoformat(dd.name) - timedelta(days=1)).isoformat()
    except ValueError:
        prev = None
    if prev is not None and prev.is_dir():
        out.append(write_one(prev, backfill_root))
    return out


if __name__ == '__main__':
    import sys
    root = Path(sys.argv[1])
    tot = {'compared': 0, 'mismatch': 0, 'refund_missed_yen': 0, 'reason_counts': {}}
    for d in sorted(p for p in root.iterdir() if re.match(r'^\d{4}-\d{2}-\d{2}$', p.name)):
        o = day(d)
        for k in ('compared', 'mismatch', 'refund_missed_yen'):
            tot[k] += o[k]
        for k, v in o['reason_counts'].items():
            tot['reason_counts'][k] = tot['reason_counts'].get(k, 0) + v
    print(json.dumps(tot, ensure_ascii=False))
