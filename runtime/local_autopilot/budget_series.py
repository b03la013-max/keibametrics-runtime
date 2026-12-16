"""Budget-changing research series (Owner 2026-11-26 22:31 「する」): fewer points or no bet in races the formal
prediction itself marks as uncertain. Since 2026-11-28 (Owner 「改善は承認無しで」) the point-reducing series are adopted
automatically by auto_policy (100R rule); the no-bet series stay research only (purchase policy 毎レース購入).
the 60-point cap, the purchase policy and the delivery are untouched. Thresholds and series are frozen in
profiles/KM_LOCAL_BUDGET_SERIES_PREREG_20261127.json; races before its first eligible day are an in-sample reference.
"""
from __future__ import annotations

import json
from pathlib import Path

from runtime.local_autopilot import five
from runtime.local_autopilot import shadow_measure as sm

REPO = Path(__file__).resolve().parents[2]
PREREG = json.loads((REPO / 'profiles' / 'KM_LOCAL_BUDGET_SERIES_PREREG_20261127.json').read_text())
GAP = PREREG['thresholds']['top2_gap_low']
FIRST = PREREG['first_eligible_day']
HALF = 30


KEEP_TRIO_FROM = '2026-12-17'   # races on/after this day: the cut keeps the trio protection (forward only)


def _half(tickets, ranking, n=HALF, keep_trio=False, w3=1.0):
    """Cut to n tickets: MEC tier, then the ranking. keep_trio: TRIO tickets first, so a trio-protection variant
    (C32-C34) still delivers its trios; until 12/16 the cut dropped every one of them, and the delivered ticket set
    did not contain them (212R since 12/10). The 60-point R54 tickets hold no TRIO, so it changes nothing for them."""
    tier = {'CORE': 0, 'PROTECTION': 1, 'TAIL': 2}
    pos = {int(h): i for i, h in enumerate(ranking)}
    order = sorted(range(len(tickets)), key=lambda i: (-1 if keep_trio and tickets[i].get('bet_type') == 'TRIO'
                                                        else tier.get(str(tickets[i].get('mec_tier')), 3),
                                                        _rank_sum(tickets[i], pos, w3), i))
    return [tickets[i] for i in order[:n]]


def _rank_sum(t, pos, w3=1.0):
    """Sum of the horses' ranking positions; w3 < 1 weighs a 三連単's third horse less (KSDF-001: the third place is
    flatter than the product of win probabilities; on 12/16 the cut removed correct 三連単 whose third was ranked 6-7)."""
    sel = [int(x) for x in t['selection']]
    ws = (1.0, 1.0, w3) if t.get('bet_type') == 'TRIFECTA' else (1.0,) * len(sel)
    return sum(w * pos.get(h, 99) for w, h in zip(ws, sel))


def plan_for(tk, rank, gap, robust, keep_trio=False):
    """Ticket plan of every series for one race (also used live by auto_policy.apply_budget)."""
    low_gap = gap is not None and gap <= GAP
    krs_d = robust == 'D'
    def cut(n=HALF):   # same cut, with the trio rule for this race
        return _half(tk, rank, n, keep_trio)
    return {'B0_DELIVERED': tk, 'B1_GAP_SKIP': [] if low_gap else tk, 'B2_GAP_HALF': cut() if low_gap else tk,
            'B3_KRSD_SKIP': [] if krs_d else tk, 'B4_ANY_HALF': cut() if (low_gap or krs_d) else tk,
            'B5_ALL20': cut(20), 'B6_ALL30': cut(30),
            'B7_ALL30_W3H': _half(tk, rank, 30, keep_trio, w3=0.5),   # R24: research series (third horse weighed 0.5)
            'B7F_FIXED_MIX': _fixed_mix(tk, rank, keep_trio)}          # R24-P2: cause analysis only (not adoptable)


