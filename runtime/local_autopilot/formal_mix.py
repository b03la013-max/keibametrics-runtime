"""Shadow portfolio test (prereg R5 C13): keep the formal roles, but give the 60-point budget a 三連複 path.

PAPER earns mostly from 三連複/ワイド (any order among a few horses); the formal signed tickets are ~95 %
order bets (三連単/馬単) that need a W horse to win. Variants, all 100 yen per point, built only from the
signed formal summary (roles + signed ticket order), settled on the official payouts:
  R54_60         : the signed formal tickets (champion)
  MIX_P2BOX20    : 三連複 box of the P2 set (<= 20 points) + the first signed tickets up to 60 in total
  P2BOX20_ONLY   : the 三連複 box alone
  MIX_WAXIS_TRIO : 三連複 sets from P2 containing at least one W horse + first signed tickets up to 60
  KEEP_MEC_TRIO20: (P1-C, 11/19 review: 6 hit tickets lost by the cap were 三連複/三連単 of the full MEC) the first
                   20 三連複 tickets of the signed full MEC in MEC order + the first delivered tickets up to 60
  THIRD3_BY_PAIR : (P1-3 conditional third retention) 三連単 W -> P2 -> third, the third limited to the 3 best-ranked
                   other horses, pairs taken in ranking order until 60 points; keeps more W/P2 pairs alive
Evidence only; no Production change.
"""
import hashlib
import json
from itertools import combinations
from pathlib import Path

from runtime.local_autopilot import shadow_measure as sm

PROFILE = 'KM-LOCAL-FORMAL-MIX-SHADOW-v1.0-20261118'
CAP = 60
P2_BOX_MAX = 6


def _p2(summary):
    rank = [int(n) for n in summary['ranking']]
    roles = summary['roles']
    p2 = [n for n in rank if 'P2' in roles.get(str(n), [])][:P2_BOX_MAX]
    w = [n for n in rank if 'W' in roles.get(str(n), [])]
    return p2, w


def signed(summary):
    """The delivered (post-cap) formal tickets: summary['tickets'] (signed_final_tickets is the pre-cap MEC)."""
    # an auto-promoted variant replaces summary['tickets']; the R54_60 champion stays in tickets_r54_60
    # with no promotion live, tickets_r54_60 is absent and summary['tickets'] is the budget cut (30 points): the 60-point
    # R54 is then tickets_before_budget (P0 12/17: 12/16-17, 78 races, R54_60 and the variants built on it were 30 points)
    src = next((summary.get(k) for k in ('tickets_r54_60', 'tickets_before_budget', 'tickets') if summary.get(k) is not None), None)
    return [(t['bet_type'], [int(x) for x in t['selection']]) for t in src or []]


UNORDERED = ('WIDE', 'QUINELLA', 'TRIO')


def ticket_fp(tickets):
    """Order-free fingerprint of a ticket set (bet type + selection; unordered bets are sorted)."""
    c = sorted((str(b), tuple(sorted((str(x) for x in s), key=lambda x: (len(x), x)) if str(b) in UNORDERED
                              else [str(x) for x in s])) for b, s in tickets)
    return hashlib.sha256(repr(c).encode()).hexdigest()[:16]


def variants(summary, gen_names=()):
    out = _fixed_variants(summary)
    for name in gen_names:
        try:
            out[name] = gen_variant(summary, name, out['R54_60'])
        except Exception:
            out[name] = out['R54_60']
    return out


def variant_of(summary, name):
    """One variant by name (fixed or generated GEN:...)."""
    if str(name).startswith('GEN:'):
        return variants(summary, (name,))[name]
    return _fixed_variants(summary)[name]


def parse_gen(name):
    """'GEN:TRIOBOX:n=5' -> ('TRIOBOX', {'n': 5})."""
    _, fam, *kv = str(name).split(':')
    params = {}
    for x in kv:
        k, v = x.split('=')
        params[k] = int(v)
    return fam, params


def gen_name(fam, **params):
    return 'GEN:' + fam + ''.join(f':{k}={v}' for k, v in sorted(params.items()))


