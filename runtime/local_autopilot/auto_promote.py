"""Automatic promotion / demotion of pre-registered same-budget ticket variants (Owner 2026-11-21 20:00 JST
「作って下さい」 for the proposal of 19:59: reflections -> improvements applied automatically, with safeguards).

Rules (fixed before any decision; changing them needs the Owner; 2026-11-22 21:31 Owner: generated candidates
from auto_candidates.py join the list, and challengers keep being judged while a variant is promoted):
  * Only PRE-REGISTERED candidates that are complete same-budget ticket sets built from the signed formal
    summary are eligible (formal_mix variants: C13 MIX_P2BOX20, C15 MIX_WAXIS_TRIO, C22 KEEP_MEC_TRIO20,
    C24 W_PLUS_TOP2POP_60, C28 CORE_LAYER_60 from 2026-11-22). Same races, same 60 points, official payouts.
  * PROMOTE when, on >= 100 races after the candidate's first eligible post (and after any earlier demotion):
      candidate PFS > champion PFS, candidate PFS without the single largest payout > champion's,
      candidate hit races >= champion's, and in >= 2 venues with >= 12 races each the candidate PFS is higher
      while no venue with >= 12 races is worse by more than 30 points.
    Several qualify -> the one with the highest PFS without the largest payout.
    From decisions on 2026-12-15 (Owner 2026-12-14): also the 90% paired bootstrap interval of the PFS
    difference must lie above 0 (SIGNIF_FROM / significance_check).
    From decisions on 2026-12-20 (Owner 2026-12-19): also the race-day-block lower bound of the PFS difference at
    5% / 17 judgements must lie above 0 (LOOKS_FROM / looks_check).
    From decisions on 2026-12-20 (Owner 2026-12-20): also compared on >= 10 race days (DAYS_FROM / MIN_DAYS).
  * The promoted variant becomes the delivered (and signed) recommendation from the NEXT race day.
  * PROBATION: after >= 100 races under the promoted variant, if its PFS AND its PFS without the largest
    payout are both below the signed R54_60 cap (the original champion) on those races -> automatic DEMOTION
    to R54_60 from the next race day; the candidate may qualify again only on races after the demotion.
  * Every decision is appended to output/auto_promotion.json and sent with the daily report.
The 29 indices, KRS, MEC, the 60-ticket cap size and the purchase policy (recommendation only) are untouched.
"""
from __future__ import annotations

import json
from datetime import date, datetime, timedelta
from pathlib import Path

