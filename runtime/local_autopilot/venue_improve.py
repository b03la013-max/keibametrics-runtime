"""Per-race reflection -> per-venue improvement (Owner 上濵さん 2026-11-29 18:54 「各レース1つずつやって個別競馬場の
個別レースの精度を上げるためにやってるので、全レース1つずつやらせなさい。また永続的に実施させなさい」).

Every race already gets its own post-result review (review/<KEY>.review.json: P0/P1/P2 proposals with the venue /
distance band / surface scope, first material failure). Until now the improvement side only used the day's TOTAL
(auto_candidates from daily_summary priorities, auto_promote judged on all venues together). This module adds,
every race day after settlement, without Owner approval (Owner 2026-11-28 23:37 「改善は承認無しで」):

  1. RACE LEDGER  review/race_improvements.{json,md}: one line per race — result, PFS of what was delivered, the
     first failure, each P0/P1/P2 proposal, the same-budget families that address it and the candidates already
     comparing them, and the method delivered at that venue.
  2. VENUE CANDIDATES  for each venue, the proposals of its own races over the last 14 days are counted; the most
     frequent P1 drives up to 1 new candidate per venue per day (same family grid as auto_candidates), registered
     before its first eligible day in <data root>/venue_promotion.json. At most 4 evaluating per venue.
  3. VENUE ADOPTION  for each venue, every candidate (fixed, generated, venue's own) is compared with what that
     venue receives now, on that venue's races only, after the candidate's first eligible day:
        >= 60 races; PFS higher; PFS without the largest payout higher; hit races not fewer; and PFS higher in
        BOTH halves (earlier / later races) — the split check guards against one lucky week.
     The best one becomes that venue's delivered 60 points from the next day (auto_promote.active_variant with the
     venue). PROBATION: after 60 races under it, reverted to the all-venue method when its PFS without the largest
     payout is below the all-venue method on those races; the candidate can return only on races after the revert.
Same 60 points, same budget; the 29 indices, KRS, MEC, 三布告 and the purchase policy are untouched.
Rollback: KM_LOCAL_VENUE_PROMOTION=0 (prediction ignores venue variants) or delete <data root>/venue_promotion.json.
"""
from __future__ import annotations

import json
import os
from datetime import date, datetime, timedelta
from pathlib import Path

PROFILE = 'KM-LOCAL-VENUE-IMPROVE-v1.0-20261129'
FIRST_ELIGIBLE = '2026-11-30'
MIN_RACES = 60
LOOKBACK_DAYS = 14
MAX_EVALUATING_PER_VENUE = 4
VENUE_JA = {'OBI': '帯広', 'MON': '門別', 'MOR': '盛岡', 'MIZ': '水沢', 'URA': '浦和', 'FUN': '船橋', 'OOI': '大井',
            'KAW': '川崎', 'KNZ': '金沢', 'KAS': '笠松', 'NGY': '名古屋', 'SON': '園田', 'HIM': '姫路', 'KOC': '高知',
            'SAG': '佐賀'}


def enabled():
    return os.environ.get('KM_LOCAL_VENUE_PROMOTION', '1') != '0'


def path(root):
    return Path(root) / 'venue_promotion.json'


def load(root):
    try:
        return json.loads(path(root).read_text())
    except (OSError, ValueError):
        return {'profile': PROFILE, 'venues': {}, 'candidates': {}, 'history': []}


def _save(root, st):
    st['profile'] = PROFILE
    path(root).write_text(json.dumps(st, ensure_ascii=False, indent=1) + '\n')


def active_for(root, race_date, venue):
    """The venue's own delivered variant on race_date, or None (then the all-venue method applies)."""
    if not enabled() or not venue:
        return None
    a = (load(root).get('venues') or {}).get(venue, {}).get('active')
    return a if a and str(race_date) >= a['effective_from'] else None