def gen_variant(summary, name, base=None):
    """Generated same-budget families (auto_candidates, Owner 2026-11-22 21:31). Each returns <= 60 points; the
    remaining points are the first delivered tickets, so every variant spends what the champion spends."""
    fam, k = parse_gen(name)
    p2, w = _p2(summary)
    base = base if base is not None else signed(summary)[:CAP]
    rank = [int(n) for n in summary['ranking']]
    fill = lambda extra: extra[:CAP] + [t for t in base if t not in extra][:max(0, CAP - len(extra[:CAP]))]
    if fam == 'TRIOBOX':        # 三連複 box of the top-n P2 horses
        return fill([('TRIO', sorted(c)) for c in combinations(p2[:k['n']], 3)])
    if fam == 'WAXTRIO':        # 三連複 of the top-n P2 that contain a W horse
        return fill([('TRIO', sorted(c)) for c in combinations(p2[:k['n']], 3) if set(c) & set(w)])
    if fam == 'THIRDK':         # 三連単 W -> P2 -> best-k other horses
        third = []
        for a in w:
            for b in p2:
                if b != a:
                    third += [('TRIFECTA', [a, b, c]) for c in [x for x in rank if x not in (a, b)][:k['k']]]
        return third[:CAP] if third else base
    if fam == 'KRSW':           # KAG Purple 2026-11-27 (Owner 22:53 「進めて」): W + KRS SSR-W top-n horses not in W
        kv = summary.get('_krs') or {}
        ssr = kv.get('ssr') or {}
        if not ssr:
            return base
        top = sorted(ssr, key=lambda h: -(ssr[h][0] or 0))[:k['n']]
        if 'm' in k:   # KRSW2 (ChatGPT 12/02 P1-1): keep the m market heads of G008 and ADD the KRS top-n horse only
            # when its SSR-W share >= p % (KRS is confident) — C31 replaced the market heads and lost hit races
            mk = [h for h in summary.get('_market_order') or [] if h not in w][:k['m']]
            extra = [h for h in top if h not in w and h not in mk and 100 * (ssr[h][0] or 0) >= k.get('p', 0)]
            order = mk + extra
            return w_plus_market(dict(summary, _market_order=order), base, rank, w, p2, add=len(order))
        return w_plus_market(dict(summary, _market_order=top), base, rank, w, p2, add=k['n'])
    if fam == 'PYR':            # KPH 可変ピラミッド (ChatGPT 12/16): the PAPER engine's pre-race formation type
        # (aki.form 1-2-4 / 1-3-6 / 2-2-6 / 1-3-7 / 2-3-7 / 2-4-8 / 1-2-5 and its point cap 5/7/8) laid on the FORMAL
        # ranking as 三連複 columns; same budget (they replace the lowest-priority 三連単 of the 60-point base).
        # v=0 shape by race; v=1 fixed 1-3-6 with 6 points (control for "variable vs fixed").
        return pyramid_trio(base, rank, summary.get('_paper_aki') or {}, fixed=bool(k.get('v')))
    if fam == 'TRIOPROT':       # SCTP (Owner 2026-11-28 「実装してください」): C24 with k 三連複 protection tickets
        return trio_protect(w_plus_market(summary, base, rank, w, p2), rank, w, p2, k['k'])
    if fam == 'WPLUS':          # W + the `add` shortest-odds horses as extra heads (same rule as C24)
        return w_plus_market(summary, base, rank, w, p2, add=k['add'])
    if fam == 'P2PLUS':         # the `add` shortest-odds horses outside W/P2 as extra seconds behind each W head
        pops = [h for h in summary.get('_market_order') or [] if h not in w and h not in p2][:k['add']]
        extra = []
        for h in w:
            for b in pops:
                extra.append(('EXACTA', [h, b]))
                extra += [('TRIFECTA', [h, b, c]) for c in p2[:2] if c != h]
        extra = extra[:20]
        return [t for t in base if t not in extra][:max(0, CAP - len(extra))] + extra if extra else base
    if fam == 'PAIRFULL':       # (11/22 MIZ_12・SAG_04) the best W->P2 pairs, each with EVERY third horse
        pos = {h: i for i, h in enumerate(rank)}
        pairs = sorted([(a, b) for a in w for b in p2 if b != a], key=lambda ab: (pos.get(ab[0], 99) + pos.get(ab[1], 99),
                                                                                   pos.get(ab[0], 99)))[:k['pairs']]
        out = []
        for a, b in pairs:
            out += [('TRIFECTA', [a, b, c]) for c in rank if c not in (a, b)]
        out = out[:CAP]
        return out + [t for t in base if t not in out][:max(0, CAP - len(out))] if out else base
    if fam == 'MKTP2':          # (Owner 2026-11-23 22:22, head-local P2) the second-place set re-formed with the market:
        # on 227 settled formal races the market order separated the actual 2nd from the other non-winners with
        # AUC 0.741 against 0.651 for p2_score, so P2' = the same number of horses by a blend of market position
        # and model P2 position (blend = market share in %); W heads unchanged, 60 points rebuilt W->P2'->P2'/P3
        mo = summary.get('_market_order') or []
        if not mo:
            return base
        roles = summary.get('roles') or {}
        p3 = [int(h) for h in rank if 'P3' in (roles.get(str(h)) or [])]
        cand = [h for h in rank if h not in w or h in p2]
        bw = k['blend'] / 100.0
        bpos = {h: bw * (mo.index(h) if h in mo else len(mo)) + (1 - bw) * (p2.index(h) if h in p2 else len(p2) + rank.index(h))
                for h in rank}
        p2n = sorted(cand, key=lambda h: (bpos[h], rank.index(h)))[:len(p2)]
        thirds = sorted(set(p2n) | set(p3), key=lambda h: (bpos[h], rank.index(h)))
        pos = {h: i for i, h in enumerate(rank)}
        ex = sorted([(a, b) for a in w for b in p2n if a != b], key=lambda ab: (pos[ab[0]] + bpos[ab[1]]))[:6]
        tri = sorted([(a, b, c) for a in w for b in p2n for c in thirds if len({a, b, c}) == 3],
                     key=lambda t: (pos[t[0]] + bpos[t[1]] + bpos[t[2]]))
        out = [('EXACTA', [a, b]) for a, b in ex] + [('TRIFECTA', list(t)) for t in tri]
        out = out[:CAP]
        return out + [t for t in base if t not in out][:max(0, CAP - len(out))]
    if fam == 'KRSCAP':         # (Owner 2026-11-24 23:42) the 60 points chosen from the signed full MEC by the KRS
        # simulation instead of the Static rank sum: score = simulated occurrence of that exact order (top-20
        # trifecta/exacta tables) else the product of the per-horse SSR rates; 三連複 = sum of its 6 orders.
        # mode 1: KRS score only; mode 2: MEC tier first (CORE > PROTECTION > TAIL), KRS score within a tier
        kv = summary.get('_krs')
        if kv and k.get('t'):   # t = temperature x100 (KRS calibration baseline 2026-11-26: SSR-W over-confident, T=1.65)
            T = k['t'] / 100.0
            kv = {'tri': {c: f ** (1 / T) for c, f in kv['tri'].items()},
                  'ex': {c: f ** (1 / T) for c, f in kv['ex'].items()},
                  'ssr': {h: tuple(x ** (1 / T) for x in v) for h, v in kv['ssr'].items()}}
        mec = [(t['bet_type'], [int(x) for x in t['selection']], t.get('mec_tier')) for t in summary.get('signed_final_tickets') or []]
        if not kv or not mec:
            return base
        tier = {'CORE': 0, 'PROTECTION': 1, 'TAIL': 2}
        order = sorted(range(len(mec)), key=lambda i: ((tier.get(mec[i][2], 3) if k['mode'] == 2 else 0),
                                                      -krs_score(kv, mec[i][0], mec[i][1]), i))
        out = []
        for i in order:
            t = (mec[i][0], mec[i][1])
            if t not in out:
                out.append(t)
            if len(out) >= CAP:
                break
        return out
    if fam in ('IDXABL', 'IDXSCL'):   # KIEP (Owner 2026-11-26 21:43): the signed MEC capped to 60 like R54, ordered with the
        # formal ranking re-computed with index INDEX_IDS[drop] neutralised (race mean); needs summary['_abl_src']
        src = summary.get('_abl_src')
        mec = summary.get('signed_final_tickets') or []
        if not src or not mec:
            return base
        from runtime.local_autopilot import kiep
        from runtime.local_autopilot.formal_rakuten import cap_tickets
        try:
            rk = (kiep.ranking(src['full29'], src.get('ext') or {}, kiep.INDEX_IDS[k['drop']]) if fam == 'IDXABL' else
                  kiep.ranking(src['full29'], src.get('ext') or {}, kiep.INDEX_IDS[k['i']], k['s'] / 100.0))
        except Exception:
            return base
        capped = cap_tickets(mec, [str(h) for h in rk], CAP)
        return [(t['bet_type'], [int(x) for x in t['selection']]) for t in capped['tickets']]
    if fam == 'JRACLS':         # P0-03 (2026-12-01): JRA 転入初戦のクラス換算をした正式 Static (jra_transfer.py) を、同じ MEC・
        # 同じ60点上限・配信中の券面規則（G008 = W＋人気3頭）に通す。換算データが無いレースは配信中の規則そのもの。
        from runtime.local_autopilot import jra_transfer as jt
        jc = (summary.get('_jracls') or {}).get(name)
        if not jc or jc.get('error') or not jc.get('r54'):
            return w_plus_market(summary, base, rank, w, p2, add=jt.CHAMPION_ADD)
        s2 = dict(summary, ranking=[str(x) for x in jc['ranking']], roles=jc['roles'])
        p2b, wb = _p2(s2)
        base2 = [(t[0], [int(x) for x in t[1]]) for t in jc['r54']]
        return w_plus_market(s2, base2, [int(x) for x in jc['ranking']], wb, p2b, add=jt.CHAMPION_ADD)
    if fam == 'NARCLS':         # B9 (n367, 2026-12-23): 地方の近走の格の読み取り補正をした正式 Static (nar_class.py) を、JRACLS と同じ
        # MEC・60点上限・配信中の券面規則（G008 = W＋人気3頭）に通す。補正する近走が無い／作れないレースは配信中の規則そのもの。
        from runtime.local_autopilot import jra_transfer as jt
        nc = (summary.get('_narcls') or {}).get(name)
        if not nc or nc.get('error') or not nc.get('r54'):
            return w_plus_market(summary, base, rank, w, p2, add=jt.CHAMPION_ADD)
        s2 = dict(summary, ranking=[str(x) for x in nc['ranking']], roles=nc['roles'])
        p2b, wb = _p2(s2)
        base2 = [(t[0], [int(x) for x in t[1]]) for t in nc['r54']]
        return w_plus_market(s2, base2, [int(x) for x in nc['ranking']], wb, p2b, add=jt.CHAMPION_ADD)
    if fam == 'STATRANK':       # independent statistical ranking (stat_rank, ChatGPT 12/03): v=0 29 indices only, v=1 with
        # the market; the signed MEC capped to 60 in that order, W/P2 from it, and G008's 3 market heads (same budget)
        rk = ((summary.get('_stat') or {}).get('both' if k.get('v') else 'own')) or []
        mec = summary.get('signed_final_tickets') or []
        if not rk or not mec:
            return base
        from runtime.local_autopilot.formal_rakuten import cap_tickets
        capped = cap_tickets(mec, [str(h) for h in rk], CAP)
        base2 = [(t['bet_type'], [int(x) for x in t['selection']]) for t in capped['tickets']]
        return w_plus_market(dict(summary, ranking=[str(h) for h in rk]), base2, rk, rk[:3], rk[:6], add=3)
    if fam == 'EXCL':           # exclusion layer (ChatGPT 12/08 逆方向研究, REPLAY 484R: bottom-3 of the stat model lose a
        # top-3 horse in 17.8 % of races vs 42.1 % for the formal order): the 60-point tickets without the k horses the
        # walk-forward stat model (indices + market) ranks lowest, refilled from the signed MEC (same budget).
        # Protection: never excludes one of the 3 shortest-odds horses.
        rk = ((summary.get('_stat') or {}).get('both')) or []
        main = list(base)   # the 60-point signed cap (active again from 12/09 after C24's demotion)
        if len(rk) < 8:
            return main
        heads = set((summary.get('_market_order') or [])[:3])
        out = [h for h in reversed(rk) if h not in heads][:k['k']]
        ok = lambda t: not (set(t[1]) & set(out))
        keep = [t for t in main if ok(t)]
        for t in [(x['bet_type'], [int(y) for y in x['selection']]) for x in summary.get('signed_final_tickets') or []]:
            if len(keep) >= len(main):
                break
            if ok(t) and t not in keep:
                keep.append(t)
        return keep
    if fam == 'KRSF':           # race-structure switch (ChatGPT 12/16 KRSF; hypothesis found on 12/10-12/16, R23):
        # 一強 / 三強 by the frozen stat_model A win probabilities -> C43 tickets (model tickets + pyramid 三連複);
        # 二強 / 上位混戦 / 全面混戦 or no model -> C40 (pyramid 三連複 on the 60-point base). Same budget.
        win = summary.get('_statwin') or {}
        st = kph_structure(list(win.values())) if win else None
        if st in ('一強', '三強'):
            v = gen_variant(summary, 'GEN:STATPYR:arm=0', base)
            if v is not base:
                summary['_krsf_choice'] = {'structure': st, 'choice': 'C43', 'reason': 'STRUCTURE'}
                return v
            summary['_krsf_choice'] = {'structure': st, 'choice': 'C40', 'reason': 'FALLBACK_NO_MODEL_TICKETS'}
        else:
            summary['_krsf_choice'] = {'structure': st, 'choice': 'C40',
                                       'reason': 'STRUCTURE' if st else 'FALLBACK_NO_MODEL_PROBABILITIES'}
        return pyramid_trio(base, rank, summary.get('_paper_aki') or {})
    if fam == 'KPH':            # KPH stage 3 (ChatGPT 12/16): explicit variable pyramid, then tickets
        return kph(summary.get('_statwin') or {}, rank, base, reversal=not k.get('v'))[0]
    if fam == 'PYR2':           # C40 with the PAPER column meaning: columns 2/3 hold b / c horses EXCLUDING the
        # first column (as engine.trio for 1-head types); 2-head types: column 2 = the 2 heads + b-2 others
        return pyramid_trio(base, rank, summary.get('_paper_aki') or {}, exclusive=True)
    if fam == 'STATPYR':        # KPH stage 2 (ChatGPT 12/16, D+E): roles from the statistical model (its own head /
        # second / third tickets by Plackett-Luce probability, arm A or B) plus the PAPER pyramid 三連複 laid on the
        # model's order, same budget. Reuses stat_model (no new index) and pyramid_trio.
        t = (summary.get('_statpl') or {}).get('B' if k.get('arm') else 'A')
        if not t:
            return base
        order = list(dict.fromkeys(h for _, sel in t for h in sel)) + [h for h in rank if h not in {x for _, s_ in t for x in s_}]
        return pyramid_trio(list(t), order, summary.get('_paper_aki') or {})
    if fam == 'STATPL':         # independent model A (arm=0) / B (arm=1) of stat_model: its own 18 exacta + 42 trifecta
        t = (summary.get('_statpl') or {}).get('B' if k.get('arm') else 'A')
        return [(bt, [int(x) for x in sel]) for bt, sel in t][:CAP] if t else base
    if fam == 'CORE':           # CORE_LAYER_60 with the core pair set = top-n P2
        return core_layer(summary, base, w, p2, core_n=k['n'])
    raise ValueError(f'unknown family {fam}')


