"""MODEL-COMPARISON-ELIGIBLE flag per settled formal race (B5 監査・記録の基盤; Drive 精読 n46,
01_ケイバメトリクス_Family_Canonical_Rationalization_v1.2-CANDIDATE_R3-HF1).

Evidence only: the production indices, ranking, KRS, MEC, the 60-point cap, the tickets, forward_oos and auto_promote
are untouched. The report says which races a model comparison *should* drop (silent missing of a base index, KRS not
executed, a freeze/settle mismatch that could leak) and shows the day's PFS / ◎ win rate with and without them, so a
reviewer can see whether those races move a comparison. Nothing here removes a race from any official tally.

Reasons (a race is eligible when it has none):
  - INDEX_UNRESOLVED : full29.numeric_coverage has unresolved or RULED-HOLD cells, or full_numerical_closure is false
  - CORE_INDEX_FLAT  : a core ability index (CORE) has one value for every runner (silently neutral: no separation)
  - INDEX_FLAT_MANY  : >= FLAT_MANY ability indices are flat (TRI/CCI/BVIg-L are often flat because the 競馬ブック
                       comment / pedigree source is absent; 11/01-12/01 data: 0-3 flat in 98.9% of races, then 6+)
  - KRS_NOT_EXECUTED : formal/<KEY>.krs_run_receipt.json missing or status != EXECUTED
  - FREEZE_MISMATCH  : result.ticket_sha256 / prediction_saved_at differ from the frozen prediction, or the race was
                       settled at or before the prediction was saved (possible leak)
Missing inputs stay UNKNOWN; a race without full29 is reported as INDEX_UNKNOWN (not eligible, not guessed).
"""
from __future__ import annotations

import json
import re
from pathlib import Path

PROFILE = 'KM-LOCAL-MODEL-ELIGIBILITY-v1.0-20261202'
RISK = {'RSI', 'W-AKI', 'P2-AKI', 'P3-AKI'}
DIAG = {'DCR', 'OPI-V', 'PRI', 'DRS', 'URP'}
CORE = ('HPI-L', 'CFIg-L', 'RFIg-L', 'SRI-L', 'T3I-L', 'F3S-L')
FLAT_MANY = 5
KEY_RE = re.compile(r'^[A-Z]{3}_\d{2}$')