def _load(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


# ------------------------------------------------------------------ 1. race ledger
def race_ledger(root, day):
    from runtime.local_autopilot import auto_candidates, auto_promote
    from runtime.local_autopilot import formal_mix
    dd = Path(root) / day
    try:   # settle the delivered 60 points of each race with the same code the promotion rules use
        mix = {r['key']: r for r in formal_mix.races(root, since=datetime.fromisoformat(day + 'T00:00:00+09:00'))
               if r['day'] == day}
    except Exception:
        mix = {}
    fe = {r.get('race'): r for r in ((_load(dd / 'review' / 'formal_eval.json') or {}).get('races') or [])}
    try:   # which indices saw / missed the 1st-3rd horse (race_diag, Owner 2026-12-01)
        from runtime.local_autopilot import race_diag
        diag = race_diag.day(root, day)
    except Exception:
        diag = {'races': {}}
    try:   # a budget series in effect cuts the delivered 60 points; the replay of the 60 points alone is not the
        # delivered ticket (12/10: 30R flagged P0 only because B6_ALL30 started that day)
        from runtime.local_autopilot import auto_policy
        bp = auto_policy.active_on(auto_policy.load(root), 'budget', day)
        budget_on = bool(bp) and bp.get('series') == 'B6_ALL30'
    except Exception:
        budget_on = False
    cands = auto_promote.candidates(root)
    vst = load(root)
    fam_of = {}
    for cid, (variant, _) in cands.items():
        fam_of.setdefault(str(variant).split(':')[1] if str(variant).startswith('GEN:') else variant, []).append(cid)
    rows = []
    for rp in sorted((dd / 'review').glob('*.review.json')):
        rv = _load(rp) or {}
        key = rp.name.split('.')[0]
        venue = key.split('_')[0]
        sm = _load(dd / 'formal' / f'{key}.summary.json') or {}
        res = _load(dd / f'{key}.result.json') or {}
        va = active_for(root, day, venue)
        ga = auto_promote.active_variant(root, day)
        dv = (va or ga or {}).get('variant') or auto_promote.CHAMPION
        # the OFFICIAL settlement first: what formal_eval settled for the delivered revision (Rev2 where it took
        # effect, else Rev1) — the same numbers as the daily report (ChatGPT 11/29 P0-01: 15 races differed)
        e = fe.get(key) or {}
        off = (e.get('check10_vs_rev1') or {}).get('rev2' if e.get('revision') == 2 else 'rev1')
        x = (mix.get(key) or {}).get(dv)
        if budget_on:   # the live budget cut (B6_ALL30) applies after the 60 points: compare like with like
            x = (mix.get(key) or {}).get('B6x' + dv)
        if off:
            live = {'invest': off['invest'], 'payout': off['payout'], 'pfs': off.get('pfs'), 'source': 'formal_eval'}
        elif x:
            live = {'invest': x[0], 'payout': x[1], 'pfs': round(100 * x[1] / x[0], 1) if x[0] else 0.0, 'source': 'replay'}
        else:
            live = {}
        if off and x and (off['invest'], off['payout']) != (x[0], x[1]):
            live['replay_mismatch'] = {'replay_invest': x[0], 'replay_payout': x[1], 'variant': dv}
        props = []
        for p in rv.get('proposals') or []:
            fams = auto_candidates.PRIORITY_FAMILIES.get(p.get('id'), [])
            props.append({'tier': p.get('tier'), 'id': p.get('id'), 'title': p.get('title'), 'families': fams,
                          'comparing': sorted({c for f in fams for c in fam_of.get(f, [])})})
        rows.append({'race': key, 'venue': venue, 'race_no': rv.get('race_no'), 'scope': rv.get('scope'),
                     'order': (res.get('order') or [])[:3], 'invest': live.get('invest'), 'payout': live.get('payout'),
                     'pfs': live.get('pfs'), 'settlement_source': live.get('source'),
                     'replay_mismatch': live.get('replay_mismatch'), 'first_failure': rv.get('first_material_failure'), 'proposals': props,
                     'delivered': (va or ga or {}).get('candidate') or 'R54_60', 'venue_specific': bool(va),
                     'no_bet': bool(sm.get('no_bet')), 'diag': (diag.get('races') or {}).get(key)})
    n_rev = len(rows)
    try:   # called-off races (ABANDONED / RESULT_UNAVAILABLE) have no review and do not make the day incomplete
        qq = (_load(dd / 'queue.json') or {}).get('races') or {}
    except AttributeError:
        qq = {}
    off = {k for k, x in qq.items() if x.get('status') in ('ABANDONED', 'RESULT_UNAVAILABLE')}
    n_sum = sum(1 for p in (dd / 'formal').glob('*.summary.json') if p.name.split('.')[0] not in off) \
        if (dd / 'formal').exists() else 0
    out = {'profile': PROFILE, 'day': day, 'races': rows, 'reviews': n_rev, 'formal_races': n_sum,
           'replay_mismatches': [r['race'] for r in rows if r.get('replay_mismatch')],
           'complete': n_rev >= n_sum, 'not_reproduced': diag.get('not_reproduced') or [], 'called_off': sorted(off)}
    (dd / 'review').mkdir(exist_ok=True)
    (dd / 'review' / 'race_improvements.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n')
    (dd / 'review' / 'race_improvements.md').write_text(ledger_md(out))
    return out


def ledger_md(led):
    warn = []
    if not led.get('complete', True):
        warn.append(f"- **注意：反省 {led.get('reviews')}R／正式 {led.get('formal_races')}R（未完。次の周回で作り直す）**")
    if led.get('called_off'):
        warn.append(f"- 中止・結果なし（成績から除外、券は全額返還）：{len(led['called_off'])}R（{'・'.join(led['called_off'])}）")
    if led.get('not_reproduced'):
        warn.append(f"- **P0：指数の再計算が配信順位を再現しないレース {len(led['not_reproduced'])}R（{'・'.join(led['not_reproduced'])}）**")
    if led.get('replay_mismatches'):
        warn.append(f"- **P0：再計算と正式精算が食い違うレース {len(led['replay_mismatches'])}R（{'・'.join(led['replay_mismatches'])}）**")
    L = [f"## 全レース個別の反省と改善の接続（{led['day']}）", ''] + warn + ['',
         '各レースの P0/P1/P2 を、その競馬場の改善案（同じ60点）に1件ずつつなぎます。承認不要・永続。', '',
         '| レース | 着順 | 投資 | 払戻 | PFS | 最初の断線 | 反省（P0/P1/P2） | 指数の診断（1〜3着） | 改善の打ち手 | 配信方式 |',
         '|---|---|---|---|---|---|---|---|---|---|']
    for r in led['races']:
        pr = '<br>'.join(f"{p['tier']} {p['id'].split(':', 1)[-1]}" for p in r['proposals']) or '—'
        fx = '<br>'.join(('・'.join(p['families']) or '測定のみ') + (f"（比較中 {len(p['comparing'])}案）" if p['comparing'] else '')
                         for p in r['proposals']) or '—'
        L.append(f"| {VENUE_JA.get(r['venue'], r['venue'])}{r['race_no'] or r['race'].split('_')[-1]}R | "
                 f"{'-'.join(str(x) for x in r['order']) or '—'} | {r['invest'] if r['invest'] is not None else '—'} | "
                 f"{r['payout'] if r['payout'] is not None else '—'} | {r['pfs'] if r['pfs'] is not None else '—'} | "
                 f"{r['first_failure'] or '—'} | {pr} | {_diag_line(r.get('diag'))} | {fx} | {r['delivered']}{'（場別）' if r['venue_specific'] else ''} |")
    return '\n'.join(L) + '\n'


def _diag_line(d):
    try:
        from runtime.local_autopilot import race_diag
        return race_diag.line(d)
    except Exception:
        return '—'


# ------------------------------------------------------------------ 2. venue candidates
def _venue_priorities(root, today, venue):
    d0 = (date.fromisoformat(today) - timedelta(days=LOOKBACK_DAYS - 1)).isoformat()
    cnt = {}
    for dd in sorted(Path(root).glob('20??-??-??')):
        if not (d0 <= dd.name <= today):
            continue
        for rp in (dd / 'review').glob(f'{venue}_*.review.json'):
            for p in (_load(rp) or {}).get('proposals') or []:
                if p.get('tier') == 'P1':
                    cnt[p['id']] = cnt.get(p['id'], 0) + 1
    return sorted(cnt.items(), key=lambda x: -x[1])


def generate(root, today, venues):
    from runtime.local_autopilot import auto_candidates, auto_promote, formal_mix
    st = load(root)
    used_global = {v for v, _ in auto_promote.candidates(root).values()}
    nxt = (date.fromisoformat(today) + timedelta(days=1)).isoformat()
    new = []
    for v in venues:
        mine = [c for c in st['candidates'].values() if c['venue'] == v]
        if sum(c['status'] == 'EVALUATING' for c in mine) >= MAX_EVALUATING_PER_VENUE:
            continue
        used = used_global | {c['variant'] for c in mine}
        done = False
        try:   # the index that most often dragged this venue's 1st/2nd horses (race_diag) -> neutralise it at this venue
            from runtime.local_autopilot import kiep, race_diag
            for idx, n in race_diag.venue_drag(root, today, v):
                if n < 3 or idx not in kiep.INDEX_IDS:
                    break
                name = formal_mix.gen_name('IDXABL', drop=kiep.INDEX_IDS.index(idx))
                if name in used:
                    continue
                cid = f"V{len(st['candidates']) + 1:03d}-{v}-IDXABL-{idx.replace('/', '')}"
                st['candidates'][cid] = {'venue': v, 'variant': name, 'family': 'IDXABL',
                                         'params': {'drop': kiep.INDEX_IDS.index(idx)}, 'status': 'EVALUATING',
                                         'registered_at': datetime.now().astimezone().isoformat(),
                                         'first_eligible_post': nxt + 'T00:00:00+09:00',
                                         'origin': {'day': today, 'priority': f'DRAG:{idx}', 'count_14d': n}}
                new.append(cid)
                used.add(name)
                break
        except Exception:
            pass
        if sum(c['status'] == 'EVALUATING' for c in st['candidates'].values() if c['venue'] == v) >= MAX_EVALUATING_PER_VENUE:
            continue
        for pid, n in _venue_priorities(root, today, v):
            for fam in auto_candidates.PRIORITY_FAMILIES.get(pid, []):
                for params in auto_candidates.FAMILY_GRID.get(fam, []):
                    name = formal_mix.gen_name(fam, **params)
                    if name in used:
                        continue
                    cid = f"V{len(st['candidates']) + 1:03d}-{v}-{fam}-" + '-'.join(f'{k}{x}' for k, x in sorted(params.items()))
                    st['candidates'][cid] = {'venue': v, 'variant': name, 'family': fam, 'params': params,
                                             'status': 'EVALUATING', 'registered_at': datetime.now().astimezone().isoformat(),
                                             'first_eligible_post': nxt + 'T00:00:00+09:00',
                                             'origin': {'day': today, 'priority': pid, 'count_14d': n}}
                    new.append(cid)
                    done = True
                    break
                if done:
                    break
            if done:
                break
    _save(root, st)
    return new


# ------------------------------------------------------------------ 3. venue adoption
def _agg(rows, name):
    from runtime.local_autopilot import auto_promote
    return auto_promote._agg(rows, name)


def compare(rows, cand, champ, budget=None):
    c, h = _agg(rows, cand), _agg(rows, champ)
    half = len(rows) // 2
    a1, b1 = _agg(rows[:half], cand), _agg(rows[:half], champ)
    a2, b2 = _agg(rows[half:], cand), _agg(rows[half:], champ)
    checks = {'races': len(rows) >= MIN_RACES, 'same_budget': abs(c['points_per_race'] - h['points_per_race']) <= 0.5,
              'pfs': c['pfs'] > h['pfs'], 'pfs_ex_top1': c['pfs_ex_top1'] > h['pfs_ex_top1'],
              'hits': c['hit_races'] >= h['hit_races'], 'both_halves': a1['pfs'] > b1['pfs'] and a2['pfs'] > b2['pfs']}
    out = {'candidate': c, 'champion': h}
    if budget == 'B6_ALL30':   # delivered 30-point cut must also be better (ChatGPT 12/12 P0-02, as auto_promote)
        br = [r for r in rows if 'B6x' + cand in r and 'B6x' + champ in r]
        checks['delivered_budget_rows'] = bool(br) and len(br) == len(rows)   # no partial matched sample (n407, #808)
        if br:
            bc, bh = _agg(br, 'B6x' + cand), _agg(br, 'B6x' + champ)
            checks['delivered_budget_pfs'] = bc['pfs'] > bh['pfs']
            checks['delivered_budget_pfs_ex_top1'] = bc['pfs_ex_top1'] > bh['pfs_ex_top1']
            out['delivered_budget'] = {'series': budget, 'candidate': bc, 'champion': bh, 'races': len(br)}
    out.update(checks=checks, passes=all(checks.values()))
    return out


def decide(root, today, rows=None):
    """-> {venue: record}. rows: formal_mix.races rows (all venues, post order)."""
    from runtime.local_autopilot import auto_promote, formal_mix
    st = load(root)
    if rows is None:
        rows = formal_mix.races(root, since=datetime.fromisoformat(FIRST_ELIGIBLE + 'T00:00:00+09:00'))
    ga = auto_promote.active_variant(root, today)
    global_variant = (ga or {}).get('variant') or auto_promote.CHAMPION
    nxt = (date.fromisoformat(today) + timedelta(days=1)).isoformat()
    pool = {cid: (v, fd) for cid, (v, fd) in auto_promote.candidates(root).items()}
    out = {}
    for venue in sorted({r['key'].split('_')[0] for r in rows}):
        vs = st['venues'].setdefault(venue, {'active': None, 'blocked': {}})
        vr = [r for r in rows if r['key'].split('_')[0] == venue]
        rec = {'venue': venue, 'day': today, 'action': 'KEEP', 'races': len(vr)}
        a = vs.get('active')
        champ = global_variant
        if a:
            rs = [r for r in vr if r['day'] >= a['effective_from'] and a['variant'] in r and global_variant in r]
            cmpd = compare(rs, a['variant'], global_variant, budget=auto_promote.budget_series_on(root, today))
            rec.update(action='PROBATION', candidate=a['candidate'], races=len(rs))
            db = cmpd.get('delivered_budget')   # also judged at the delivered 30-point cut (ChatGPT 12/13 P0-08)
            if len(rs) >= MIN_RACES and (cmpd['candidate']['pfs_ex_top1'] < cmpd['champion']['pfs_ex_top1']
                                         or (db and db['candidate']['pfs_ex_top1'] < db['champion']['pfs_ex_top1'])):
                vs['active'] = None
                vs['blocked'][a['candidate']] = nxt
                rec.update(action='REVERT', effective_from=nxt)
                a = None
            else:
                champ = a['variant']
        if rec['action'] != 'REVERT':
            mine = {cid: (c['variant'], c['first_eligible_post'][:10]) for cid, c in st['candidates'].items()
                    if c['venue'] == venue and c['status'] == 'EVALUATING'}
            best = None
            for cid, (variant, fd) in {**pool, **mine}.items():
                if a and cid == a['candidate']:
                    continue
                start = max(FIRST_ELIGIBLE, fd, vs['blocked'].get(cid, ''), a['effective_from'] if a else '')
                rs = [r for r in vr if r['day'] >= start and variant in r and champ in r]
                cmpd = compare(rs, variant, champ, budget=auto_promote.budget_series_on(root, nxt))
                if len(rs) >= MIN_RACES // 2:
                    rec.setdefault('evaluated', {})[cid] = {'races': len(rs), 'pfs': cmpd['candidate']['pfs'],
                                                            'champion_pfs': cmpd['champion']['pfs'], 'passes': cmpd['passes']}
                if cmpd['passes'] and (best is None or cmpd['candidate']['pfs_ex_top1'] > best[2]['candidate']['pfs_ex_top1']):
                    best = (cid, variant, cmpd)
            if best:
                vs['active'] = {'candidate': best[0], 'variant': best[1], 'effective_from': nxt, 'promoted_on': today,
                                'replaced': (a or {}).get('candidate')}
                rec.update(action='ADOPT', candidate=best[0], variant=best[1], effective_from=nxt)
        for cid, c in st['candidates'].items():   # retire a venue candidate after 2x the sample without adoption
            if c['venue'] == venue and c['status'] == 'EVALUATING':
                n = sum(1 for r in vr if r['day'] >= c['first_eligible_post'][:10])
                if n >= 2 * MIN_RACES and (vs.get('active') or {}).get('candidate') != cid:
                    c.update(status='RETIRED', retired_on=today)
        if rec['action'] in ('ADOPT', 'REVERT'):
            st['history'] = (st.get('history') or [])[-200:] + [{k: rec[k] for k in rec if k != 'evaluated'}]
        out[venue] = rec
    st['last_decision'] = {'day': today, 'venues': {v: r['action'] for v, r in out.items()}}
    _save(root, st)
    return out


def md(recs, new):
    L = ['### 競馬場ごとの改善（全レース個別の反省から・承認不要）', '']
    for v, r in sorted(recs.items()):
        nm = VENUE_JA.get(v, v)
        if r['action'] == 'ADOPT':
            L.append(f"- **{nm}：場別採用** {r['candidate']}（{r['effective_from']} から{nm}の60点に使う）")
        elif r['action'] == 'REVERT':
            L.append(f"- **{nm}：場別の取り消し** {r['candidate']}（{r['effective_from']} から全場共通の方式に戻す）")
        elif r['action'] == 'PROBATION':
            L.append(f"- {nm}：場別方式 {r['candidate']} を試用中（{r['races']}R）")
        else:
            ev = r.get('evaluated') or {}
            top = sorted(ev.items(), key=lambda x: -x[1]['pfs'])[:1]
            L.append(f"- {nm}：{r['races']}R 計測中" + (f"（最良 {top[0][0]} {top[0][1]['pfs']}% 対 配信 {top[0][1]['champion_pfs']}%、{top[0][1]['races']}R）" if top else ''))
    for cid in new:
        L.append(f"- 新しい場別の改善案：{cid}")
    return '\n'.join(L) + '\n'