def _fixed_mix(tk, rank, keep_trio=False):
    """B7 with B6's bet-type mix fixed for EVERY bet type (ChatGPT 12/17 art.2): per bet type as many tickets as B6
    keeps, chosen within that type by the w3=0.5 order, so only the third-horse weight differs from B6."""
    from collections import Counter
    n = Counter(x.get('bet_type') for x in _half(tk, rank, 30, keep_trio))
    out = []
    for bt, k in n.items():
        out += _half([x for x in tk if x.get('bet_type') == bt], rank, k, keep_trio, w3=0.5)
    return out


def race_rows(root):
    """-> [{'day', 'key', 'phase', series: (invest, payout)}] in post order. B0 = the tickets before any automatic
    budget policy (auto_policy keeps them in summary['tickets_before_budget'])."""
    rows = {(r['day'], r['key']): r for r in five._race_rows(root)}
    EXCLUDED.clear()
    out = []
    from runtime.local_autopilot import checkpoint10
    for sp in sorted(Path(root).glob('20??-??-??/formal/*.summary.json')):
        key, day = sp.name.split('.')[0], sp.parent.parent.name
        r = rows.get((day, key))
        if checkpoint10.delivered_revision(sp.parent.parent, key) == 2:
            if not (sp.parent / 'rev2' / sp.name).exists():   # never fall back to Rev1 (ChatGPT R24-P2 art.2)
                EXCLUDED.append({'day': day, 'key': key, 'reason': 'REV2_DELIVERED_SOURCE_MISSING'})
                continue
            sp = sp.parent / 'rev2' / sp.name   # the delivered revision (as live), not Rev1 (ChatGPT 12/16 R24 audit)
        sm_ = five._load(sp) or {}
        res = five._load(Path(root) / day / f'{key}.result.json') or {}
        if r:   # 能力差・KRS頑健度 from the same revision as the tickets (ChatGPT 12/17 art.2; five reads Rev1)
            r = dict(r, **_gap_robust(sp.parent, key, sm_.get('ranking')))
        tk = sm_.get('tickets_before_budget') or sm_.get('tickets')
        if not r or not res.get('payouts') or not tk:
            continue
        ns = set(res.get('non_starters') or []) | set(res.get('non_starters_inferred') or [])
        rank = [int(x) for x in sm_.get('ranking') or []]
        row = {'day': day, 'key': key, 'phase': 'forward' if day >= FIRST else 'reference',
               'loss_stage': loss_stage(sm_, res), 'ticket_path': ticket_path(sm_, res)}
        # same cut as live auto_policy.apply_budget: trio rule from KEEP_TRIO_FROM (ChatGPT 12/16 R24 audit P0-1)
        for nm, t in plan_for(tk, rank, r['gap'], r['robust'], keep_trio=day >= KEEP_TRIO_FROM).items():
            inv, pay, _ = sm.settle([(x['bet_type'], [int(y) for y in x['selection']]) for x in t], res['payouts'], ns)
            row[nm] = (inv, pay)
        out.append(row)
    return out


def _gap_robust(fd, key, ranking):
    """Top-2 overall gap and the KRS robustness of the top horse, from one revision's own files (as live apply_budget)."""
    num = five._load(fd / f'{key}.numerical_prediction.json') or {}
    ov = sorted((float(x['overall']) for x in num.get('runner_scores') or []), reverse=True)
    ku = five._load(fd / f'{key}.krs_prediction_utility.json') or {}
    rob = {int(x['horse_no']): x.get('Robustness') for x in ku.get('summary') or []}
    rank = [int(x) for x in ranking or []]
    return {'gap': (ov[0] - ov[1]) if len(ov) > 1 else None, 'robust': rob.get(rank[0]) if rank else None}


SERIES_FROM = {'B7_ALL30_W3H': '2026-12-17', 'B7F_FIXED_MIX': '2026-12-17'}   # own forward start; earlier = REPLAY
EXCLUDED = []   # races left out of the series, with the reason (filled by race_rows)