PROFILE = 'KM-LOCAL-AUTO-PROMOTION-v1.0-20261121'
CHAMPION = 'R54_60'
MIN_RACES = 100
MIN_VENUE_RACES = 12
MIN_VENUES = 2
VENUE_WORSE_LIMIT = 30.0
REPO = Path(__file__).resolve().parents[2]
CANDIDATES = {   # id -> (formal_mix variant, prereg file)
    'C13-FORMAL-MIX-P2BOX20': ('MIX_P2BOX20', 'KM_LOCAL_FORWARD_OOS_PREREG_20261118_R5.json'),
    'C15-FORMAL-MIX-WAXIS-TRIO': ('MIX_WAXIS_TRIO', 'KM_LOCAL_FORWARD_OOS_PREREG_20261118_R5.json'),
    'C22-KEEP-MEC-TRIO20': ('KEEP_MEC_TRIO20', 'KM_LOCAL_FORWARD_OOS_PREREG_20261120_R8.json'),
    'C24-W-PLUS-TOP2POP-SAME-BUDGET': ('W_PLUS_TOP2POP_60', 'KM_LOCAL_FORWARD_OOS_PREREG_20261120_R9.json'),
    'C28-CORE-LAYER-60': ('CORE_LAYER_60', 'KM_LOCAL_FORWARD_OOS_PREREG_20261122_R12.json'),
    'C29-KRS-CAP-60': ('GEN:KRSCAP:mode=1', 'KM_LOCAL_FORWARD_OOS_PREREG_20261125_R13.json'),
    'C30-KRS-CAP-TEMPERED-60': ('GEN:KRSCAP:mode=1:t=165', 'KM_LOCAL_FORWARD_OOS_PREREG_20261127_R14.json'),
    'C31-W-PLUS-KRS-TOP1-60': ('GEN:KRSW:n=1', 'KM_LOCAL_FORWARD_OOS_PREREG_20261128_R15.json'),
    'C32-SCTP-TRIO10-60': ('GEN:TRIOPROT:k=6', 'KM_LOCAL_FORWARD_OOS_PREREG_20261129_R16.json'),
    'C33-SCTP-TRIO20-60': ('GEN:TRIOPROT:k=12', 'KM_LOCAL_FORWARD_OOS_PREREG_20261129_R16.json'),
    'C34-SCTP-TRIO30-60': ('GEN:TRIOPROT:k=18', 'KM_LOCAL_FORWARD_OOS_PREREG_20261129_R16.json'),
    'C35-G008-PLUS-KRS1-P20-60': ('GEN:KRSW:m=3:n=1:p=20', 'KM_LOCAL_FORWARD_OOS_PREREG_20261203_R17.json'),
    'C37-STATRANK-OWN-60': ('GEN:STATRANK:v=0', 'KM_LOCAL_FORWARD_OOS_PREREG_20261205_R18.json'),
    'C38-STATRANK-BENTER-60': ('GEN:STATRANK:v=1', 'KM_LOCAL_FORWARD_OOS_PREREG_20261205_R18.json'),
    'C39-EXCL-STAT-K3-60': ('GEN:EXCL:k=3', 'KM_LOCAL_FORWARD_OOS_PREREG_20261208_R19.json'),
    'C40-PYR-VAR-60': ('GEN:PYR:v=0', 'KM_LOCAL_FORWARD_OOS_PREREG_20261216_R20.json'),
    'C41-PYR-FIXED136-60': ('GEN:PYR:v=1', 'KM_LOCAL_FORWARD_OOS_PREREG_20261216_R20.json'),
    'C42-STATPL-A-60': ('GEN:STATPL:arm=0', 'KM_LOCAL_FORWARD_OOS_PREREG_20261216_R21.json'),
    'C43-STATPYR-A-60': ('GEN:STATPYR:arm=0', 'KM_LOCAL_FORWARD_OOS_PREREG_20261216_R21.json'),
    'C46-PYR2-PAPERCOLS-60': ('GEN:PYR2:v=0', 'KM_LOCAL_FORWARD_OOS_PREREG_20261216_R22.json'),
    'C47-KRSF-SWITCH-60': ('GEN:KRSF:v=0', 'KM_LOCAL_FORWARD_OOS_PREREG_20261216_R23.json'),
}
# Owner-decided promotions (not automatic). Applied once into the state: the variant becomes the delivered one from
# effective_from, replacing whatever is active. Probation uses the pre-registered revert rule of the candidate.
# Rollback: delete the entry (or set 'withdrawn': True) and set output/auto_promotion.json 'active' back.
OWNER_PROMOTIONS = [
    {'candidate': 'C24-W-PLUS-TOP2POP-SAME-BUDGET', 'variant': 'W_PLUS_TOP2POP_60', 'effective_from': '2026-11-27',
     'decided_at': '2026-11-26T23:00:00+09:00', 'owner_words': 'Aでよろしく／それでもC24に切替',
     'decision_profile': 'KM_LOCAL_FORWARD_OOS_DECISION_20261126_C24.json',
     # prereg R9: revert if PFS excluding top-1 falls below the R54_60 replay over the next 100 races
     'revert_rule': 'PFS_EX_TOP1'},
]


def _apply_owner(st, owner=None):
    owner = OWNER_PROMOTIONS if owner is None else owner
    done = st.setdefault('owner_applied', [])
    for o in owner:
        tag = f"{o['candidate']}@{o['effective_from']}"
        if o.get('withdrawn') or tag in done:
            continue
        prev_a = st.get('active')
        prev = (prev_a or {}).get('candidate')
        st['active'] = {'previous': {k: v for k, v in prev_a.items() if k != 'previous'} if prev_a else None,
                        'candidate': o['candidate'], 'variant': o['variant'], 'effective_from': o['effective_from'],
                        'promoted_on': o['decided_at'][:10], 'by': 'OWNER', 'revert_rule': o.get('revert_rule')}
        st.setdefault('blocked_until', {}).pop(o['candidate'], None)
        st['history'] = (st.get('history') or [])[-100:] + [{
            'decided_at': o['decided_at'], 'day': o['decided_at'][:10], 'action': 'OWNER_PROMOTE',
            'candidate': o['candidate'], 'variant': o['variant'], 'effective_from': o['effective_from'],
            'replaced': prev, 'owner_words': o.get('owner_words')}]
        done.append(tag)
    return st