def krs_view(util):
    """krs_prediction_utility -> {'tri': {(a,b,c): f}, 'ex': {(a,b): f}, 'ssr': {h: (W, P2, P3)}} (uncalibrated
    simulation occurrence rates, used only to ORDER tickets inside the same 60-point budget)."""
    if not util:
        return None
    tri = {(int(x['W']), int(x['P2']), int(x['P3'])): float(x['frequency']) for x in util.get('top_trifecta_occurrence') or []}
    ex = {(int(x['W']), int(x['P2'])): float(x['frequency']) for x in util.get('top_exacta_occurrence') or []}
    ssr = {int(x['horse_no']): (float(x.get('SSR-W') or 0), float(x.get('SSR-P2') or 0), float(x.get('SSR-P3') or 0))
           for x in util.get('summary') or []}
    return {'tri': tri, 'ex': ex, 'ssr': ssr} if ssr else None


def krs_score(kv, bt, sel):
    g = lambda h, i: kv['ssr'].get(h, (0, 0, 0))[i]
    if bt == 'TRIFECTA' and len(sel) == 3:
        return kv['tri'].get(tuple(sel), g(sel[0], 0) * g(sel[1], 1) * g(sel[2], 2))
    if bt == 'EXACTA' and len(sel) == 2:
        return kv['ex'].get(tuple(sel), g(sel[0], 0) * g(sel[1], 1))
    if bt == 'TRIO' and len(sel) == 3:
        from itertools import permutations
        return sum(krs_score(kv, 'TRIFECTA', list(p)) for p in permutations(sel))
    if bt == 'QUINELLA' and len(sel) == 2:
        return krs_score(kv, 'EXACTA', sel) + krs_score(kv, 'EXACTA', sel[::-1])
    return 0.0


def _fixed_variants(summary):
    p2, w = _p2(summary)
    box = [('TRIO', sorted(c)) for c in combinations(p2, 3)]
    wax = [t for t in box if set(t[1]) & set(w)]
    base = signed(summary)
    fill = lambda extra: extra + [t for t in base if t not in extra][:max(0, CAP - len(extra))]
    mec_trio = [('TRIO', sorted(int(x) for x in t['selection'])) for t in summary.get('signed_final_tickets') or []
                if t.get('bet_type') == 'TRIO'][:20]
    rank = [int(n) for n in summary['ranking']]
    third = []
    for a in w:
        for b in p2:
            if b == a:
                continue
            third += [('TRIFECTA', [a, b, c]) for c in [x for x in rank if x not in (a, b)][:3]]
    return {'R54_60': base[:CAP], 'MIX_P2BOX20': fill(box), 'P2BOX20_ONLY': box, 'MIX_WAXIS_TRIO': fill(wax),
            'KEEP_MEC_TRIO20': fill(mec_trio), 'THIRD3_BY_PAIR': third[:CAP],
            'W_PLUS_TOP2POP_60': w_plus_market(summary, base, rank, w, p2),
            'CORE_LAYER_60': core_layer(summary, base, w, p2),
            'NOBET_LOWINFO': [] if low_info(summary) else base[:CAP]}