def ticket_path(summary, res):
    """Ticket-level path of the race's winning combinations (ChatGPT R24-P2 art.3): each paid combination is
    NOT_FORMED (not in the signed MEC) / LOST_MEC_TO_60 / LOST_60_TO_30 / KEPT, so a race that hit the 馬単 but lost
    the 三連単 is recorded as both."""
    pay = res.get('payouts') or {}
    keyset = lambda lst: {(x['bet_type'], '-'.join(map(str, sorted(map(int, x['selection'])) if x['bet_type'] == 'TRIO'
                                                         else map(int, x['selection'])))) for x in lst or []}
    mec, t60 = keyset(summary.get('signed_final_tickets')), keyset(summary.get('tickets_before_budget') or summary.get('tickets'))
    t30 = keyset(summary.get('tickets'))
    nf = 'NOT_FORMED' if summary.get('signed_final_tickets') else 'SOURCE_MISSING'   # no MEC original: unknown, not NOT_FORMED
    out = {}
    for bt in ('EXACTA', 'TRIO', 'TRIFECTA'):
        for combo in (pay.get(bt) or {}):
            k = (bt, combo)
            out[f'{bt}:{combo}'] = ('KEPT' if k in t30 else 'LOST_60_TO_30' if k in t60 else
                                    'LOST_MEC_TO_60' if k in mec else nf)
    return out


def loss_stage(summary, res):
    """Where the race's winning tickets went: NOT_FORMED (none in the signed MEC), LOST_MEC_TO_60, LOST_60_TO_30,
    KEPT (a winning ticket was delivered), or None when there is nothing to tell."""
    pay = res.get('payouts') or {}

    def wins(lst):
        out = set()
        for x in lst or []:
            b, sel = x['bet_type'], [int(y) for y in x['selection']]
            k = '-'.join(map(str, sorted(sel) if b == 'TRIO' else sel))
            if (pay.get(b) or {}).get(k):
                out.add((b, k))
        return out
    mec, t60, t30 = wins(summary.get('signed_final_tickets')), wins(summary.get('tickets_before_budget') or summary.get('tickets')), wins(summary.get('tickets'))
    if not pay:
        return None
    if t30:
        return 'KEPT'
    if t60:
        return 'LOST_60_TO_30'
    if mec:
        return 'LOST_MEC_TO_60'
    return 'NOT_FORMED' if summary.get('signed_final_tickets') else 'SOURCE_MISSING'   # ChatGPT 12/17 art.2


def series(root, rows=None):
    """-> {'forward': {series: [(day, inv, pay)]}, 'reference': {...}} in post order. A series with its own start
    (SERIES_FROM) counts as forward only from that day."""
    out = {'forward': {}, 'reference': {}}
    for row in rows if rows is not None else race_rows(root):
        for nm, v in row.items():
            if nm.startswith('B') and isinstance(v, tuple):
                ph = row['phase'] if row['day'] >= SERIES_FROM.get(nm, '') else 'reference'
                out[ph].setdefault(nm, []).append((row['day'], v[0], v[1]))
    return out


def b6_b7(rows, since='2026-12-17'):
    """B6, B7F (B6's bet mix) and B7 on the same races (same 60-point tickets, same 30 points), from B7's forward
    start. Investment excludes refunded tickets (shadow_measure.settle), so net = payout - investment after refunds."""
    rs = [r for r in rows if r['day'] >= since and 'B6_ALL30' in r and 'B7_ALL30_W3H' in r]
    f = lambda nm: (sum(r[nm][0] for r in rs), sum(r[nm][1] for r in rs))
    (i6, p6), (i7, p7) = f('B6_ALL30'), f('B7_ALL30_W3H')
    i7f, p7f = f('B7F_FIXED_MIX') if all('B7F_FIXED_MIX' in r for r in rs) else (0, 0)
    return {'races': len(rs), 'B6': round(100 * p6 / i6, 2) if i6 else None, 'B7': round(100 * p7 / i7, 2) if i7 else None,
            'B7F': round(100 * p7f / i7f, 2) if i7f else None,
            'net': {'B6': p6 - i6, 'B7F': p7f - i7f, 'B7': p7 - i7},
            'B7_better_races': sum(1 for r in rs if r['B7_ALL30_W3H'][1] > r['B6_ALL30'][1]),
            'B6_better_races': sum(1 for r in rs if r['B6_ALL30'][1] > r['B7_ALL30_W3H'][1])}


