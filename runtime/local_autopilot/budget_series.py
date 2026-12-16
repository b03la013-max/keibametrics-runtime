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
            'B7_ALL30_W3H': _half(tk, rank, 30, keep_trio, w3=0.5)}   # R24: research series (third horse weighed 0.5)


def race_rows(root):
    """-> [{'day', 'key', 'phase', series: (invest, payout)}] in post order. B0 = the tickets before any automatic
    budget policy (auto_policy keeps them in summary['tickets_before_budget'])."""
    rows = {(r['day'], r['key']): r for r in five._race_rows(root)}
    out = []
    from runtime.local_autopilot import checkpoint10
    for sp in sorted(Path(root).glob('20??-??-??/formal/*.summary.json')):
        key, day = sp.name.split('.')[0], sp.parent.parent.name
        r = rows.get((day, key))
        if checkpoint10.delivered_revision(sp.parent.parent, key) == 2 and (sp.parent / 'rev2' / sp.name).exists():
            sp = sp.parent / 'rev2' / sp.name   # the delivered revision (as live), not Rev1 (ChatGPT 12/16 R24 audit)
        sm_ = five._load(sp) or {}
        res = five._load(Path(root) / day / f'{key}.result.json') or {}
        tk = sm_.get('tickets_before_budget') or sm_.get('tickets')
        if not r or not res.get('payouts') or not tk:
            continue
        ns = set(res.get('non_starters') or []) | set(res.get('non_starters_inferred') or [])
        rank = [int(x) for x in sm_.get('ranking') or []]
        row = {'day': day, 'key': key, 'phase': 'forward' if day >= FIRST else 'reference',
               'loss_stage': loss_stage(sm_, res)}
        # same cut as live auto_policy.apply_budget: trio rule from KEEP_TRIO_FROM (ChatGPT 12/16 R24 audit P0-1)
        for nm, t in plan_for(tk, rank, r['gap'], r['robust'], keep_trio=day >= KEEP_TRIO_FROM).items():
            inv, pay, _ = sm.settle([(x['bet_type'], [int(y) for y in x['selection']]) for x in t], res['payouts'], ns)
            row[nm] = (inv, pay)
        out.append(row)
    return out


SERIES_FROM = {'B7_ALL30_W3H': '2026-12-17'}   # a series' own forward start (R24); earlier rows are REPLAY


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
    return 'NOT_FORMED'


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
    """B6 and B7 on the same races (same 60-point tickets, same 30 points), from B7's forward start."""
    rs = [r for r in rows if r['day'] >= since and 'B6_ALL30' in r and 'B7_ALL30_W3H' in r]
    f = lambda nm: (sum(r[nm][0] for r in rs), sum(r[nm][1] for r in rs))
    (i6, p6), (i7, p7) = f('B6_ALL30'), f('B7_ALL30_W3H')
    return {'races': len(rs), 'B6': round(100 * p6 / i6, 2) if i6 else None, 'B7': round(100 * p7 / i7, 2) if i7 else None,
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
                  f"B7 が良かった {bb['B7_better_races']}R・B6 が良かった {bb['B6_better_races']}R"]
    ls = rep.get('loss_stages') or {}
    if ls:
        L += ['', '正解券の行方（12/17〜、配信版）：' + '、'.join(f'{k} {v}R' for k, v in sorted(ls.items()))]
    return '\n'.join(L) + '\n'