def candidates(root):
    """-> {id: (variant, first_eligible_day)}: the fixed pre-registered candidates + the generated ones still
    being evaluated (auto_candidates.json in the data root, registered before their first eligible day)."""
    out = {}
    for cid, (variant, prereg) in CANDIDATES.items():
        try:
            p = json.loads((REPO / 'profiles' / prereg).read_text())
        except (OSError, ValueError):
            continue
        out[cid] = (variant, p['first_eligible_post'][:10])
    try:
        g = json.loads((Path(root) / 'auto_candidates.json').read_text())
        for cid, c in (g.get('candidates') or {}).items():
            if c.get('status') == 'EVALUATING':
                out[cid] = (c['variant'], c['first_eligible_post'][:10])
    except (OSError, ValueError, KeyError):
        pass
    return out


def state_path(root):
    return Path(root) / 'auto_promotion.json'


def load_state(root):
    try:
        st = json.loads(state_path(root).read_text())
    except (OSError, ValueError):
        st = {'profile': PROFILE, 'active': None, 'history': [], 'blocked_until': {}}
    return _apply_owner(st)


def active_variant(root, race_date, venue=None):
    """-> {'candidate', 'variant', 'effective_from'} applied on race_date, or None (R54_60). With a venue, a variant
    adopted for that venue alone (venue_improve, Owner 2026-11-29) comes first."""
    if venue:
        try:
            from runtime.local_autopilot import venue_improve
            va = venue_improve.active_for(root, race_date, venue)
            if va:
                return dict(va, scope_venue=venue)
        except Exception:
            pass
    st = load_state(root)
    a = st.get('active')
    if a and str(race_date) >= a['effective_from']:
        return a
    return _as_of(st, race_date)


def _as_of(st, race_date):
    """The variant that was delivered on race_date, from the decision history (an automatic PROMOTE did not keep the
    'previous' entry until 2026-11-29, so a look-back to the day before a promotion fell to R54_60: ChatGPT 11/29 P0-01)."""
    cur = None
    for h in st.get('history') or []:
        if not h.get('effective_from') or str(race_date) < h['effective_from']:
            continue
        if h.get('action') in ('PROMOTE', 'OWNER_PROMOTE'):
            cur = {'candidate': h['candidate'], 'variant': h['variant'], 'effective_from': h['effective_from']}
        elif h.get('action') == 'DEMOTE':
            cur = None
    a = st.get('active')
    p = (a or {}).get('previous')
    if cur is None and p and str(race_date) >= p['effective_from']:
        return p
    return cur


def _agg(rows, name):
    v = [r[name] for r in rows]
    inv, pay = sum(x[0] for x in v), sum(x[1] for x in v)
    vs = sorted(v, key=lambda x: -x[1])
    inv_x, pay_x = sum(x[0] for x in vs[1:]), sum(x[1] for x in vs[1:])
    return {'races': len(v), 'invest': inv, 'payout': pay, 'pfs': round(100 * pay / inv, 2) if inv else 0.0,
            'pfs_ex_top1': round(100 * pay_x / inv_x, 2) if inv_x else 0.0,
            'hit_races': sum(1 for x in v if x[2]), 'points_per_race': round(sum(x[3] for x in v) / len(v), 1) if v else 0}


def budget_series_on(root, day):
    """'B6_ALL30' when that point-reducing series is delivered on `day` (auto_policy), else None."""
    try:
        from runtime.local_autopilot import auto_policy
        a = auto_policy.active(auto_policy.load(root), 'budget', day)
        return a.get('series') if a else None
    except Exception:
        return None


def compare(rows, cand, champ, budget=None):
    c, h = _agg(rows, cand), _agg(rows, champ)
    venues = {}
    for v in sorted({r['key'].split('_')[0] for r in rows}):
        rs = [r for r in rows if r['key'].split('_')[0] == v]
        if len(rs) >= MIN_VENUE_RACES:
            a, b = _agg(rs, cand), _agg(rs, champ)
            venues[v] = {'races': len(rs), 'candidate_pfs': a['pfs'], 'champion_pfs': b['pfs']}
    better = [v for v, x in venues.items() if x['candidate_pfs'] > x['champion_pfs']]
    much_worse = [v for v, x in venues.items() if x['candidate_pfs'] < x['champion_pfs'] - VENUE_WORSE_LIMIT]
    ok = {'races': len(rows) >= MIN_RACES,
          'same_budget': abs(c['points_per_race'] - h['points_per_race']) <= 0.5,
          'pfs': c['pfs'] > h['pfs'], 'pfs_ex_top1': c['pfs_ex_top1'] > h['pfs_ex_top1'],
          'hits': c['hit_races'] >= h['hit_races'], 'venues_better': len(better) >= MIN_VENUES,
          'no_venue_much_worse': not much_worse}
    out = {'candidate': c, 'champion': h, 'venues': venues, 'venues_better': better, 'venues_much_worse': much_worse}
    if budget == 'B6_ALL30':
        # what is delivered is the 30-point cut, so the candidate must also win there (ChatGPT 12/12 P0-02:
        # C29 won at 60 points over 107R but lost 20.8 pt at 30 points over 915R)
        br = [r for r in rows if 'B6x' + cand in r and 'B6x' + champ in r]
        # every compared race must carry both 30-point cuts: a partial matched sample does not pass (Drive 精読 n407,
        # Astra LOCAL CP012 / #808: 2 of 60 rows passed the venue rule; 12/21 all 1,199 rows carry both, no change)
        ok['delivered_budget_rows'] = bool(br) and len(br) == len(rows)
        if br:
            bc, bh = _agg(br, 'B6x' + cand), _agg(br, 'B6x' + champ)
            ok['delivered_budget_pfs'] = bc['pfs'] > bh['pfs']
            ok['delivered_budget_pfs_ex_top1'] = bc['pfs_ex_top1'] > bh['pfs_ex_top1']
            out['delivered_budget'] = {'series': budget, 'candidate': bc, 'champion': bh, 'races': len(br)}
    out.update(checks=ok, passes=all(ok.values()))
    return out


