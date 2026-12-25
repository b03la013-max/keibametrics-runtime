"""B7 n272: EXT table-period comparison (evidence only).

Drive source: 【リメイク版#1】レース開催日一覧をスクレイピング【競馬AI開発】 (#12 00:00-01:04, 24:43-25:46; read
2026-11-23): how long a period the statistics tables are built from changes the model, so compare the period
lengths on a hold-out and keep the result reproducible (which source months went into the table).

What is measured.  ext_model.fit_weights builds the A/E tables from every start before
t_end = day - (fit + hold weeks), fits beta on the fit weeks and adopts only if the hold-out weeks improve.  Here the
same split is repeated with the TABLE rows (expectation + A/E cells) restricted to the last 12 months / 24 months /
all of the data before t_end (speed standards, fit weeks and hold-out weeks are identical across the three).  Per
window: hold-out top-3 log-loss of market_only (beta = 0), the current beta, and a candidate refit on the fit weeks
with that window's tables; plus the table rows, the source month list (YYYY-MM: starts) and its sha256.

Recorded only.  ext_model.fit_weights, the adopted beta, EXT_SHARE, the 29 registry, KRS, MEC, the 60-ticket cap,
tickets, settle, forward_oos and auto_promote never read this.  Choosing a table period is an Owner decision.
"""
from __future__ import annotations

import hashlib
import json
from collections import Counter
from datetime import date, timedelta

from runtime.local_autopilot import ext_model as em

PROFILE = 'KM-LOCAL-B7-TABLE-WINDOW-v1.0-20261204'
WINDOWS = (('M12', 12), ('M24', 24), ('ALL', None))
MIN_FIT, MIN_HOLD = 2000, 1000


def _months_back(iso, months):
    d = date.fromisoformat(iso)
    y, m = d.year, d.month - months
    while m <= 0:
        y, m = y - 1, m + 12
    return date(y, m, min(d.day, 28)).isoformat()


def month_list(rows):
    c = Counter(r['date'][:7] for r in rows)
    ml = [[k, c[k]] for k in sorted(c)]
    return ml, hashlib.sha256(json.dumps(ml, separators=(',', ':')).encode()).hexdigest()


def compare(races, day, names, current, weeks_fit=8, weeks_hold=4, windows=WINDOWS, refit=True,
            min_fit=MIN_FIT, min_hold=MIN_HOLD):
    d = date.fromisoformat(day)
    t_end = (d - timedelta(weeks=weeks_fit + weeks_hold)).isoformat()
    f_end = (d - timedelta(weeks=weeks_hold)).isoformat()
    rs = {k: v for k, v in races.items() if v['date'] < day}
    std = em._standards({k: v for k, v in rs.items() if v['date'] < t_end})
    rows, _ = em._rows(rs, std)
    out = {'profile': PROFILE, 'day': day, 'tables_before': t_end, 'fit': [t_end, f_end], 'hold': [f_end, day],
           'windows': {}, 'evidence_only': True}
    base = {k: 0.0 for k in names}
    for wname, months in windows:
        lo = _months_back(t_end, months) if months else ''
        train = [r for r in rows if lo <= r['date'] < t_end]
        ml, sha = month_list(train)
        w_out = {'months': months, 'table_from': lo or (ml[0][0] if ml else None), 'table_rows': len(train),
                 'source_months': ml, 'source_months_sha256': sha}
        exp = em.expectation(train)
        cells = em.accumulate(train, exp)

        def data(a, b):
            res = []
            for r in rows:
                if a <= r['date'] < b:
                    e = exp.get((r['venue'], min(r['pop'], 10), r['fband']))
                    if e:
                        c = em.components(cells, r)
                        res.append((e, {k: c[k][0] for k in names if k in c}, r['top3']))
            return res
        fd, hd = data(t_end, f_end), data(f_end, day)
        w_out.update(fit_rows=len(fd), hold_rows=len(hd))
        if len(fd) < min_fit or len(hd) < min_hold:
            w_out['status'] = 'TOO_FEW'
        else:
            ll = {'market_only': round(em._ll(hd, base), 6), 'current': round(em._ll(hd, current), 6)}
            if refit:
                wc, _ = em.fit(fd, names, current)
                ll['candidate'] = round(em._ll(hd, wc), 6)
            w_out.update(status='MEASURED', holdout_logloss=ll)
        out['windows'][wname] = w_out
    meas = {k: v for k, v in out['windows'].items() if v.get('status') == 'MEASURED'}
    if meas:
        key = 'candidate' if refit else 'current'
        best = min(sorted(meas, key=lambda k: k != 'ALL'), key=lambda k: meas[k]['holdout_logloss'][key])
        out['best_window'] = {'by': key, 'window': best,
                              'gap_vs_all': (round(meas[best]['holdout_logloss'][key]
                                                   - meas['ALL']['holdout_logloss'][key], 6) if 'ALL' in meas else None)}
    # identical windows (all data shorter than 12 months) are flagged, not hidden
    shas = [v['source_months_sha256'] for v in out['windows'].values()]
    out['identical_windows'] = len(set(shas)) < len(shas)
    return out