LOW_INFO_SPD_SHARE = 0.5


def low_info(summary):
    """C27 (KAW 第382条 arm B, Owner 2026-11-21 23:57): the race is information-poor when fewer than half of the
    field has an own NAR speed figure (EXT status spd_horses / field). Unknown before EXT (11/22) -> not low."""
    st = ((summary.get('ext_connection') or {}).get('status') or {})
    n = len(summary.get('ranking') or [])
    if not n or st.get('spd_horses') is None:
        return False
    return st['spd_horses'] / n < LOW_INFO_SPD_SHARE


def core_layer(summary, base, w, p2, core_n=3):
    """C28 (FNB 第313〜315条 3層Capital / OHI 第331条 Capital 4層, Owner 2026-11-21 23:57): the same 60 points
    re-drawn from the signed full MEC (pre-cap) by layer: 1) head in W and second in the top-3 P2 (Core-Pair Deep),
    2) head in W and second in P2 (Head-local Wide), 3) the rest in MEC order (Peripheral Thin). Stable within a
    layer (MEC order). Falls back to the delivered tickets when the MEC is not stored."""
    mec = [(t['bet_type'], [int(x) for x in t['selection']]) for t in summary.get('signed_final_tickets') or []]
    if not mec:
        return base[:CAP]
    core2 = set(p2[:core_n])

    def layer(t):
        sel = t[1]
        if t[0] in ('TRIO', 'QUINELLA', 'WIDE'):
            hw = bool(set(sel) & set(w))
            return 0 if hw and len(set(sel) & core2) >= 1 else 1 if hw else 2
        head, second = sel[0], sel[1] if len(sel) > 1 else None
        if head in w and second in core2:
            return 0
        return 1 if head in w and second in p2 else 2
    order = sorted(range(len(mec)), key=lambda i: (layer(mec[i]), i))
    out = []
    for i in order:
        if mec[i] not in out:
            out.append(mec[i])
        if len(out) >= CAP:
            break
    return out


PYR_THIRD = {'1-2-4': 4, '1-3-6': 6, '1-3-7': 7, '2-2-6': 6, '2-3-7': 7, '2-4-8': 8, '1-2-5': 5, '2-2-4': 4,
             '1-2-6': 6, '3-7-6': 6}


def pyramid_trio(main, rank, aki, fixed=False, exclusive=False):
    """三連複 formation on the formal ranking (columns as engine.trio: first column 1 or 2 heads, second the next
    b horses, third the top-c pool), at most CAP points (5 / 7 / 8 by the race's chaos total, as PAPER).
    The added 三連複 replace the lowest-priority 三連単 of `main` (same budget; points never grow)."""
    form, total = ('1-3-6', 50) if fixed else (aki.get('form'), aki.get('total'))
    if not form or len(rank) < 4:
        return main
    a, b, c = (int(x) for x in form.split('-'))
    cap = 6 if fixed else (5 if (total or 0) < 50 else 7 if total < 65 else 8)
    first = rank[:min(a, 2)]
    if exclusive:   # C46: the type's numbers are the horses of each column besides the first column (PAPER meaning)
        second = rank[a:a + b] if a == 1 else list(dict.fromkeys(rank[:a] + rank[a:a + max(b - a, 1)]))
        third = rank[a:a + c] if a == 1 else rank[:max(c, a + 1)]
    else:           # C40/C41 as registered: column sets include the first column (combos with a repeat drop out)
        second = list(dict.fromkeys(rank[:a] + rank[a:a + b]))
        third = rank[:max(c, a + b)]
    seen, add = set(), []
    for x in first:
        for y in second:
            for z in third:
                key = tuple(sorted({x, y, z}))
                if len(key) == 3 and key not in seen:
                    seen.add(key)
                    add.append(('TRIO', list(key)))
    have = {tuple(sorted(t[1])) for t in main if t[0] == 'TRIO'}
    add = [t for t in add if tuple(t[1]) not in have][:cap]
    pos = {h: i for i, h in enumerate(rank)}
    tri = [i for i, t in enumerate(main) if t[0] == 'TRIFECTA']
    drop = set(sorted(tri, key=lambda i: (-sum(pos.get(x, 99) for x in main[i][1]), -i))[:len(add)])
    add = add[:len(drop)]
    return [t for i, t in enumerate(main) if i not in drop] + add


KPH_SHAPES = {   # structure -> (本命, 対抗, ヒモ) tier sizes; ヒモ excludes the higher tiers
    '一強': (1, 3, 5), '二強': (2, 3, 6), '三強': (3, 3, 6), '上位混戦': (3, 4, 7), '全面混戦': (4, 5, 8)}


def kph_structure(p):
    """Race structure from the model's win probabilities (descending)."""
    p = sorted(p, reverse=True) + [0, 0, 0, 0, 0]
    if p[0] >= 0.40 and p[0] >= 2 * p[1]:
        return '一強'
    if p[0] + p[1] >= 0.55 and p[1] >= 0.6 * p[0]:
        return '二強'
    if p[0] + p[1] + p[2] >= 0.65:
        return '三強'
    if sum(p[:5]) >= 0.70:
        return '上位混戦'
    return '全面混戦'


def kph(win, rank, base, reversal=True, n=60):
    """Explicit variable pyramid (KPH, ChatGPT 12/16 stage 3), decided BEFORE any ticket:
    structure from the frozen stat_model A win probabilities; 本命 = best P(win); 対抗 = best P(top-2) among the rest;
    ヒモ = best P(top-3) among the rest (Harville); sizes by structure. Tickets (same 60 points, by probability):
    basic paths 本命→対抗 (馬単), 本命→対抗→対抗∪ヒモ (三連単), 本命×対抗×(対抗∪ヒモ) (三連複, ≤6); reversal paths
    (reversal=True): 対抗→本命 (馬単), 対抗→本命→対抗∪ヒモ, 本命不在の 対抗∪ヒモ 三連単. Returns (tickets, tiers)."""
    hs = [h for h in rank if win.get(h, 0) > 0]
    if len(hs) < 5:
        return base, None
    tot = sum(win[h] for h in hs)
    p = {h: win[h] / tot for h in hs}

    def top2(h):
        return p[h] + sum(p[o] * p[h] / (1 - p[o]) for o in hs if o != h)

    def top3(h):
        s = top2(h)
        for a in hs:
            for b in hs:
                if len({a, b, h}) == 3:
                    s += p[a] * p[b] / (1 - p[a]) * p[h] / (1 - p[a] - p[b])
        return s
    shape = kph_structure([p[h] for h in hs])
    nh, nt, nm = KPH_SHAPES[shape]
    honmei = sorted(hs, key=lambda h: -p[h])[:nh]
    rest = [h for h in hs if h not in honmei]
    taiko = sorted(rest, key=lambda h: -top2(h))[:nt]
    rest = [h for h in rest if h not in taiko]
    himo = sorted(rest, key=lambda h: -top3(h))[:nm]
    pr2 = lambda a, b: p[a] * p[b] / (1 - p[a])
    pr3 = lambda a, b, c: pr2(a, b) * p[c] / (1 - p[a] - p[b])
    cand = {}
    lower = taiko + himo

    def add(bt, sel, path, pr):
        key = (bt, tuple(sel) if bt != 'TRIO' else tuple(sorted(sel)))
        if len(set(sel)) == len(sel) and (key not in cand or cand[key][1] < pr):
            cand[key] = (path, pr)
    for a in honmei:
        for b in taiko + [x for x in honmei if x != a]:
            add('EXACTA', [a, b], 'BASIC', pr2(a, b))
            for c in lower + honmei:
                add('TRIFECTA', [a, b, c], 'BASIC', pr3(a, b, c))
    trios = []
    for a in honmei:
        for b in taiko:
            for c in lower:
                if len({a, b, c}) == 3:
                    trios.append(tuple(sorted({a, b, c})))
    if reversal:
        for b in taiko:
            for a in honmei:
                add('EXACTA', [b, a], 'REV_TAIKO_WIN', pr2(b, a))
                for c in lower:
                    add('TRIFECTA', [b, a, c], 'REV_TAIKO_WIN', pr3(b, a, c))
                    add('TRIFECTA', [b, c, a], 'REV_HONMEI_3RD', pr3(b, c, a))
            for c in himo:
                for d in honmei:
                    add('TRIFECTA', [d, c, b], 'REV_HIMO_2ND', pr3(d, c, b))
        for a in lower:
            for b in lower:
                for c in lower:
                    add('TRIFECTA', [a, b, c], 'REV_NO_HONMEI', pr3(a, b, c) if len({a, b, c}) == 3 else 0)
    trio_pr = lambda t: sum(pr3(*o) for o in ((t[0], t[1], t[2]), (t[0], t[2], t[1]), (t[1], t[0], t[2]),
                                               (t[1], t[2], t[0]), (t[2], t[0], t[1]), (t[2], t[1], t[0])))
    tr = sorted(dict.fromkeys(trios), key=lambda t: -trio_pr(t))[:6]
    ex = sorted([k for k in cand if k[0] == 'EXACTA'], key=lambda k: -cand[k][1])[:18]
    tf = sorted([k for k in cand if k[0] == 'TRIFECTA' and cand[k][1] > 0], key=lambda k: -cand[k][1])[:n - len(ex) - len(tr)]
    tickets = [('TRIO', list(t)) for t in tr] + [(k[0], list(k[1])) for k in ex + tf]
    tiers = {'structure': shape, 'honmei': honmei, 'taiko': taiko, 'himo': himo,
             'outside': [h for h in rank if h not in honmei + taiko + himo],
             'unknown': [h for h in rank if h not in hs],
             'paths': {k[0] + ':' + '-'.join(map(str, k[1])): cand[k][0] for k in ex + tf}}
    return tickets, tiers


