"""B7 n325: KCP / KIEP common calibration-eligibility ledger (evidence only).

Drive source: KeibaMetrics_LOCAL_2026-11-26_全48R反省 P0-03 (read 2026-11-27): join the frozen components, the KRS
input/output and the result, and count per venue x distance band how many races / runners / events can actually be
used for calibration, and why the others cannot.  krs_calib.py reports only the overall error; calibration.py only
the strata that already have a usable row.  This ledger is the denominator side: every frozen race of the day.

Per race (<day>/<KEY>.json = frozen PAPER record, <day>/<KEY>.result.json or backfill/results/<day>/<KEY>.json,
<day>/formal/<KEY>.krs_prediction_utility.json + .krs_run_receipt.json):
  missing reasons (PAPER side):  NO_RANKING, NO_RESULT (not settled yet / no order), PWIN_MISSING (a runner without
      p_win), MARKET_MISSING (a runner without frozen win odds), FREEZE_MISMATCH (ticket_sha256 / saved_at differ, or
      settled at or before the freeze: possible leak; same rule as model_eligibility.py)
  missing reasons (KRS side):    KRS_NO_OUTPUT, KRS_NOT_EXECUTED (receipt status != EXECUTED), KRS_FIELD_SMALL (< 5
      runners after non-starters, krs_calib.py drops them), RESULT_SHORT (order < 5), and NO_RESULT / FREEZE_MISMATCH
  paper_ok = no PAPER reason, krs_ok = no KRS reason.  Events: win events = paper_ok races (one winner each), top-3
  events = 3 x paper_ok races, runners = horses of paper_ok races.
Strata: venue/band (calibration.dist_band: S <=1200, M <=1600, L).  status = ELIGIBLE when the paper-side runners
>= MIN_N and win events >= MIN_EVENTS (較正・検証運用条項 第12条, same thresholds as calibration.py), else UNCALIBRATED.
Missing inputs are counted, never filled.  Nothing here is read back by engine / KRS / tickets / MEC / the 60-point
cap / settle / forward_oos / auto_promote.
"""
from __future__ import annotations

import json
from datetime import date, timedelta
from pathlib import Path

from runtime.local_autopilot.calibration import DATE_RE, KEY_RE, MIN_EVENTS, MIN_N, _days_upto, _int, _j, dist_band

PROFILE = 'KM-LOCAL-B7-CALIB-ELIGIBILITY-v1.0-20261204'
KRS_MIN_FIELD = 5
PAPER_REASONS = ('NO_RANKING', 'NO_RESULT', 'PWIN_MISSING', 'MARKET_MISSING', 'FREEZE_MISMATCH')
KRS_REASONS = ('KRS_NO_OUTPUT', 'KRS_NOT_EXECUTED', 'KRS_FIELD_SMALL', 'RESULT_SHORT', 'NO_RESULT', 'FREEZE_MISMATCH')


def freeze_mismatch(rec, res):
    if not isinstance(rec, dict) or not isinstance(res, dict):
        return False
    if res.get('ticket_sha256') and rec.get('ticket_sha256') and res['ticket_sha256'] != rec['ticket_sha256']:
        return True
    if res.get('prediction_saved_at') and rec.get('saved_at') and res['prediction_saved_at'] != rec['saved_at']:
        return True
    if res.get('settled_at') and rec.get('saved_at') and str(res['settled_at']) <= str(rec['saved_at']):
        return True
    return False


def race_row(rec, res, backfill, krs_util, krs_receipt):
    """One race -> row with PAPER and KRS reasons (no I/O, inputs untouched)."""
    pred = (rec or {}).get('prediction') or {}
    rk = [x for x in (pred.get('ranking') or []) if x.get('no') is not None]
    res = res if isinstance(res, dict) else {}
    order = res.get('order') or (((backfill or {}).get('result')) or {}).get('order') or []
    gone = {_int(x) for x in (res.get('non_starters') or [])}
    mism = freeze_mismatch(rec, res) if res else False
    pr = []
    if not rk:
        pr.append('NO_RANKING')
    if not order:
        pr.append('NO_RESULT')
    runners = [x for x in rk if _int(x.get('no')) not in gone]
    if rk and any(x.get('p_win') is None for x in runners):
        pr.append('PWIN_MISSING')
    if rk and any(not x.get('win') for x in runners):
        pr.append('MARKET_MISSING')
    if mism:
        pr.append('FREEZE_MISMATCH')
    kr = []
    if not isinstance(krs_util, dict):
        kr.append('KRS_NO_OUTPUT')
    else:
        st = ((krs_receipt or {}).get('receipt') or {}).get('status') if isinstance(krs_receipt, dict) else None
        if st != 'EXECUTED':
            kr.append('KRS_NOT_EXECUTED')
        field = [s for s in (krs_util.get('summary') or []) if _int(s.get('horse_no')) not in gone]
        if len(field) < KRS_MIN_FIELD:
            kr.append('KRS_FIELD_SMALL')
    if not order:
        kr.append('NO_RESULT')
    elif len(order) < KRS_MIN_FIELD:
        kr.append('RESULT_SHORT')
    if mism:
        kr.append('FREEZE_MISMATCH')
    dist = (pred.get('race_cond') or {}).get('distance') or ((rec or {}).get('race') or {}).get('distance')
    return {'band': dist_band(dist), 'runners': len(runners), 'paper_reasons': pr, 'krs_reasons': kr,
            'paper_ok': not pr, 'krs_ok': not kr}