# Owner 2026-12-14 21時台「３足す」(OD-LOCAL-20261210-PROMOTE-SIGNIF): from decisions made on SIGNIF_FROM a candidate
# is PROMOTED only if, besides the checks above, the 90% paired race-level bootstrap interval of its PFS difference
# against what is delivered lies entirely above 0 (multiplicity.paired, B=400, seeded by the decision day).
# Demotion and the variant already promoted are unchanged. Rollback: set SIGNIF_FROM = '9999-12-31'.
SIGNIF_FROM = '2026-12-15'
SIGNIF_RULE = 'CI90_LOWER_GT_0'


def significance_check(rows, cand, champ, seed, stats=None):
    if not stats or stats.get('ci90') is None:
        try:
            from runtime.local_autopilot import multiplicity
            stats = multiplicity.paired(rows, cand, champ, seed=seed)
        except Exception:   # no evidence of significance -> not significant (never promotes by error)
            return False
    ci = stats.get('ci90')
    return bool(ci) and ci[0] > 0


# Owner 2026-12-19「足す」(OD-LOCAL-20261219-PROMOTE-LOOKS): the same candidate is judged every night, so from decisions
# made on LOOKS_FROM a candidate is PROMOTED only if, besides all the checks above, the lower bound of its PFS difference
# resampled by race day at 5% / multiplicity.LOOKS_DIV (17) lies above 0. Demotion, the variant already promoted, the
# venue adoptions (venue_improve) and the budget series (auto_policy) are unchanged.
# Rollback: set LOOKS_FROM = '9999-12-31'.
LOOKS_FROM = '2026-12-20'
LOOKS_RULE = 'DAY_BLOCK_LOWER_5PCT_DIV17_GT_0'


def looks_check(rows, cand, champ, seed, block=None):
    if not block or block.get('lower_fixed_looks') is None:
        try:
            from runtime.local_autopilot import multiplicity
            block = multiplicity.day_block(rows, cand, champ, seed=seed)
        except Exception:   # no evidence -> not promoted
            return False
    lo = block.get('lower_fixed_looks')
    return lo is not None and lo > 0


# Owner 2026-12-20「足す」(OD-LOCAL-20261220-PROMOTE-MINDAYS): with few race days the race-day lower bound above is easily
# positive (no-difference simulation: 15.5% at 3 days, 6.0% at 4, 2.2% at 10), so from decisions made on DAYS_FROM a
# candidate is PROMOTED only if it was also compared with the delivered version on >= MIN_DAYS race days. Demotion, the
# variant already promoted, the venue adoptions and the budget series are unchanged. Rollback: DAYS_FROM = '9999-12-31'.
DAYS_FROM = '2026-12-20'
MIN_DAYS = 10
DAYS_RULE = 'RACE_DAYS_GE_10'


def days_check(rows, cand, champ):
    return len({r.get('day') for r in rows if r.get('day') and cand in r and champ in r}) >= MIN_DAYS


def _rows(root, since):
    from runtime.local_autopilot import formal_mix
    return formal_mix.races(root, since=since)


def rows_after_day(rows, today):
    """Record only (HQ3_LOCAL_CP032 P0): how many rows in a decision window ran after the decision day (str(day) > today)."""
    return sum(1 for r in rows if str((r or {}).get('day', '')) > str(today))