def _paper_aki(day_dir, key):
    """The PAPER engine's pre-race formation judgement of the latest PAPER revision (frozen before the start)."""
    try:
        q = json.loads((Path(day_dir) / 'queue.json').read_text())
        ed = [e for e in q['races'][key].get('editions') or [] if e.get('rev')]
        d = json.loads((Path(day_dir) / 'rev' / f"{ed[-1]['rev']}.json").read_text())
        return (d.get('prediction') or {}).get('aki') or {}
    except Exception:
        return {}


def trio_protect(main, rank, w, p2, k):
    """SCTP 単系主戦・三連複保護層 (same budget): the k lowest-priority 三連単 of `main` (largest sum of formal ranking
    positions, later first on ties) are replaced by k 三連複 not already in `main`, taken first from W∪P2 and then
    from the ranking top-6 (fewest horses outside W∪P2, then smallest ranking-position sum). Points never grow."""
    pos = {h: i for i, h in enumerate(rank)}
    core = list(dict.fromkeys(list(w) + list(p2)))
    pool = list(dict.fromkeys(core + list(rank[:6])))
    have = {tuple(sorted(t[1])) for t in main if t[0] == 'TRIO'}
    trios = sorted((tuple(sorted(c)) for c in combinations(pool, 3)),
                   key=lambda c: (sum(1 for x in c if x not in core), sum(pos.get(x, 99) for x in c), c))
    add = [('TRIO', list(c)) for c in trios if c not in have][:k]
    tri = [i for i, t in enumerate(main) if t[0] == 'TRIFECTA']
    drop = set(sorted(tri, key=lambda i: (-sum(pos.get(x, 99) for x in main[i][1]), -i))[:len(add)])
    add = add[:len(drop)]
    return [t for i, t in enumerate(main) if i not in drop] + add