def render(o):
    L = [f'# EXT 表の期間比較（B7 n272・証拠のみ） {o["day"]}', '',
         f'表は {o["tables_before"]} より前、fit {o["fit"][0]}〜{o["fit"][1]}、hold-out {o["hold"][0]}〜{o["hold"][1]}（3期間で共通）。',
         '本番の重み・EXT・券面は変えない。表の期間の選択は Owner 判断。', '',
         '| 期間 | 表の行数 | 最初の月 | 月一覧 sha256 | fit行 | hold行 | 市場のみ | 現在の重み | 再推定 | 状態 |',
         '|---|---|---|---|---|---|---|---|---|---|']
    for k, v in o['windows'].items():
        ll = v.get('holdout_logloss') or {}
        first = v['source_months'][0][0] if v['source_months'] else '-'
        L.append(f'| {k} | {v["table_rows"]} | {first} | {v["source_months_sha256"][:12]} | {v["fit_rows"]} | '
                 f'{v["hold_rows"]} | {ll.get("market_only", "-")} | {ll.get("current", "-")} | '
                 f'{ll.get("candidate", "-")} | {v["status"]} |')
    if o.get('best_window'):
        b = o['best_window']
        L += ['', f'最小 logloss（{b["by"]}）：{b["window"]}（全期間との差 {b["gap_vs_all"]}）']
    if o.get('identical_windows'):
        L += ['', '注意：データが短く、期間の違う表が同じ月一覧になっている（比較の意味が薄い）。']
    return '\n'.join(L) + '\n'


def write(root, day, races, names, current, **kw):
    from pathlib import Path
    o = compare(races, day, names, current, **kw)
    d = Path(root) / 'ext_table_window'
    d.mkdir(parents=True, exist_ok=True)
    (d / f'{day}.json').write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
    (d / f'{day}.md').write_text(render(o))
    return o


def write_kaku(root, day, races, names, current, **kw):
    """B5 n395: the same hold-out with the passing orders of the six '角' venues read (hist_stats.official_corners), for
    the Owner decision OD-LOCAL-20261220-EXT-KAKU. `races` = hist_stats.load_sources(..., kaku=True). Serving already
    takes the positions from the card, so this reading is the one that matches it. Recorded only; compare with the
    'ALL' row of <day>.json, which uses the production reading."""
    from pathlib import Path
    o = compare(races, day, names, current, windows=(('ALL', None),), **kw)
    o['reading'] = 'KAKU'
    d = Path(root) / 'ext_table_window'
    d.mkdir(parents=True, exist_ok=True)
    (d / f'{day}_kaku.json').write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
    (d / f'{day}_kaku.md').write_text('「3角」の書き方の6場（大井・船橋・川崎・浦和・名古屋・佐賀）の通過順も読んだ場合。'
                                      f'{day}.md の ALL の行と比べる。\n\n' + render(o))
    return o


# Owner decision 2026-12-25 on OD-LOCAL-20261220-EXT-KAKU: "12/27 の比較で決める。決め方は今のうちに固定する".
# Fixed before the comparison is seen: the first refit on or after KAKU_DECIDE_FROM where BOTH the production
# reading (<day>.json) and the KAKU reading (<day>_kaku.json) are MEASURED on the same hold-out decides once:
# READ_KAKU only if the KAKU candidate hold-out log-loss of the ALL window is strictly lower (6 decimals);
# otherwise KEEP_CURRENT. Any TOO_FEW / missing / different hold-out -> INCONCLUSIVE and the next refit decides.
KAKU_DECIDE_FROM = '2026-12-27'
KAKU_DECISION_PROFILE = 'KM-LOCAL-OD-EXT-KAKU-DECISION-RULE-v1.0-20261225'


def decide_kaku(prod, kaku):
    out = {'profile': KAKU_DECISION_PROFILE, 'od': 'OD-LOCAL-20261220-EXT-KAKU', 'day': (prod or {}).get('day'),
           'decision': 'INCONCLUSIVE', 'final': False}
    if not prod or not kaku or prod.get('day') != kaku.get('day') or (prod.get('day') or '') < KAKU_DECIDE_FROM:
        out['reason'] = 'NO_PAIR_OR_BEFORE_DECIDE_FROM'
        return out
    a, b = (prod.get('windows') or {}).get('ALL') or {}, (kaku.get('windows') or {}).get('ALL') or {}
    if prod.get('hold') != kaku.get('hold') or a.get('status') != 'MEASURED' or b.get('status') != 'MEASURED':
        out['reason'] = 'NOT_MEASURED_OR_DIFFERENT_HOLDOUT'
        return out
    pa, pb = (a.get('holdout_logloss') or {}).get('candidate'), (b.get('holdout_logloss') or {}).get('candidate')
    if pa is None or pb is None:
        out['reason'] = 'NO_CANDIDATE_LOGLOSS'
        return out
    out.update(hold=prod.get('hold'), current_reading_logloss=pa, kaku_reading_logloss=pb,
               hold_rows={'current': a.get('hold_rows'), 'kaku': b.get('hold_rows')}, final=True,
               decision='READ_KAKU' if round(pb, 6) < round(pa, 6) else 'KEEP_CURRENT')
    return out