def day_rows(day_dir, backfill_root=None):
    dd = Path(day_dir)
    bdir = (Path(backfill_root) if backfill_root else dd.parent / 'backfill' / 'results') / dd.name
    rows = []
    for f in sorted(dd.glob('*.json')):
        key = f.name[:-5]
        if not KEY_RE.match(key):
            continue
        r = race_row(_j(f), _j(dd / f'{key}.result.json'), _j(bdir / f'{key}.json'),
                     _j(dd / 'formal' / f'{key}.krs_prediction_utility.json'),
                     _j(dd / 'formal' / f'{key}.krs_run_receipt.json'))
        r.update({'race': f'{dd.name}/{key}', 'venue': key[:3]})
        rows.append(r)
    return rows


def agg(rows):
    ok = [r for r in rows if r['paper_ok']]
    runners = sum(r['runners'] for r in ok)
    pc = {k: sum(k in r['paper_reasons'] for r in rows) for k in PAPER_REASONS}
    kc = {k: sum(k in r['krs_reasons'] for r in rows) for k in KRS_REASONS}
    return {'races': len(rows), 'paper_ok': len(ok), 'krs_ok': sum(r['krs_ok'] for r in rows),
            'runners': runners, 'win_events': len(ok), 'top3_events': 3 * len(ok),
            'paper_missing': {k: v for k, v in pc.items() if v}, 'krs_missing': {k: v for k, v in kc.items() if v},
            'status': 'ELIGIBLE' if runners >= MIN_N and len(ok) >= MIN_EVENTS else 'UNCALIBRATED'}


def summarize(rows, scope):
    g = {}
    for r in rows:
        g.setdefault(f"{r['venue']}/{r['band']}", []).append(r)
    st = {k: agg(v) for k, v in sorted(g.items())}
    return {'profile': PROFILE, 'scope': scope, 'all': agg(rows), 'strata': st,
            'eligible_strata': [k for k, v in st.items() if v['status'] == 'ELIGIBLE'],
            'thresholds': {'min_runners': MIN_N, 'min_win_events': MIN_EVENTS, 'krs_min_field': KRS_MIN_FIELD},
            'production_effect': 'NONE (evidence only; engine / KRS / tickets / MEC / settle unchanged)'}


def md(o):
    def fm(d):
        return '、'.join(f'{k} {v}' for k, v in d.items()) or '—'
    a = o['all']
    L = [f"# {o['scope']} 較正に使える数の台帳（KCP/KIEP 共通、証拠のみ）", '',
         f"- 凍結 {a['races']}R：PAPER で使える {a['paper_ok']}R（{a['runners']}頭・勝ちイベント {a['win_events']}・3着内イベント "
         f"{a['top3_events']}）、KRS で使える {a['krs_ok']}R。",
         f"- 使えない理由（PAPER）：{fm(a['paper_missing'])}／（KRS）：{fm(a['krs_missing'])}",
         f"- 第12条（{MIN_N}頭以上・勝ち{MIN_EVENTS}件以上）を満たす場×距離帯：{len(o['eligible_strata'])}/{len(o['strata'])}"
         f"（{', '.join(o['eligible_strata']) or 'なし'}）", '',
         '| 場/距離帯 | 凍結R | PAPER可 | 頭数 | 勝ち | KRS可 | PAPER欠損 | KRS欠損 | 状態 |', '|---|---|---|---|---|---|---|---|---|']
    for k, v in o['strata'].items():
        L.append(f"| {k} | {v['races']} | {v['paper_ok']} | {v['runners']} | {v['win_events']} | {v['krs_ok']} | "
                 f"{fm(v['paper_missing'])} | {fm(v['krs_missing'])} | {v['status']} |")
    L += ['', '- 距離帯 S≤1200・M≤1600・L>1600。欠損は数えるだけで埋めない。本番の指数・KRS・券面・MEC・60点上限・精算・昇格判定は変えない。']
    return '\n'.join(L) + '\n'


def write_one(day_dir, backfill_root=None):
    dd = Path(day_dir)
    rows = day_rows(dd, backfill_root)
    cum = [r for p in _days_upto(dd.parent, dd.name) for r in (rows if p == dd else day_rows(p, backfill_root))]
    o = {'day': summarize(rows, dd.name), 'cumulative': summarize(cum, f'〜{dd.name} 累計')}
    rv = dd / 'review'
    rv.mkdir(parents=True, exist_ok=True)
    (rv / 'calib_eligibility.json').write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
    (rv / 'calib_eligibility.md').write_text(md(o['day']) + '\n' + md(o['cumulative']))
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