def w_plus_market(summary, base, rank, w, p2, add=2):
    """C24 (same budget, full ticket): W' = W + the `add` shortest-odds horses (pre-race odds of the latest PAPER
    revision, stored by forward_oos as summary['_market_order']). The added heads get a share of the 60 points
    proportional to their number among W'; those points replace the LAST delivered tickets. Added tickets:
    3 馬単 head -> P2 first, then 三連単 head -> P2 (ranking order) -> best-2 thirds; capped by the combinations
    available (small fields give the added heads fewer points; the rest stays delivered tickets)."""
    pops = summary.get('_market_order') or []
    added = [h for h in pops[:add] if h not in w]
    if not added:
        return base[:CAP]
    k = round(CAP * len(added) / (len(w) + len(added)))
    extra = []
    per = [k // len(added) + (1 if i < k % len(added) else 0) for i in range(len(added))]
    for h, n in zip(added, per):
        seconds = [b for b in (p2 + rank) if b != h]
        seconds = list(dict.fromkeys(seconds))
        mine = []
        for b in seconds:
            for c in [x for x in rank if x not in (h, b)][:2]:
                mine.append(('TRIFECTA', [h, b, c]))
        mine = [('EXACTA', [h, b]) for b in seconds[:3]] + mine
        extra += mine[:n]
    keep = [t for t in base if t not in extra][:max(0, CAP - len(extra))]
    return keep + extra


EXCLUDED = []   # races left out of the comparison, with the reason (filled by races)


def races(root, since=None):
    EXCLUDED.clear()
    out = []
    gen = _gen_names(root)
    for sp in sorted(Path(root).glob('20*/formal/*.summary.json')):
        key = sp.name.split('.')[0]
        row_day = sp.parent.parent.name
        eff = sp.parent / 'rev2'                      # effective revision: a signed Revision 2 replaces Revision 1
        from runtime.local_autopilot import checkpoint10
        rev2_delivered = checkpoint10.delivered_revision(sp.parent.parent, key) == 2
        if rev2_delivered and not ((eff / f'{key}.result.json').exists() and (eff / f'{key}.summary.json').exists()):
            # never compare a delivered Rev2 race on Rev1 tickets (ChatGPT R24-P2 art.2): left out, with the reason
            EXCLUDED.append({'day': row_day, 'key': key, 'reason': 'REV2_DELIVERED_SOURCE_MISSING'})
            continue
        d = eff if (eff / f'{key}.result.json').exists() else sp.parent
        try:
            res = json.loads((d / f'{key}.result.json').read_text())
            summ = json.loads(((d if (d / f'{key}.summary.json').exists() else sp.parent) / f'{key}.summary.json').read_text())
        except (OSError, ValueError):
            continue
        if summ.get('no_bet') or not res.get('order'):
            continue
        if since:
            try:
                q = json.loads((Path(root) / row_day / 'queue.json').read_text())
                from datetime import datetime
                if datetime.fromisoformat(q['races'][key]['post_current']) < since:
                    continue
            except (OSError, ValueError, KeyError):
                continue
        ns = set(res.get('non_starters') or []) | set(res.get('non_starters_inferred') or [])
        row = {'day': row_day, 'key': key, 'post': _post_of(Path(root) / row_day, key)}
        summ['_market_order'] = _market_order(Path(root) / row_day, key)
        summ['_paper_aki'] = _paper_aki(Path(root) / row_day, key)
        for kp in (sp.parent / f'{key}.krs_prediction_utility.json', Path(root) / row_day / 'formal' / f'{key}.krs_prediction_utility.json'):
            if kp.exists():
                try:
                    summ['_krs'] = krs_view(json.loads(kp.read_text()))
                except (OSError, ValueError, KeyError, TypeError):
                    pass
                break
        if any(str(g).startswith(('GEN:IDXABL', 'GEN:IDXSCL')) for g in gen):   # KIEP: frozen Full29 + EXT of the effective revision
            fd = d if (d / f'{key}.full29.json').exists() else sp.parent
            try:
                ec = json.loads((fd / f'{key}.ext_connection.json').read_text()) if (fd / f'{key}.ext_connection.json').exists() else {}
                summ['_abl_src'] = {'full29': json.loads((fd / f'{key}.full29.json').read_text()), 'ext': ec.get('runners') or {}}
            except (OSError, ValueError):
                pass
        if any(str(g).startswith(('GEN:STATRANK', 'GEN:EXCL')) for g in gen):   # walk-forward model of the race day (trained before it)
            try:
                from runtime.local_autopilot import stat_rank
                mdl = stat_rank.model_for(root, row_day)
                f29, odds = stat_rank.race_src(Path(root) / row_day, key)
                if mdl and f29:
                    summ['_stat'] = {'own': stat_rank.rank(mdl, f29, odds, 'OWN')[0], 'both': stat_rank.rank(mdl, f29, odds, 'BOTH')[0]}
            except Exception:
                pass
        if any(str(g).startswith(('GEN:STATPL', 'GEN:STATPYR', 'GEN:KRSF')) for g in gen):   # frozen stat_model A/B
            try:
                from runtime.local_autopilot import stat_model
                summ['_statpl'] = {a: stat_model.frozen_tickets(root, row_day, key, a)[0] for a in ('A', 'B')}
            except Exception:
                pass
        if any(str(g).startswith(('GEN:KPH', 'GEN:KRSF')) for g in gen):   # frozen stat_model A win probabilities
            try:
                from runtime.local_autopilot import stat_model
                rec = stat_model.frozen_record(root, row_day, key)
                if rec:   # the effective revision's frozen record (Rev2 where it was delivered)
                    summ['_statwin'] = dict(zip([int(h) for h in rec['horses']], rec['win_prob']['A']))
            except Exception:
                pass
        jr = [g for g in gen if str(g).startswith('GEN:JRACLS')]
        if jr:   # P0-03 candidate: corrected ranking from the frozen pre-race artifacts of the effective revision
            from runtime.local_autopilot import jra_transfer as jt
            fd = d if (d / f'{key}.source_receipt.json').exists() else sp.parent
            try:
                qr = json.loads((Path(root) / row_day / 'queue.json').read_text())['races'][key]
                summ['_jracls'] = {g: jt.ensure(fd, key, qr, g) for g in jr}
            except (OSError, ValueError, KeyError):
                pass
        nr = [g for g in gen if str(g).startswith('GEN:NARCLS')]
        if nr:   # B9 candidate: corrected ranking from the frozen pre-race artifacts of the effective revision
            from runtime.local_autopilot import nar_class as nc
            fd = d if (d / f'{key}.source_receipt.json').exists() else sp.parent
            try:
                qr = json.loads((Path(root) / row_day / 'queue.json').read_text())['races'][key]
                summ['_narcls'] = {g: nc.ensure(fd, key, qr, g) for g in nr}
            except (OSError, ValueError, KeyError):
                pass
        vv = variants(summ, gen)
        if summ.get('_statwin'):
            row['struct'] = kph_structure(list(summ['_statwin'].values()))
            win = summ['_statwin']
            row['struct_top'] = max(win, key=win.get)
            row['order3'] = [int(x) for x in (res.get('order') or [])[:3]]
        if summ.get('_krsf_choice'):
            row['krsf_choice'] = summ['_krsf_choice']
        row['tk'] = {}   # ticket fingerprints: how many races a candidate really changes (evidence, B5 n371)
        for name, t in vv.items():
            i, p, h = sm.settle(t, res['payouts'], ns)
            row[name] = (i, p, h, len(t))
            row['tk'][name] = ticket_fp(t)
        try:   # B6_ALL30 cut of every variant (4-group report, and the delivered-budget check of auto_promote)
            for name in vv:
                if name in vv and not str(name).startswith('B6x'):
                    t = budget_cut30(summ, vv[name], row_day)
                    i, p, h = sm.settle(t, res['payouts'], ns)
                    row['B6x' + name] = (i, p, h, len(t))
                    row['tk']['B6x' + name] = ticket_fp(t)
                    t = budget_cut30(summ, vv[name], row_day, w3=0.5)   # B7 cut of every variant (interaction)
                    i, p, h = sm.settle(t, res['payouts'], ns)
                    row['B7x' + name] = (i, p, h, len(t))
        except Exception:
            pass
        # REV1_MIX (evidence only, Owner 2026-11-23 22:22): what the delivered policy would have paid had the
        # Revision 1 tickets been kept (only races with a signed Revision 2; otherwise identical by definition)
        try:
            if d == eff:
                s1 = json.loads((sp.parent / f'{key}.summary.json').read_text())
                s1['_market_order'] = summ['_market_order']
                t = variant_of(s1, 'MIX_P2BOX20')
            else:
                t = variant_of(summ, 'MIX_P2BOX20')
            i, p, h = sm.settle(t, res['payouts'], ns)
            row['REV1_MIX'] = (i, p, h, len(t))
        except Exception:
            pass
        out.append(row)
    return out


FACTOR_INDEX = ('R54_60', 'GEN:IDXABL:drop=27', 'GEN:KRSCAP:mode=1')   # 60-point base, G018, C29 (active from 12/13)


def budget_cut30(summary, tickets, day=None, w3=1.0):
    """The live B6_ALL30 cut (budget_series._half, tier then ranking) applied to replayed (bet_type, selection) tickets."""
    from runtime.local_autopilot import budget_series
    tier = {(x['bet_type'], tuple(int(y) for y in x['selection'])): x.get('mec_tier')
            for x in summary.get('signed_final_tickets') or []}
    d = [{'bet_type': b, 'selection': list(s_), 'mec_tier': tier.get((b, tuple(s_)))} for b, s_ in tickets]
    cut = budget_series._half(d, [int(x) for x in summary['ranking']], 30,
                              keep_trio=bool(day) and str(day) >= budget_series.KEEP_TRIO_FROM, w3=w3)
    return [(x['bet_type'], [int(y) for y in x['selection']]) for x in cut]


def factor4(root, since=None):
    """Four groups on the same races: A index R54_60 x 60, B G018 x 60, C R54_60 x 30, D G018 x 30 (live from 12/10).
    Separates the index effect (B-A, D-C) from the 30-point effect (C-A, D-B). Replay of frozen tickets."""
    names = {'A_R54x60': 'R54_60', 'B_G018x60': 'GEN:IDXABL:drop=27',
             'C_R54x30': 'B6xR54_60', 'D_G018x30': 'B6xGEN:IDXABL:drop=27',
             'E_C29x60': 'GEN:KRSCAP:mode=1', 'F_C29x30': 'B6xGEN:KRSCAP:mode=1'}
    rows = [r for r in races(root, since) if all(v in r for v in names.values())]
    days = sorted({r['day'] for r in rows})
    out = {'races': len(rows), 'from': days[0] if days else None, 'to': days[-1] if days else None}
    for lab, n in names.items():
        inv = sum(r[n][0] for r in rows); pay = sum(r[n][1] for r in rows)
        top = max((r[n][1] for r in rows), default=0)
        out[lab] = {'invest': inv, 'payout': pay, 'pfs': round(100 * pay / inv, 2) if inv else None,
                    'pfs_ex_top1': round(100 * (pay - top) / inv, 2) if inv else None,
                    'hit_races': sum(1 for r in rows if r[n][2])}
    g = lambda k: out[k]['pfs'] or 0
    out['effects_pt'] = {'index_at_60': round(g('B_G018x60') - g('A_R54x60'), 2), 'index_at_30': round(g('D_G018x30') - g('C_R54x30'), 2),
                         'cut30_on_R54': round(g('C_R54x30') - g('A_R54x60'), 2), 'cut30_on_G018': round(g('D_G018x30') - g('B_G018x60'), 2),
                         'c29_vs_g018_at_60': round(g('E_C29x60') - g('B_G018x60'), 2), 'c29_vs_g018_at_30': round(g('F_C29x30') - g('D_G018x30'), 2)}
    return out


def _gen_names(root):
    """Generated variants to compute: the auto candidates AND the fixed auto_promote candidates written as GEN names
    (C29/C30/C31 ...; before 2026-11-27 these were missing here, so their rows were never computed)."""
    names = []
    try:
        st = json.loads((Path(root) / 'auto_candidates.json').read_text())
        names += [c['variant'] for c in (st.get('candidates') or {}).values()]
    except (OSError, ValueError, KeyError):
        pass
    try:   # venue-specific candidates (venue_improve, Owner 2026-11-29)
        vs = json.loads((Path(root) / 'venue_promotion.json').read_text())
        names += [c['variant'] for c in (vs.get('candidates') or {}).values()]
    except (OSError, ValueError, KeyError):
        pass
    try:
        from runtime.local_autopilot import auto_promote
        names += [v for v, _ in auto_promote.CANDIDATES.values() if str(v).startswith('GEN:')]
    except Exception:
        pass
    return tuple(dict.fromkeys(names))


def _market_order(day_dir, key):
    try:
        from runtime.local_autopilot import role_shadow
        return role_shadow._pops(day_dir, key)
    except Exception:
        return []


def evaluate(root, since=None):
    rs = races(root, since)
    agg = {}
    for name in ('R54_60', 'MIX_P2BOX20', 'P2BOX20_ONLY', 'MIX_WAXIS_TRIO', 'KEEP_MEC_TRIO20', 'THIRD3_BY_PAIR', 'W_PLUS_TOP2POP_60',
                 'CORE_LAYER_60', 'NOBET_LOWINFO'):
        v = [r[name] for r in rs]
        inv, pay = sum(x[0] for x in v), sum(x[1] for x in v)
        top = max((x[1] for x in v), default=0)
        vs = sorted(v, key=lambda x: -x[1])
        inv_x, pay_x = sum(x[0] for x in vs[1:]), sum(x[1] for x in vs[1:])
        agg[name] = {'races': len(v), 'invest': inv, 'payout': pay, 'pfs': round(100 * pay / inv, 1) if inv else None,
                     'pfs_ex_top1': round(100 * pay_x / inv_x, 1) if inv_x else None,
                     'hit_but_loss': sum(1 for x in v if x[2] and x[1] < x[0]),
                     'hit_races': sum(1 for x in v if x[2]), 'points_per_race': round(sum(x[3] for x in v) / len(v), 1) if v else None,
                     'top1_payout_share': round(100 * top / pay, 1) if pay else None,
                     'pfs_ci95': sm.boot_ci([(x[0], x[1]) for x in v]) if v else None}
    return {'profile': PROFILE, 'races': len(rs), 'variants': agg, 'production_change': 'NONE (evidence only)'}


def factor4_md(f):
    if not f.get('races'):
        return '## 4群比較（指数 × 点数）\n\n- 対象レースなし\n'
    L = ['## 4群比較（指数 × 点数、同じレース・凍結券の再生）', '',
         f"- 対象 {f['races']}R（{f['from']}〜{f['to']}）。A=60点方式×60点／B=G018（ASI除去）×60点／C=60点方式×30点／D=G018×30点（12/10〜12/12の配信）／E=C29×60点／F=C29×30点（12/13からの配信）", '',
         '| 群 | 投資 | 払戻 | 回収率 | 最大払戻除外 | 的中R |', '|---|---|---|---|---|---|']
    for k in ('A_R54x60', 'B_G018x60', 'C_R54x30', 'D_G018x30', 'E_C29x60', 'F_C29x30'):
        v = f[k]
        L.append(f"| {k} | {v['invest']:,} | {v['payout']:,} | {v['pfs']}% | {v['pfs_ex_top1']}% | {v['hit_races']} |")
    e = f['effects_pt']
    L += ['', f"- ASI除去の効果：60点で {e['index_at_60']:+}pt／30点で {e['index_at_30']:+}pt",
          f"- 30点化の効果：60点方式で {e['cut30_on_R54']:+}pt／G018で {e['cut30_on_G018']:+}pt（記述統計。採否は auto_promote・auto_policy の事前登録条件）",
          f"- C29（12/13から）と G018 の差：60点で {e['c29_vs_g018_at_60']:+}pt／30点で {e['c29_vs_g018_at_30']:+}pt", '']
    return '\n'.join(L)


KRSF_ARMS = {'現行': 'R54_60', 'C40': 'GEN:PYR:v=0', 'C43': 'GEN:STATPYR:arm=0', 'C47': 'GEN:KRSF:v=0'}


INTERACT = {'現行R54': 'R54_60', 'C40': 'GEN:PYR:v=0', 'C41': 'GEN:PYR:v=1', 'C42': 'GEN:STATPL:arm=0',
            'C43': 'GEN:STATPYR:arm=0', 'C46': 'GEN:PYR2:v=0', 'C47': 'GEN:KRSF:v=0'}


def interaction(root, since='2026-12-17'):
    """C40-C47 (60-point layer) x B6/B7 (30-point cut) on the same races (ChatGPT 12/17 art.2). Descriptive only:
    combinations are not candidates; adoption stays with each layer's pre-registered rule."""
    from datetime import datetime as _dt
    sn = _dt.fromisoformat(since + 'T00:00:00+09:00')
    rows = [r for r in races(root, sn) if all(p + v in r for v in INTERACT.values() for p in ('', 'B6x', 'B7x'))]
    out = {'since': since, 'races': len(rows), 'arms': {}}
    for lab, n in INTERACT.items():
        d = {}
        for cut, k in (('60', n), ('B6', 'B6x' + n), ('B7', 'B7x' + n)):
            d[cut] = robust([r[k] for r in rows], [r['key'].split('_')[0] for r in rows], [r.get('post') for r in rows])
        out['arms'][lab] = d
    return out


def _post_of(day_dir, key):
    """queue.json の発走時刻（post_current）。無ければ None（記録用、CP034）。"""
    try:
        return json.loads((Path(day_dir) / 'queue.json').read_text())['races'][key]['post_current']
    except (OSError, ValueError, KeyError, TypeError):
        return None


def post_order_streak(settled, posts):
    """発走時刻順の最大連敗（記録のみ、Drive HQ3_LOCAL_CP034 2026-12-27）。従来の max_loss_streak は
    races() の並び（日付・場・競走番号）で数えるため発走時刻順と異なり得る。同時刻の組は順序を決められないので
    連敗の下限・上限（同時刻の組の中を負け先・負け後に並べ替えた範囲）と同時刻の組数を返す。時刻不明があれば None。"""
    from datetime import datetime as _dt
    if not settled or not posts or len(posts) != len(settled) or any(p is None for p in posts):
        return None
    try:
        ts = [_dt.fromisoformat(p) for p in posts]
    except (TypeError, ValueError):
        return None
    if any(t.tzinfo is None for t in ts):
        return None
    groups = {}
    for t, x in zip(ts, settled):
        groups.setdefault(t, []).append(x[1] < x[0])
    order = [groups[t] for t in sorted(groups)]

    # 上限：各組の中で負けを組の両端に寄せる（前の組からの連敗は組の先頭、次へは組の末尾に負けを置く）。
    run = best = 0
    for g in order:
        L, n = sum(g), len(g)
        if L == n:
            run += n
            best = max(best, run)
            continue
        best = max(best, run + L)        # 負けをすべて組の先頭に置いた場合
        run = L                          # 末尾に負けを寄せて次の組へつなぐ
        best = max(best, run)
    hi = best
    # 下限（保守的な下界）：各組の中で負けを勝ちで区切る（組内の負けは勝ちの数+1 区画に分けられる）。
    run = best = 0
    for g in order:
        L, n = sum(g), len(g)
        if L == n:
            run += n
            best = max(best, run)
            continue
        W = n - L
        per = -(-L // (W + 1)) if L else 0   # 組内で避けられない最長の負けの塊
        best = max(best, per)
        run = 0                               # 組の両端に勝ちを置いて前後の連敗を切る
    lo = best
    return {'max_loss_streak_post_low': lo, 'max_loss_streak_post_high': hi,
            'post_tie_groups': sum(1 for g in order if len(g) > 1)}


def robust(settled, venues=None, posts=None):
    """PFS with its fragility (ChatGPT 12/18): without the top 1 / top 3 payouts, net, share of profitable races,
    longest run of losing races, and PFS by venue. settled: per-race (invest, payout, hit, ...) in post order."""
    inv = sum(x[0] for x in settled); pay = sum(x[1] for x in settled)
    pays = sorted((x[1] for x in settled), reverse=True)
    pf = lambda p, i: round(100 * p / i, 2) if i else None
    run = best = 0
    for x in settled:
        run = run + 1 if x[1] < x[0] else 0
        best = max(best, run)
    out = {'pfs': pf(pay, inv), 'pfs_ex_top1': pf(pay - sum(pays[:1]), inv), 'pfs_ex_top3': pf(pay - sum(pays[:3]), inv),
           'net': pay - inv, 'hits': sum(1 for x in settled if x[2]),
           'profit_rate': round(100 * sum(1 for x in settled if x[1] > x[0]) / len(settled), 1) if settled else None,
           'max_loss_streak': best}
    if venues:
        by = {}
        for v, x in zip(venues, settled):
            a = by.setdefault(v, [0, 0]); a[0] += x[0]; a[1] += x[1]
        out['by_venue'] = {v: pf(a[1], a[0]) for v, a in sorted(by.items())}
    if posts is not None:
        out['post_order'] = post_order_streak(settled, posts)
    return out


def interaction_md(x):
    L = ['', f"**60点層（C40〜C47）× 30点の絞り方（B6・B7）の相互作用（{x['since']}〜・同じ{x['races']}R・記述のみ、組合せは候補にしない）**", '',
         '| 方式 | 60点 PFS | B6 PFS | B7 PFS | B7−B6 純損益差 |', '|---|---|---|---|---|']
    for lab, d in x['arms'].items():
        L.append(f"| {lab} | {d['60']['pfs']}% | {d['B6']['pfs']}% | {d['B7']['pfs']}% | {d['B7']['net'] - d['B6']['net']:+,}円 |")
    L += ['', '60点の頑健性（最大払戻1R・3R除外、純損益、黒字レース率、最大連続赤字、競馬場別）', '',
          '| 方式 | PFS | 上位1R除外 | 上位3R除外 | 純損益 | 黒字率 | 最大連敗 | 競馬場別 |', '|---|---|---|---|---|---|---|---|']
    for lab, d in x['arms'].items():
        a = d['60']
        bv = ' '.join(f"{v}{p}%" for v, p in (a.get('by_venue') or {}).items())
        L.append(f"| {lab} | {a['pfs']}% | {a['pfs_ex_top1']}% | {a['pfs_ex_top3']}% | {a['net']:+,}円 | {a['profit_rate']}% | {a['max_loss_streak']} | {bv} |")
    return '\n'.join(L) + '\n'


def krsf_report(root, since='2026-12-17'):
    """C47 forward follow-up (ChatGPT 12/16 KRSF): same races, 60 and delivered 30 points, overall and by structure,
    against the current method and BOTH fixed arms (C40 always / C43 always), so the value of switching itself shows.
    Also how readable each structure is (model top horse wins / winner in model top-2) and C47's choices (incl.
    fallbacks). Descriptive; adoption stays with auto_promote's pre-registered rule."""
    from datetime import datetime as _dt
    sn = _dt.fromisoformat(since + 'T00:00:00+09:00') if isinstance(since, str) else since
    rows = [r for r in races(root, sn) if all(v in r and 'B6x' + v in r for v in KRSF_ARMS.values())]

    def agg(rs, name):
        v = [r[name] for r in rs]
        inv = sum(x[0] for x in v); pay = sum(x[1] for x in v); top = max((x[1] for x in v), default=0)
        return {'races': len(v), 'pfs': round(100 * pay / inv, 2) if inv else None,
                'pfs_ex_top1': round(100 * (pay - top) / inv, 2) if inv else None,
                'hit_rate': round(100 * sum(1 for x in v if x[2]) / len(v), 1) if v else None}
    out = {'since': str(since), 'races': len(rows), 'overall': {}, 'by_structure': {}, 'readability': {}, 'choices': {}}
    for lab, n in KRSF_ARMS.items():
        out['overall'][lab] = {'60': agg(rows, n), '30': agg(rows, 'B6x' + n)}
    for st in ('一強', '二強', '三強', '上位混戦', '全面混戦', None):
        rs = [r for r in rows if r.get('struct') == st]
        if not rs:
            continue
        k = st or 'モデルなし'
        out['by_structure'][k] = {lab: {'60': agg(rs, n), '30': agg(rs, 'B6x' + n)} for lab, n in KRSF_ARMS.items()}
        rr = [r for r in rs if r.get('order3')]
        if rr:
            out['readability'][k] = {'races': len(rr),
                                     'model_top_wins': round(100 * sum(r['order3'][0] == r['struct_top'] for r in rr) / len(rr), 1)}
    for r in rows:
        c = r.get('krsf_choice') or {}
        key = f"{c.get('choice')}:{c.get('reason')}"
        out['choices'][key] = out['choices'].get(key, 0) + 1
    return out


def krsf_md(f):
    L = ['## KRSF 構造切替（C47）の追跡', '', f"- 対象 {f['races']}R（{f['since']} 以降、同じレース・凍結券）。採否は事前登録の自動判定", '',
         '| 方式 | 60点 | 30点 | 30点・最大払戻除外 | 的中率(30) |', '|---|---|---|---|---|']
    for lab, v in f['overall'].items():
        L.append(f"| {lab} | {v['60']['pfs']}% | {v['30']['pfs']}% | {v['30']['pfs_ex_top1']}% | {v['30']['hit_rate']}% |")
    L += ['', '| 構造 | R | 1位の馬の勝率 | 現行(30) | C40(30) | C43(30) | C47(30) |', '|---|---|---|---|---|---|---|']
    for st, v in f['by_structure'].items():
        rd = (f['readability'].get(st) or {}).get('model_top_wins')
        L.append(f"| {st} | {v['現行']['30']['races']} | {rd}% | " + ' | '.join(f"{v[a]['30']['pfs']}%" for a in ('現行', 'C40', 'C43', 'C47')) + ' |')
    L += ['', '- C47 の選択：' + '、'.join(f'{k} {n}R' for k, n in sorted(f['choices'].items())), '']
    return '\n'.join(L)