def _j(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def flat_indices(full29):
    """Ability indices (not RISK / DIAG) with a single value for every runner (>= 2 runners)."""
    rs = [r for r in (full29.get('runners') or []) if isinstance(r, dict)]
    if len(rs) < 2:
        return []
    req = full29.get('required_indices') or sorted({k for r in rs for k in (r.get('indices') or {})})
    out = []
    for k in req:
        if k in RISK or k in DIAG:
            continue
        vals = {(r.get('indices') or {}).get(k) for r in rs}
        if len(vals) == 1:
            out.append(k)
    return out


def race_eligibility(pred, full29, krs_receipt, result):
    """-> {'eligible': bool, 'reasons': [...], 'flat': [...]} (no I/O)."""
    reasons = []
    flat = []
    if not isinstance(full29, dict):
        reasons.append('INDEX_UNKNOWN')
    else:
        nc = full29.get('numeric_coverage') or {}
        if (nc.get('unresolved_count') or 0) > 0 or (nc.get('ruled_hold_count') or 0) > 0 \
                or full29.get('full_numerical_closure') is False:
            reasons.append('INDEX_UNRESOLVED')
        flat = flat_indices(full29)
        if any(k in flat for k in CORE):
            reasons.append('CORE_INDEX_FLAT')
        if len(flat) >= FLAT_MANY:
            reasons.append('INDEX_FLAT_MANY')
    st = (((krs_receipt or {}).get('receipt') or {}).get('status')) if isinstance(krs_receipt, dict) else None
    if st != 'EXECUTED':
        reasons.append('KRS_NOT_EXECUTED')
    if isinstance(pred, dict) and isinstance(result, dict):
        mism = False
        if result.get('ticket_sha256') and pred.get('ticket_sha256') and result['ticket_sha256'] != pred['ticket_sha256']:
            mism = True
        if result.get('prediction_saved_at') and pred.get('saved_at') and result['prediction_saved_at'] != pred['saved_at']:
            mism = True
        if result.get('settled_at') and pred.get('saved_at') and str(result['settled_at']) <= str(pred['saved_at']):
            mism = True
        if mism:
            reasons.append('FREEZE_MISMATCH')
    return {'eligible': not reasons, 'reasons': reasons, 'flat': flat}


def _mean(xs):
    xs = [x for x in xs if isinstance(x, (int, float))]
    return (round(sum(xs) / len(xs), 4), len(xs)) if xs else (None, 0)


def _agg(rs):
    pfs, n = _mean([r.get('pfs') for r in rs])
    wins = [r['win_hit'] for r in rs if r.get('win_hit') is not None]
    return {'races': len(rs), 'pfs_mean': pfs, 'pfs_n': n,
            'win_rate': round(sum(wins) / len(wins), 4) if wins else None}


def day(day_dir):
    dd = Path(day_dir)
    races = []
    for f in sorted(dd.glob('*.result.json')):
        key = f.name.split('.')[0]
        if not KEY_RE.match(key):
            continue
        res = _j(f)
        if not isinstance(res, dict) or not res.get('order'):
            continue
        pred = _j(dd / f'{key}.json')
        e = race_eligibility(pred, _j(dd / 'formal' / f'{key}.full29.json'),
                             _j(dd / 'formal' / f'{key}.krs_run_receipt.json'), res)
        e['race'] = key
        e['pfs'] = res.get('pfs') if isinstance(res.get('pfs'), (int, float)) else None
        e['win_hit'] = bool(res['win_hit']) if res.get('win_hit') is not None else None
        races.append(e)
    counts = {}
    for r in races:
        for x in r['reasons']:
            counts[x] = counts.get(x, 0) + 1
    ok = [r for r in races if r['eligible']]
    ng = [r for r in races if not r['eligible']]
    return {'profile': PROFILE, 'day': dd.name, 'production_effect': 'NONE (evidence only)',
            'rule': {'core': list(CORE), 'flat_many': FLAT_MANY},
            'settled': len(races), 'eligible': len(ok), 'reason_counts': counts,
            'all': _agg(races), 'eligible_only': _agg(ok), 'ineligible_only': _agg(ng), 'races': races}


def md(o):
    f = lambda v: '—' if v is None else v
    L = [f"# {o['day']} モデル比較の適格性（MODEL-COMPARISON-ELIGIBLE・証拠のみ）", '',
         f"- 精算済み {o['settled']}R のうち適格 {o['eligible']}R。比較から外す理由："
         + ('、'.join(f'{k} {v}R' for k, v in sorted(o['reason_counts'].items())) or 'なし'),
         f"- 基準：中核指数（{'/'.join(o['rule']['core'])}）のどれかが全頭同値、能力系指数の全頭同値が"
         f"{o['rule']['flat_many']}本以上、指数の未解決・保留、KRS 未実行、凍結と精算の不一致。券面・正式集計・昇格判定は変えない。", '',
         '| 区分 | R | PFS平均 | ◎単勝的中率 |', '|---|---|---|---|']
    for lab, k in (('精算済み全体', 'all'), ('適格のみ', 'eligible_only'), ('不適格のみ', 'ineligible_only')):
        a = o[k]
        L.append(f"| {lab} | {a['races']} | {f(a['pfs_mean'])} | {f(a['win_rate'])} |")
    ng = [r for r in o['races'] if not r['eligible']]
    if ng:
        L += ['', '| レース | 理由 | 全頭同値の指数 |', '|---|---|---|']
        for r in ng:
            L.append(f"| {r['race']} | {' '.join(r['reasons'])} | {' '.join(r['flat']) or '—'} |")
    return '\n'.join(L) + '\n'


def write_daily(day_dir):
    o = day(day_dir)
    rv = Path(day_dir) / 'review'
    rv.mkdir(parents=True, exist_ok=True)
    (rv / 'model_eligibility.json').write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
    (rv / 'model_eligibility.md').write_text(md(o))
    return o