def decide(root, today, rows_fn=None):
    """Run after the day's settlement. Returns the decision record (also appended to the state)."""
    rows_fn = rows_fn or _rows
    st = load_state(root)
    nxt = (date.fromisoformat(today) + timedelta(days=1)).isoformat()
    rec = {'decided_at': datetime.now().astimezone().isoformat(), 'day': today}
    a = st.get('active')
    champ_variant = CHAMPION
    if a:   # probation of the promoted variant against the original champion on its own races
        since = datetime.fromisoformat(a['effective_from'] + 'T00:00:00+09:00')
        rows = [r for r in rows_fn(root, since) if a['variant'] in r]
        cmpd = compare(rows, a['variant'], CHAMPION, budget=budget_series_on(root, today))
        rec.update(action='PROBATION', candidate=a['candidate'], races=len(rows), detail=cmpd,
                   rows_after_day=rows_after_day(rows, today))   # record only (HQ3_LOCAL_CP032 P0)

        def _worse(c_, h_):
            ex = c_['pfs_ex_top1'] < h_['pfs_ex_top1']
            return ex if a.get('revert_rule') == 'PFS_EX_TOP1' else (c_['pfs'] < h_['pfs'] and ex)
        demote_met = len(rows) >= MIN_RACES and _worse(cmpd['candidate'], cmpd['champion'])
        db = cmpd.get('delivered_budget')
        if db and len(rows) >= MIN_RACES and _worse(db['candidate'], db['champion']):
            # also at the delivered 30-point cut (ChatGPT 12/13 P0-08: C29 helps at 60 points, loses after the cut)
            demote_met = True
            rec['probation_delivered_budget_worse'] = True
        # record only (Drive 精読 n331, ChatGPT 12/02 反省「detail.checks 全 true なのに PROBATION」): under probation
        # detail.checks is the promotion-style comparison for reference; the decision is demote_met alone
        rec['probation'] = {'demote_rule': ('PFS_EX_TOP1' if a.get('revert_rule') == 'PFS_EX_TOP1'
                                            else 'PFS_AND_PFS_EX_TOP1_BELOW_' + CHAMPION),
                            'min_races': MIN_RACES, 'races': len(rows), 'demote_met': bool(demote_met),
                            'status': 'DEMOTE' if demote_met else ('KEEP_PROMOTED' if len(rows) >= MIN_RACES
                                                                  else 'KEEP_PROMOTED_UNDER_MIN_RACES'),
                            'note': 'detail.checks は昇格条件の形での比較（参考）。試用中の判定は降格条件 demote_met だけ'}
        if demote_met:
            st['active'] = None
            st.setdefault('blocked_until', {})[a['candidate']] = nxt
            rec.update(action='DEMOTE', effective_from=nxt)
            a = None
        else:
            champ_variant = a['variant']
    if rec.get('action') != 'DEMOTE':
        # challengers are compared with what is delivered now (the promoted variant, or R54_60), on races after
        # both their first eligible day and the current variant's start (Owner 2026-11-22 21:31)
        best = None
        for cid, (variant, first_day) in candidates(root).items():
            if a and cid == a['candidate']:
                continue
            start = max(first_day, st.get('blocked_until', {}).get(cid, '0000-00-00'), a['effective_from'] if a else '')
            rows = [r for r in rows_fn(root, datetime.fromisoformat(start + 'T00:00:00+09:00'))
                    if variant in r and champ_variant in r]
            cmpd = compare(rows, variant, champ_variant, budget=budget_series_on(root, nxt))
            rec.setdefault('evaluated', {})[cid] = {'races': len(rows), 'passes': cmpd['passes'], 'checks': cmpd['checks'],
                                                    'candidate': cmpd['candidate'], 'champion': cmpd['champion'],
                                                    'venues': cmpd['venues'], 'against': champ_variant,
                                                    'delivered_budget': cmpd.get('delivered_budget')}
            # record only (Drive HQ3_LOCAL_CP032 2026-12-26 P0: a replay after the next day settles let next-day races into
            # the decision): races in the window that ran after the decision day; the rule above still counts them
            rec['evaluated'][cid]['rows_after_day'] = rows_after_day(rows, today)
            try:   # B5 n254/n255: evidence; the rules below read only ci90 and day_block.lower_fixed_looks
                from runtime.local_autopilot import multiplicity
                rec['evaluated'][cid]['stats'] = multiplicity.paired(rows, variant, champ_variant, seed=today)
                rec['evaluated'][cid]['stats']['sign'] = multiplicity.sign_consistency(rows, variant, champ_variant)
                rec['evaluated'][cid]['stats']['ticket_change'] = multiplicity.ticket_change(rows, variant, champ_variant)
                rec['evaluated'][cid]['stats']['day_block'] = multiplicity.day_block(rows, variant, champ_variant, seed=today)
                rec['evaluated'][cid]['stats']['day_effect'] = multiplicity.day_effect(rows, variant, champ_variant, seed=today)
            except Exception as exc:
                rec['evaluated'][cid]['stats'] = {'error': f'{type(exc).__name__}:{str(exc)[:80]}'}
            if today >= SIGNIF_FROM:   # Owner 2026-12-14「足す」(OD-LOCAL-20261210-PROMOTE-SIGNIF)
                sig = significance_check(rows, variant, champ_variant, today, rec['evaluated'][cid].get('stats'))
                rec['evaluated'][cid]['checks']['significant_ci90'] = sig
                cmpd['passes'] = bool(cmpd['passes'] and sig)
                rec['evaluated'][cid]['passes'] = cmpd['passes']
            if today >= LOOKS_FROM:   # Owner 2026-12-19「足す」(OD-LOCAL-20261219-PROMOTE-LOOKS)
                lk = looks_check(rows, variant, champ_variant, today,
                                 (rec['evaluated'][cid].get('stats') or {}).get('day_block'))
                rec['evaluated'][cid]['checks']['day_block_looks17'] = lk
                cmpd['passes'] = bool(cmpd['passes'] and lk)
                rec['evaluated'][cid]['passes'] = cmpd['passes']
            if today >= DAYS_FROM:   # Owner 2026-12-20「足す」(OD-LOCAL-20261220-PROMOTE-MINDAYS)
                dk = days_check(rows, variant, champ_variant)
                rec['evaluated'][cid]['checks']['race_days_10'] = dk
                cmpd['passes'] = bool(cmpd['passes'] and dk)
                rec['evaluated'][cid]['passes'] = cmpd['passes']
            if cmpd['passes'] and (best is None or cmpd['candidate']['pfs_ex_top1'] > best[2]['candidate']['pfs_ex_top1']):
                best = (cid, variant, cmpd)
        try:   # B5 n255: k candidates judged today -> Bonferroni / Holm (evidence only)
            from runtime.local_autopilot import multiplicity
            rec['multiplicity'] = multiplicity.summarize({c: e.get('stats') or {} for c, e in (rec.get('evaluated') or {}).items()})
        except Exception as exc:
            rec['multiplicity'] = {'error': f'{type(exc).__name__}:{str(exc)[:80]}'}
        if best:
            if a:
                rec['replaced'] = a['candidate']
            st['active'] = {'candidate': best[0], 'variant': best[1], 'effective_from': nxt, 'promoted_on': today,
                            'previous': {k: v for k, v in a.items() if k != 'previous'} if a else None}
            rec.update(action='PROMOTE', candidate=best[0], variant=best[1], effective_from=nxt)
        elif not a:
            rec.update(action='KEEP_CHAMPION')
    st['profile'] = PROFILE
    st['last_decision'] = rec
    if rec['action'] in ('PROMOTE', 'DEMOTE'):
        st['history'] = (st.get('history') or [])[-100:] + [{k: rec[k] for k in rec if k not in ('evaluated', 'detail', 'multiplicity')}]
    state_path(root).write_text(json.dumps(st, ensure_ascii=False, indent=1) + '\n')
    return rec