def loss_stages(rows, since='2026-12-17'):
    from collections import Counter
    return dict(Counter(r.get('loss_stage') for r in rows if r['day'] >= since and r.get('loss_stage')))


def report(root):
    rows = race_rows(root)
    s = series(root, rows)
    out = {ph: {nm: dict(five.risk(seq), ruin=five.ruin(seq) if seq else None, skipped=sum(1 for x in seq if x[1] == 0))
                for nm, seq in d.items()} for ph, d in s.items()}
    out['b6_b7'] = b6_b7(rows)
    out['loss_stages'] = loss_stages(rows)
    from collections import Counter
    out['ticket_paths'] = dict(Counter(v for r in rows if r['day'] >= '2026-12-17'
                                       for v in (r.get('ticket_path') or {}).values()))
    out['excluded'] = {'races': len(EXCLUDED), 'reasons': dict(Counter(e['reason'] for e in EXCLUDED))}
    return out


def md(rep):
    L = ['', '**KSP-03 予算を変える系列（点数を減らす B2・B4・B5・B6 は auto_policy が100Rで自動採否。見送りの B1・B3 は毎レース購入の方針のため研究のみ）**', '',
         f'1位と2位の差 <= {GAP}（事前固定）または KRS 頑健度 D のレースで、見送り／上位30点に減らした場合。', '',
         '| 期間 | 系列 | R | 見送り | 投資 | PFS | 最大払戻除く | 最大ドローダウン | 仮想30万円・300Rで0円 |', '|---|---|---|---|---|---|---|---|---|']
    for ph, lab in (('forward', f'{FIRST}〜（判断用。B7 は 12/17〜）'), ('reference', '〜11/26（参考）・B7 は 12/16 以前の再生')):
        for nm, x in (rep.get(ph) or {}).items():
            L.append(f"| {lab} | {nm} | {x['races']} | {x['skipped']} | {x['invest']:,}円 | {x['pfs']}% | {x['pfs_ex_top1']}% | "
                     f"{x['max_drawdown']:,}円 | {(x.get('ruin') or {}).get('ruin_share')} |")
    bb = rep.get('b6_b7') or {}
    if bb.get('races'):
        L += ['', f"B6 と B7 の同じレースでの比較（12/17〜、同じ60点・30点）：{bb['races']}R、B6 {bb['B6']}% / B7 {bb['B7']}%、"
                  f"B7 が良かった {bb['B7_better_races']}R・B6 が良かった {bb['B6_better_races']}R。"
                  f"B7F（B6と同じ券種配分）{bb.get('B7F')}%。返還控除後の純損益 B6 {bb['net']['B6']:+,}円 / B7F {bb['net']['B7F']:+,}円 / B7 {bb['net']['B7']:+,}円"]
    tp = rep.get('ticket_paths') or {}
    if tp:
        L += ['', '正解の組合せ（券単位、12/17〜）：' + '、'.join(f'{k} {v}' for k, v in sorted(tp.items()))]
    ex = rep.get('excluded') or {}
    if ex.get('races'):
        L += ['', f"比較から外したレース：{ex['races']}R（" + '、'.join(f'{k} {v}' for k, v in ex['reasons'].items()) + '）']
    ls = rep.get('loss_stages') or {}
    if ls:
        L += ['', '正解券の行方（12/17〜、配信版）：' + '、'.join(f'{k} {v}R' for k, v in sorted(ls.items()))]
    return '\n'.join(L) + '\n'
