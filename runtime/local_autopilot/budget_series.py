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
    for sp in sorted(Path(root).glob('20??-??-??/formal/*.summary.json')):
        key, day = sp.name.split('.')[0], sp.parent.parent.name
        r = rows.get((day, key))
        sm_ = five._load(sp) or {}
        res = five._load(sp.parent.parent / f'{key}.result.json') or {}
        tk = sm_.get('tickets_before_budget') or sm_.get('tickets')
        if not r or not res.get('payouts') or not tk:
            continue
        ns = set(res.get('non_starters') or []) | set(res.get('non_starters_inferred') or [])
        rank = [int(x) for x in sm_.get('ranking') or []]
        row = {'day': day, 'key': key, 'phase': 'forward' if day >= FIRST else 'reference'}
        for nm, t in plan_for(tk, rank, r['gap'], r['robust']).items():
            inv, pay, _ = sm.settle([(x['bet_type'], [int(y) for y in x['selection']]) for x in t], res['payouts'], ns)
            row[nm] = (inv, pay)
        out.append(row)
    return out


def series(root):
    """-> {'forward': {series: [(day, inv, pay)]}, 'reference': {...}} in post order."""
    out = {'forward': {}, 'reference': {}}
    for row in race_rows(root):
        for nm, (inv, pay) in row.items():
            if nm.startswith('B'):
                out[row['phase']].setdefault(nm, []).append((row['day'], inv, pay))
    return out


def report(root):
    s = series(root)
    return {ph: {nm: dict(five.risk(seq), ruin=five.ruin(seq) if seq else None, skipped=sum(1 for x in seq if x[1] == 0))
                 for nm, seq in d.items()} for ph, d in s.items()}


def md(rep):
    L = ['', '**KSP-03 予算を変える系列（点数を減らす B2・B4・B5・B6 は auto_policy が100Rで自動採否。見送りの B1・B3 は毎レース購入の方針のため研究のみ）**', '',
         f'1位と2位の差 <= {GAP}（事前固定）または KRS 頑健度 D のレースで、見送り／上位30点に減らした場合。', '',
         '| 期間 | 系列 | R | 見送り | 投資 | PFS | 最大払戻除く | 最大ドローダウン | 仮想30万円・300Rで0円 |', '|---|---|---|---|---|---|---|---|---|']
    for ph, lab in (('forward', f'{FIRST}〜（判断用）'), ('reference', '〜11/26（参考）')):
        for nm, x in (rep.get(ph) or {}).items():
            L.append(f"| {lab} | {nm} | {x['races']} | {x['skipped']} | {x['invest']:,}円 | {x['pfs']}% | {x['pfs_ex_top1']}% | "
                     f"{x['max_drawdown']:,}円 | {(x.get('ruin') or {}).get('ruin_share')} |")
    return '\n'.join(L) + '\n'