def apply_to_cap(capped, ranking, roles, signed_tickets, market_order, promo, krs=None, abl_src=None):
    """Replace the capped recommendation by the promoted variant (BEFORE /final, so it is signed)."""
    from runtime.local_autopilot import formal_mix
    summ = {'ranking': [str(x) for x in ranking], 'roles': {str(k): v for k, v in roles.items()},
            'tickets': capped['tickets'], 'signed_final_tickets': signed_tickets, '_market_order': market_order,
            '_krs': formal_mix.krs_view(krs), '_abl_src': abl_src,
            '_jracls': (abl_src or {}).get('jracls'), '_narcls': (abl_src or {}).get('narcls'),
            '_stat': (abl_src or {}).get('stat'),
            '_statpl': (abl_src or {}).get('statpl'), '_paper_aki': (abl_src or {}).get('paper_aki') or {},
            '_statwin': (abl_src or {}).get('statwin') or {}}
    gen_audit = None
    if str(promo['variant']).startswith('GEN:'):
        # n470 (record only, Drive 精読 12/27 HQ3_LOCAL_CP033 L33Guard): formal_mix.variants() silently returns R54_60
        # when the generator raises, and STATRANK returns its base when the model order is missing, so the cap was
        # labelled as the promoted candidate while R54 was delivered. Same tickets as before; the audit says which ran.
        fixed = formal_mix._fixed_variants(summ)
        try:
            vt = formal_mix.gen_variant(summ, promo['variant'], fixed['R54_60'])
            err = None
        except Exception as e:
            vt, err = fixed['R54_60'], type(e).__name__
        try:   # GUARD03 (Drive 12/27): an audit failure must not drop the tickets already generated
            gen_audit = generator_audit(summ, promo['variant'], vt, fixed['R54_60'], err)
        except Exception as e:
            gen_audit = {'variant': promo['variant'], 'error': err, 'audit_error': type(e).__name__,
                         'fallback': 'exception' if err else 'unaudited', 'executed': None}
    else:
        vt = formal_mix.variant_of(summ, promo['variant'])
    if summ.get('_krsf_choice'):   # C47: which arm was used and why (structure or fallback), kept with the cap
        capped = dict(capped, krsf_choice=summ['_krsf_choice'])
    by_key = {(str(t.get('bet_type')), tuple(str(x) for x in t['selection'])): t for t in signed_tickets}
    out = []
    for bt, sel in vt:
        t = by_key.get((bt, tuple(str(x) for x in sel)))
        out.append(dict(t, stake=100) if t else {'bet_type': bt, 'selection': [str(x) for x in sel], 'stake': 100,
                                                 'source': f"AUTO_PROMOTED:{promo['candidate']}"})
    new = dict(capped, tickets=out, kept_count=len(out), kept_investment=100 * len(out),
               auto_promotion={'profile': PROFILE, **promo}, champion_r54_60_tickets=capped['tickets'])
    if gen_audit is not None:
        new['promotion_generator_audit'] = gen_audit
    try:   # n426 (record only): which champion tickets the promoted variant dropped, by their R54 priority
        new['displaced_audit'] = displaced_audit(capped['tickets'], out, ranking)
    except Exception as e:  # never blocks the cap
        new['displaced_audit'] = {'error': type(e).__name__}
    new.pop('sha256', None)
    return new


def generator_audit(summ, variant, vt, r54, err):
    """GAP n470 (record only): did the promoted generated variant really run, or did it fall back to R54_60?
    fallback = exception (the generator raised) / stat_missing (STATRANK/EXCL without the model order or the MEC) /
    None. stat_roster_ok: the model order is exactly the field, no duplicates (L33Guard's input check), not enforced."""
    fam = str(variant).split(':')[1] if ':' in str(variant) else ''
    norm = lambda x: [(str(b), tuple(str(h) for h in sel)) for b, sel in x]
    rec = {'variant': variant, 'family': fam, 'error': err, 'fallback': 'exception' if err else None,
           'equal_to_r54': norm(vt) == norm(r54)}
    if fam in ('STATRANK', 'EXCL'):
        st = summ.get('_stat') or {}
        arm = 'both' if (fam == 'EXCL' or str(variant).endswith('v=1')) else 'own'
        order = st.get(arm)
        field = [str(x) for x in summ.get('ranking') or []]
        ok = (isinstance(order, (list, tuple)) and len(order) == len(field) and len(set(field)) == len(field)
              and all(type(h) is int and h >= 1 for h in order) and {str(h) for h in order} == set(field))
        rec.update(stat_arm=arm, stat_n=len(order) if isinstance(order, (list, tuple)) else 0, field_n=len(field),
                   stat_roster_ok=ok)
        if not err and (not order or not summ.get('signed_final_tickets')):
            rec['fallback'] = 'stat_missing'
    elif not err and fam in ('TRIOPROT', 'WPLUS'):
        # n477（Drive 精読 HQ3_FAMILY_GUARD03 G03venue、B10、記録のみ）：場別候補の市場入力が空・一部・不正かを分ける。
        # _market_order は欠測で [] を返し得るので、基準券と同じ券が出ても市場入力が揃っていたとは限らない。券面は不変。
        try:
            from runtime.local_autopilot.formal_mix import parse_gen
            params = parse_gen(variant)[1]
        except (ValueError, TypeError):
            params = {}
        if fam == 'TRIOPROT' or params.get('add', 0) > 0:
            pops = summ.get('_market_order') or []
            field = [str(x) for x in summ.get('ranking') or []]
            valid = (isinstance(pops, (list, tuple)) and all(type(h) is int and h > 0 for h in pops)
                     and len(set(pops)) == len(pops) and len(set(field)) == len(field)
                     and {str(h) for h in pops} <= set(field))
            if not valid or not pops or len(pops) != len(field):
                reason = 'INVALID' if not valid else ('PARTIAL' if pops else 'EMPTY')
                rec.update(market_gap=reason, market_n=len(pops) if isinstance(pops, (list, tuple)) else 0,
                           field_n=len(field))
                if fam == 'WPLUS' and reason == 'EMPTY':      # TRIOPROT は市場なしでも三連複の保護を足せる
                    rec['fallback'] = 'market_missing'
    rec['executed'] = rec['fallback'] is None
    return rec


def displaced_audit(champion, promoted, ranking):
    """GAP n426 (Drive 精読 12/22, HQ3_LOCAL_CP021 L21_RETAIN / 司令部22 P1-01 名古屋2R・7R): the added-head variants
    (w_plus_market) keep the FIRST tickets of the 60-point cap in MEC (array) order and drop its tail, so a ticket the
    R54 priority (tier, rank sum, MEC order — cap_tickets) ranks high can be dropped while a low-priority one stays.
    Record only: for every champion ticket missing from the delivered set, its position in that priority order and
    tier, and how many kept champion tickets rank BELOW it (priority inversions). Tickets are not changed."""
    tier = {'CORE': 0, 'PROTECTION': 1, 'TAIL': 2}
    pos = {str(h): i for i, h in enumerate(ranking or [])}
    key = lambda t: (str(t.get('bet_type')), tuple(str(x) for x in t.get('selection') or []))
    order = sorted(range(len(champion)), key=lambda i: (tier.get(str(champion[i].get('mec_tier')), 3),
                                                        sum(pos.get(str(x), 99) for x in champion[i].get('selection') or []), i))
    prio = {key(champion[i]): p for p, i in enumerate(order)}
    have = {key(t) for t in promoted}
    kept_prio = sorted(prio[k] for k in prio if k in have)
    rows = []
    for i in order:
        t = champion[i]
        k = key(t)
        if k in have:
            continue
        p = prio[k]
        rows.append({'bet_type': k[0], 'selection': list(k[1]), 'priority_pos': p, 'mec_pos': i,
                     'tier': t.get('mec_tier'), 'kept_below_n': sum(1 for q in kept_prio if q > p)})
    return {'rule': 'R54 priority = (tier, rank sum, MEC order)', 'champion_n': len(champion),
            'displaced_n': len(rows), 'inverted_n': sum(1 for r in rows if r['kept_below_n'] > 0),
            'core_displaced_n': sum(1 for r in rows if r['tier'] == 'CORE'),
            'trifecta_displaced_n': sum(1 for r in rows if r['bet_type'] == 'TRIFECTA'), 'displaced': rows}


def md(rec):
    a = rec.get('action')
    head = {'PROMOTE': f"自動昇格：{rec.get('candidate')}（{rec.get('effective_from')}から配信券面に採用"
                       + (f"、{rec['replaced']} と交代" if rec.get('replaced') else '') + '）',
            'DEMOTE': f"自動降格：{rec.get('candidate')} → 元の60点（{rec.get('effective_from')}から）",
            'PROBATION': f"昇格中の {rec.get('candidate')} を監視中（{rec.get('races')}R）",
            'KEEP_CHAMPION': '昇格条件を満たす候補なし（現行の60点を継続）'}.get(a, a)
    L = [f'## 自動改善の判定（{rec.get("day")}）', '', head, '']
    pb = rec.get('probation')
    if pb:
        L += [f"- 試用中の判定：{pb['status']}（降格条件 {pb['demote_rule']}、{pb['races']}R／最低 {pb['min_races']}R、"
              f"降格条件{'成立' if pb['demote_met'] else '不成立'}）。detail.checks は昇格条件の形での参考比較で、"
              "試用中の継続・降格には使わない", '']
    for cid, e in (rec.get('evaluated') or {}).items():
        c, h = e['candidate'], e['champion']
        L.append(f"- {cid}：{e['races']}R／PFS {c['pfs']}% 対 {'現行' if e.get('against', CHAMPION) == CHAMPION else e['against']} {h['pfs']}%／最大払戻除く {c['pfs_ex_top1']}% 対 "
                 f"{h['pfs_ex_top1']}%／的中 {c['hit_races']} 対 {h['hit_races']}／"
                 + ('条件をすべて満たす' if e['passes'] else '未達：' + '・'.join(k for k, v in e['checks'].items() if not v)))
    out = '\n'.join(L) + '\n'
    try:
        from runtime.local_autopilot import multiplicity
        out += multiplicity.md(rec)
    except Exception:
        pass
    return out
