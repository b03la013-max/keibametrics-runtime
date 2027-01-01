"""Post-RESULT detailed review for LOCAL (地方版) races. No network, no Production change.

Re-uses what the existing closed loop already produced and only joins / reads it:
  * PAPER: frozen pre-cutoff revision (rev/<rev>.json) + its settlement (<key>.result.json)
  * FORMAL: Signed FINAL summary/receipt, the formal settlement (formal/<key>.result.json) and the
    Runtime-signed RESULT receipt, whose artifact carries post_result_learning's automatic review
    and next-race learning state (KM-FAMILY-POSTRESULT-CLOSED-LOOP-v1.0)
  * Production Full29 (formal/<key>.full29.json) for index-level evidence

Writes review/<key>.review.json + .md (sha256-bound to the FINAL receipt and result revision),
review/daily_summary.{json,md}, and review/period_summary.{json,md} (weekly / monthly).
Proposals are PROPOSED only: adoption needs genuine forward OOS + Owner review (R53); nothing here
changes a numeric policy, the Owner Static, the KRS Engine, parameter_map, MEC or capital.
"""
from __future__ import annotations

import hashlib
import json
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

PROFILE = 'KM-LOCAL-POSTRESULT-DETAILED-REVIEW-v1.0-20261116'
ADOPTION = 'PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)'
PAPER_KIND = {'単勝': 'WIN', '複勝': 'PLACE', 'ワイド': 'WIDE', '馬連': 'QUINELLA', '馬単': 'EXACTA',
              '三連複': 'TRIO', '三連単': 'TRIFECTA'}
INDEX_KEYS = ('F3S-L', 'TPI-L', 'SRI-L', 'NCI-L', 'EVI-L', 'T3I-L', 'CFI-L', 'RFI-L', 'HPI-L')


def _sha(x):
    return hashlib.sha256(json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def _load(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def _band(distance):
    try:
        d = int(distance)
    except (TypeError, ValueError):
        return 'UNKNOWN'
    return 'SPRINT(<=1300)' if d <= 1300 else 'MILE(1301-1700)' if d <= 1700 else 'MIDDLE(1701-2100)' if d <= 2100 else 'LONG(>2100)'


def _pairs_thirds(tickets):
    """Ordered head>second pairs and (head,second,third) / {trio} coverage of a ticket list
    given as (bet_type, selection[int])."""
    pairs, tri, trio, win = set(), set(), set(), set()
    for bt, sel in tickets:
        if bt in ('EXACTA', 'TRIFECTA') and len(sel) >= 2:
            pairs.add((sel[0], sel[1]))
        if bt == 'TRIFECTA' and len(sel) == 3:
            tri.add(tuple(sel))
        if bt == 'TRIO' and len(sel) == 3:
            trio.add(frozenset(sel))
        if bt == 'WIN' and sel:
            win.add(sel[0])
    return pairs, tri, trio, win


def exact_head_ranks(ranking, tickets):
    """三連単の1着欄の馬が事前順位の何位だったか（Drive 精読 HQ3_LOCAL_CP043 P0、gap n490。記録のみ）。

    1着欄が事前順位の上位k頭（k＝1着欄の頭数）とちょうど一致するか、抜けた順位（1〜最下位の1着欄の間で
    1着欄に無い順位）と、首位が1着欄に無いか（top1_absent）を残す。CP043 は 178件中37件で順位抜け、
    うち3件で首位なしを報告（研究再構成の観察で、誤作動とは認定していない）。券面・役割・点数は変えない。
    三連単が無い・順位に無い馬だけのときは None。"""
    _, tri, _, _ = _pairs_thirds(tickets)
    rank = {h: i + 1 for i, h in enumerate(ranking or [])}
    heads = {x[0] for x in tri}
    if not heads:
        return None
    hr = sorted(rank[h] for h in heads if h in rank)
    out = {'heads': len(heads), 'head_ranks': hr, 'unranked_heads': sorted(h for h in heads if h not in rank)}
    if not hr:
        return {**out, 'top_k_exact': None, 'holes': [], 'top1_absent': None}
    holes = [r for r in range(1, hr[-1] + 1) if r not in hr]
    return {**out, 'top_k_exact': not holes and not out['unranked_heads'], 'holes': holes, 'top1_absent': 1 not in hr}


def _paper_tickets(pred):
    import itertools
    out = []
    for t in pred.get('tickets') or []:
        bt = PAPER_KIND.get(t.get('k'))
        b = str(t.get('b') or '')
        if not bt:
            continue
        if bt in ('EXACTA', 'TRIFECTA'):
            legs = [[int(x) for x in leg.replace('、', ',').split(',') if x.strip().isdigit()] for leg in b.split('→')]
            for c in itertools.product(*legs):
                if len(set(c)) == len(c):
                    out.append((bt, list(c)))
        else:
            for part in b.split('/'):
                sel = [int(x) for x in part.replace(',', '-').split('-') if x.strip().isdigit()]
                if sel:
                    out.append((bt, sel))
    return out


def delivered_failure(roles, tickets, order, settle_row):
    """First material failure of the DELIVERED ticket set (sequential, no double counting):
    W miss → P2 miss → no live path in the tickets → hit but loss → NONE."""
    if settle_row.get('no_bet_reason') or not tickets:
        return 'NO_BET'
    w, s2 = (int(order[0]), int(order[1])) if len(order) >= 2 else (None, None)
    if w is None:
        return 'UNKNOWN'
    if 'W' not in (roles.get(w) or []):
        return 'PREDICTION_ROLE_W'
    if 'P2' not in (roles.get(s2) or []):
        return 'PREDICTION_ROLE_P2'
    eff, pay = settle_row.get('effective_invest') or 0, settle_row.get('payout') or 0
    if pay == 0:
        return 'TICKET_SELECTION'
    if pay < eff:
        return 'CAPITAL_EFFICIENCY'
    return 'NONE'


def delivered_coverage(tickets, order, settle_row):
    """Ticket coverage and hit-but-loss of ONE ticket set (the one that was settled), so the review flags
    describe the same object as the money (11/19 全36R反省 PFS P0-1: the Runtime auto-review flags were judged on
    the signed full MEC while the settlement was the 60-point delivered subset; KSM_07/OHI_05 profitable but
    hit_but_loss=true, OHI_03/SON_06/SON_12 exact trifecta dropped by the cap but coverage=true)."""
    st = settle_row or {}
    w, s, t = (list(order) + [None, None, None])[:3]
    pairs, tri, trio, win = _pairs_thirds(tickets)
    ex = {tuple(sel[:2]) for bt, sel in tickets if bt == 'EXACTA' and len(sel) >= 2}
    eff = st.get('effective_invest', st.get('invest')) or 0
    pay = st.get('payout') or 0
    # 12/08 全47R反省 P0③（水沢6R）：ordered_pair_ticket_coverage は「馬単 または 三連単の1-2着が正順」の構造被覆。
    # 馬単券そのものの的中と混同しないよう、経路（EXACTA / TRIFECTA_ONLY）と馬単券の的中を別の列で残す（証拠のみ）。
    ex_hit = (w, s) in ex
    via = 'EXACTA' if ex_hit else ('TRIFECTA_ONLY' if (w, s, t) in tri else None)
    return {'ordered_pair_ticket_coverage': via is not None,
            'ordered_pair_coverage_via': via,
            'exacta_ticket_hit': ex_hit,
            'top3_set_ticket_coverage': frozenset((w, s, t)) in trio,
            'ordered_exact_ticket_coverage': (w, s, t) in tri,
            'hit_but_loss': bool(0 < pay < eff)}


# KMS v1.2 第9条（Static役割捕捉40点・選択性補正 SEL）と第10条（能力順位20点・RS）の配点表
KMS_ROLE_PTS = {0: {'W': 16, 'P2': 8, 'P3': 3}, 1: {'P2': 13, 'W': 6, 'P3': 5}, 2: {'P3': 11, 'P2': 6, 'W': 3}}
KMS_RANK_PTS = (9, 6, 5)


def kms_static_parts(ranking, roles, order):
    """ケイバメトリクス精度スコアリング規格 v1.2-KMS 第5・6・9・10条の式を、その Race の役割表と事前順位に当てる。
    SEL(k,N)=(N-k)/(N-1)（役割を広げるほど捕捉点が下がる）、RS(r,N)=(N-r)/(N-1)。同じ馬が複数役割なら最も高い1つ。
    返す値は role_40（0〜40）と rank_20（0〜20）。KRS 前 Static と KRS 後の区別はしない（runtime の役割表は1つ）ので
    KMS 本体ではなく『KMS 第9・10条の式』の参考値。KMX・PFS には混ぜず、順位・役割・買い目・資金は変えない。"""
    n = len(ranking)
    if n < 2 or len(order) < 3:
        return None
    k = {r: sum(1 for h in ranking if r in roles.get(h, [])) for r in ('W', 'P2', 'P3')}
    sel = {r: (n - k[r]) / (n - 1) for r in k}
    rank = {h: i + 1 for i, h in enumerate(ranking)}
    role_pts = 0.0
    rank_pts = 0.0
    for i, h in enumerate(order[:3]):
        role_pts += max([KMS_ROLE_PTS[i][r] * sel[r] for r in roles.get(h, []) if r in KMS_ROLE_PTS[i]] or [0.0])
        if h in rank:
            rank_pts += KMS_RANK_PTS[i] * (n - rank[h]) / (n - 1)
    return {'role_40': round(role_pts, 2), 'rank_20': round(rank_pts, 2), 'sel': {r: round(v, 3) for r, v in sel.items()}}


def _zero_reason(st, eff):
    """Why the effective stake is 0: no tickets before the start, or every ticket refunded (non-starter)."""
    if eff != 0:
        return None
    return 'FULL_REFUND_NON_STARTER' if (st.get('invest') or 0) > 0 and (st.get('refund') or 0) > 0 else 'NO_TICKETS'


def outcome_class(st):
    """Four cases kept apart for learning and candidate comparison:
    CALLED_OFF (race abandoned), NO_BET_PRESTART (no tickets before the start),
    FULL_REFUND (every ticket refunded by a scratch), and HIT / MISS (PARTIAL_REFUND_* when some tickets were refunded)."""
    if st.get('abandoned') or st.get('called_off'):
        return 'CALLED_OFF'
    inv, ref = st.get('invest') or 0, st.get('refund') or 0
    eff = st.get('effective_invest', inv - ref)
    if inv == 0:
        return 'NO_BET_PRESTART'
    if eff == 0:
        return 'FULL_REFUND'
    base = 'HIT' if (st.get('payout') or 0) > 0 else 'MISS'
    return f'PARTIAL_REFUND_{base}' if ref else base


def _with_non_starters(day_dir, key, st):
    """The queue settlement of older days lacks non_starters; take them from the settled result files."""
    if st.get('non_starters') or st.get('non_starters_inferred'):
        return st
    for p in (Path(day_dir) / f'{key}.result.json', Path(day_dir) / 'formal' / f'{key}.result.json'):
        d = _load(p) if p.exists() else None
        if d and (d.get('non_starters') or d.get('non_starters_inferred')):
            return {**st, 'non_starters': d.get('non_starters') or [],
                    'non_starters_inferred': d.get('non_starters_inferred') or []}
    return st


def dead_heat(order, payouts):
    """Horses sharing 2nd / 3rd place, read from the official 馬単 / 三連単 payouts (the order list shows only one of
    them; 佐賀1R 12/19: 4 and 8 dead-heated for 2nd and the review counted 8 as missed). {} when none."""
    if len(order) < 3 or not payouts:
        return {}
    keys = lambda bt: [tuple(int(x) for x in str(c).split('-')) for c in (payouts.get(bt) or {})]
    out = {}
    sec = {c[1] for c in keys('EXACTA') if len(c) == 2 and c[0] == order[0]}
    if len(sec) > 1:
        out[2] = sorted(sec)
    thi = {c[2] for c in keys('TRIFECTA') if len(c) == 3 and c[0] == order[0] and c[1] in (sec or {order[1]})} - sec
    if len(thi) > 1:
        out[3] = sorted(thi)
    return out


def _track(name, ranking, roles, tickets, order, settle_row, marks=None, ties=None):
    """Common evaluation of one decision track (PAPER or FORMAL) against the official order."""
    pos = {h: i + 1 for i, h in enumerate(order)}
    rank = {h: i + 1 for i, h in enumerate(ranking)}
    w, s, t = (order + [None, None, None])[:3]
    ties = ties or {}
    if ties.get(2):   # a dead heat counts as captured when any tied horse holds the role (both kept in 'dead_heat')
        s = next((h for h in ties[2] if 'P2' in roles.get(h, [])), s)
    if ties.get(3):
        t = next((h for h in ties[3] if 'P3' in roles.get(h, [])), t)
    pairs, tri, trio, win = _pairs_thirds(tickets)
    heads = {p[0] for p in pairs} | win
    horses = [{'no': h, 'pre_rank': rank[h], 'mark': (marks or {}).get(str(h)) or (marks or {}).get(h),
               'roles': roles.get(h, []), 'finish': pos.get(h)} for h in ranking]
    ev = {
        'winner_pre_rank': rank.get(w), 'second_pre_rank': rank.get(s), 'third_pre_rank': rank.get(t),
        'winner_in_W': 'W' in roles.get(w, []), 'second_in_P2': 'P2' in roles.get(s, []),
        'third_in_P3': 'P3' in roles.get(t, []),
        'top3_capture': len(set(ranking[:3]) & {w, s, t}), 'top4_capture': len(set(ranking[:4]) & {w, s, t}),
        'winner_is_ticket_head': w in heads,
        'head_local_p2': (w, s) in pairs if w in heads else None,
        'pair_conditioned_third': ((w, s, t) in tri or frozenset((w, s, t)) in trio) if (w, s) in pairs or
        frozenset((w, s, t)) in trio else None,
        'trio_set_covered': frozenset((w, s, t)) in trio or (w, s, t) in tri,
        'exact_head_ranks': exact_head_ranks(ranking, tickets),   # CP043 n490 1着欄の順位抜け（記録のみ）
        # Coverage is reported with set size (Charter R1 §11 Coverage ≠ Discrimination; v5.0-SHADOW §10 role set)
        'role_set_size': {r: sum(1 for h in ranking if r in roles.get(h, [])) for r in ('W', 'P2', 'P3')},
        'field_size': len(ranking),
        'kms_static_parts': kms_static_parts(ranking, roles, order),   # KMS v1.2 第9・10条（参考値）
        'dead_heat': {str(k): {'horses': v, 'in_role': [h for h in v if ('P2' if k == 2 else 'P3') in roles.get(h, [])]}
                      for k, v in ties.items()} or None,
    }
    st = settle_row or {}
    eff = st.get('effective_invest', st.get('invest'))
    money = {'invest': st.get('invest'), 'refund': st.get('refund'), 'effective_invest': eff,
             'payout': st.get('payout'), 'profit_loss': (st.get('payout') or 0) - (eff or 0) if eff is not None else None,
             'pfs': round(100 * st['payout'] / eff, 1) if eff else None,
             'no_bet': bool(eff == 0), 'no_bet_reason': st.get('no_bet_reason') or _zero_reason(st, eff),
             'outcome_class': outcome_class(st)}
    return {'track': name, 'ranking': ranking, 'horses': horses, 'evaluation': ev, 'settlement': money,
            'ticket_coverage': delivered_coverage(tickets, order, st),
            'first_failure': (st.get('diagnosis') or {}).get('first_failure')}


def _index_evidence(full29, order):
    """Where the actual top3 sat on the Production Full29 indices (not consumed by ranking; evidence only)."""
    if not full29 or not full29.get('runners'):
        return {'status': 'UNKNOWN', 'reason': 'NO_PRODUCTION_FULL29'}
    rows = {int(r['no']): r['indices'] for r in full29['runners']}
    out = {}
    for idx in INDEX_KEYS:
        vals = sorted(((v.get(idx) if v.get(idx) is not None else -1), h) for h, v in rows.items())
        order_by = [h for _, h in sorted(vals, reverse=True)]
        if not any(v.get(idx) is not None for v in rows.values()):
            continue
        out[idx] = {'winner_rank': order_by.index(order[0]) + 1 if order and order[0] in order_by else None,
                    'top3_in_index_top3': len(set(order_by[:3]) & set(order[:3]))}
    cov = full29.get('numeric_coverage') or {}
    neutral = cov.get('ruled_neutral_count'), cov.get('required_count')
    best = sorted(((v['winner_rank'] or 99, k) for k, v in out.items()))[:3]
    return {'status': 'OBSERVED', 'per_index': out, 'ruled_neutral_share': (round(neutral[0] / neutral[1], 3)
            if neutral[0] is not None and neutral[1] else None),
            'indices_ranking_winner_best': [k for _, k in best]}


def result_ref_gaps(refs):
    """Fields that must exist when the formal settlement claims a verified RESULT (ChatGPT 12/05 24R RED-1, P0-2).

    12/05: 17 reviews read an undelivered Rev2 folder (fixed 7655c077) and kept result_receipt_verified=true from the
    delivered side while the RESULT receipt SHA / settlement of the folder they read were null. A verified flag
    without the referenced RESULT is a broken join, not a verified race. Evidence only: the review raises a P0
    proposal; settlement, tickets and KRS are unchanged."""
    refs = refs or {}
    if not refs.get('result_receipt_verified'):
        return []
    return [k for k in ('result_receipt_sha256', 'signed_final_settlement', 'final_receipt_sha256') if refs.get(k) is None]


def _proposal(pid, tier, layer, title, evidence, scope, falsify, oos, metric):
    return {'id': pid, 'tier': tier, 'layer': layer, 'title': title, 'evidence': evidence, 'scope': scope,
            'falsification': falsify, 'next_forward_oos': oos, 'expected_metric': metric, 'status': ADOPTION}


def build(day_dir, key, r):
    day_dir = Path(day_dir)
    st = _with_non_starters(day_dir, key, r.get('settlement') or {})
    order = [int(x) for x in st.get('order') or []]
    ties = dead_heat(order, (_load(day_dir / f'{key}.result.json') or {}).get('payouts'))
    if len(order) < 3:
        return None
    venue = r.get('venue_id') or key[:3]
    f = r.get('formal') or {}
    from runtime.local_autopilot.checkpoint10 import effective_dir
    fdir = effective_dir(day_dir, key)    # Revision 2 when the T-10 check re-signed, else Revision 1
    sm = _load(fdir / f'{key}.summary.json') if f.get('status') == 'SIGNED_FINAL' else None
    src = _load(fdir / f'{key}.source_receipt.json') if sm else None
    head = ((src or {}).get('artifact') or {}).get('rakuten_card_header') or {}
    distance = head.get('distance') or r.get('distance')
    scope = {'venue': venue, 'distance': distance, 'distance_band': _band(distance), 'surface': head.get('surface')}

    # PAPER (frozen pre-cutoff revision)
    rev = st.get('revision')
    pf = _load(day_dir / 'rev' / f'{rev}.json') if rev else None
    paper = None
    if pf:
        pred = pf['prediction']
        rk = [int(x['no']) for x in pred['ranking']]
        pr = pf.get('roles') or {}
        proles = defaultdict(list)
        for role in ('W', 'P2', 'P3'):
            v = pr.get(role)
            for h in (v if isinstance(v, list) else [v]):
                if h is not None:
                    proles[int(h)].append(role)
        prow = dict(st)
        prow['diagnosis'] = st.get('diagnosis')
        paper = _track('PAPER', rk, proles, _paper_tickets(pred), order, prow,
                       {str(x['no']): x.get('mark') for x in pred['ranking']}, ties)
        paper['refs'] = {'revision': rev, 'ticket_sha256': pf.get('ticket_sha256'), 'frozen_at': pf.get('frozen_at')}
        paper['pace_view'] = pred.get('pace')

    # FORMAL (Signed FINAL + signed RESULT)
    formal, auto, learning, rr = None, None, None, None
    if sm:
        fr = _load(fdir / f'{key}.result.json') or {}
        rr = _load(fdir / f'{key}.result_receipt.json') or {}
        art = rr.get('artifact') or {}
        auto = art.get('automatic_post_result_review')
        learning = art.get('automatic_next_race_learning_state')
        froles = {int(h): v for h, v in (sm.get('roles') or {}).items()}
        ft = [(t['bet_type'], [int(x) for x in t['selection']]) for t in sm.get('tickets') or []]
        fs = dict(fr)
        fs['no_bet_reason'] = 'CAPITAL_POLICY_NO_BET' if sm.get('no_bet') else None
        formal = _track('FORMAL_RECOMMENDATION', [int(x) for x in sm.get('ranking') or []], froles, ft, order, fs,
                        sm.get('marks'), ties)
        formal['refs'] = {'final_receipt_sha256': sm.get('final_receipt_sha256'),
                          'result_receipt_sha256': rr.get('receipt_sha256'),
                          'result_receipt_verified': (r.get('formal_settlement') or {}).get('result_receipt_verified'),
                          'krs_input_mode': sm.get('krs_input_mode'), 'authority': (sm.get('authority') or {}).get('manifest_id'),
                          'prediction_consumer': sm.get('prediction_consumer'),
                          'local_ticket_cap_sha256': sm.get('local_ticket_cap_sha256'),
                          'signed_final_ticket_count': sm.get('signed_final_ticket_count'),
                          'signed_final_total_investment': sm.get('signed_final_total_investment'),
                          'signed_final_settlement': fr.get('signed_final_settlement')}
        # P0-1 (2026-11-19): the Runtime review judges the signed FULL MEC; the delivered recommendation is the
        # capped subset. Classify the delivered tickets locally and keep the Runtime label under its own name.
        formal['first_material_failure_runtime_full_mec'] = ((auto or {}).get('failure_localization') or {}).get('first_material_failure')
        formal['first_material_failure'] = delivered_failure(froles, ft, order, fr)
        # the label above is judged on the roles; tickets added outside the roles can still hit (水沢4R・7R 12/20)
        formal['hit_despite_role_miss'] = bool((fr.get('payout') or 0) > 0
                                               and formal['first_material_failure'].startswith('PREDICTION_ROLE'))
        formal['refs'].update(
            effective_revision='REVISION_2' if fdir.name == 'rev2' else 'REVISION_1',
            source_at=(sm.get('stages') or {}).get('SOURCE_FREEZE') or (sm.get('stages') or {}).get('SOURCE'),
            source_receipt_sha256=(src or {}).get('receipt_sha256'), signed_final_at=(sm.get('stages') or {}).get('SIGNED_FINAL'),
            delivered_ticket_sha256=hashlib.sha256(json.dumps(ft, separators=(',', ':')).encode()).hexdigest(),
            settled_ticket_sha256=fr.get('ticket_sha256'),   # the signed FULL MEC receipt, never equal to the
            settled_ticket_sha256_scope='SIGNED_FULL_MEC_RECEIPT')   # delivered (capped / budget-cut) face's hash
    full29 = _load(fdir / f'{key}.full29.json') if sm else None
    idx_ev = _index_evidence(full29, order)

    # B2 回収の頑健性の追加列（Drive 精読 2026-11-23、証拠のみ・券面は変えない）
    from runtime.local_autopilot import robustness
    off_pay = (_load(day_dir / f'{key}.result.json') or {}).get('payouts') or {}
    gone = set(st.get('non_starters') or []) | set(st.get('non_starters_inferred') or [])   # n343 券種別の返還
    fav_odds = None   # n258 荒れ度の層：締切前に固定した PAPER の出馬表から1番人気の単勝オッズ
    if pf:
        wins = [float(x['win']) for x in pf['prediction'].get('ranking') or [] if isinstance(x.get('win'), (int, float)) and x['win'] > 0]
        fav_odds = min(wins) if wins else None
    # n268 市場ミラー：予測順位 k 位 → 締切前に固定した人気 k 位（PAPER 出馬表の単勝オッズ順）
    paper_mirror = formal_mirror = None
    if pf:
        rk = [x for x in pf['prediction'].get('ranking') or [] if x.get('no') is not None]
        pop = [int(x['no']) for x in sorted((x for x in rk if isinstance(x.get('win'), (int, float)) and x['win'] > 0),
                                             key=lambda x: (x['win'], int(x['no'])))]
        if pop:
            paper_mirror = {'model_order': [int(x['no']) for x in rk], 'pop_order': pop}
            fo = [int(x) for x in (sm or {}).get('ranking') or []]
            formal_mirror = {'model_order': fo or paper_mirror['model_order'], 'pop_order': pop}
    # n52 Recoverability Q（証拠のみ）：締切前に固定した PAPER の単勝オッズだけを使う（券種別オッズは未取得→UNKNOWN）
    paper_rec = formal_rec = None
    if pf:
        rk = [x for x in pf['prediction'].get('ranking') or [] if x.get('no') is not None]
        wo = {int(x['no']): x['win'] for x in rk if isinstance(x.get('win'), (int, float)) and x['win'] > 0}
        paper_rec = {'model_order': [int(x['no']) for x in rk], 'win_odds': wo, 'field': len(rk)}
        fo2 = [int(x) for x in (sm or {}).get('ranking') or []]
        formal_rec = dict(paper_rec, model_order=fo2 or paper_rec['model_order'])
    # B10 n461（証拠のみ）：発走前に保存した組合せオッズ（三連単・三連複・馬単）があれば Recoverability Q の組合せ版に使う
    combo_odds_status = None
    try:
        c_odds, combo_odds_status = robustness.combo_recover_odds(
            _load(day_dir / 'odds' / f'{key}.combo.json'),
            expected=(key, r.get('rid'), r.get('post_current')))
    except Exception:  # noqa: BLE001 — evidence only; a broken file never stops the review
        c_odds, combo_odds_status = None, {'error': 'UNREADABLE'}
    if c_odds:
        for rec in (paper_rec, formal_rec):
            if rec is not None:
                rec['odds'] = c_odds
    if paper:
        paper['robustness'] = robustness.race([{'bet_type': bt, 'selection': sel, 'stake': 100}
                                               for bt, sel in _paper_tickets(pf['prediction'])], order, off_pay, fav_odds=fav_odds,
                                               mirror=paper_mirror, gone=gone, recover=paper_rec)
    if formal:
        tier = {(t.get('bet_type'), tuple(int(x) for x in t.get('selection') or [])): t.get('mec_tier')
                for t in sm.get('signed_final_tickets') or []}
        formal['robustness'] = robustness.race(
            [{'bet_type': t['bet_type'], 'selection': [int(x) for x in t['selection']], 'stake': int(t.get('stake') or 100),
              'tier': tier.get((t['bet_type'], tuple(int(x) for x in t['selection'])))
              or ('AUTO_ADDED' if str(t.get('source') or '').startswith('AUTO_PROMOTED') else None)}
             for t in sm.get('tickets') or []],
            order, off_pay, effective_invest=formal['settlement']['effective_invest'], payout=formal['settlement']['payout'], fav_odds=fav_odds,
            mirror=formal_mirror, gone=gone, recover=formal_rec)
    for part in (paper, formal):
        if part is not None and combo_odds_status is not None:
            part['combo_odds_status'] = combo_odds_status   # B10 n461：券種ごとの区分・使ったか・使わなかった理由（証拠のみ）
    # B1 非購入理由と経路の記録（Drive 精読 gap_tracker B1、証拠のみ・券面は変えない）
    from runtime.local_autopilot import nonbuy_trace
    try:
        runners = None   # 第3部 INVALID_RUNNER の出走表照合：締切前に固定した PAPER の出馬表の馬番
        if pf:
            runners = [int(x['no']) for x in pf['prediction'].get('ranking') or [] if x.get('no') is not None] or None
        if paper:
            paper['nonbuy_trace'] = nonbuy_trace.race(order, proles, [], _paper_tickets(pf['prediction']),
                                                      runners=runners, key=key)
        if formal:
            formal['nonbuy_trace'] = nonbuy_trace.race(order, froles, sm.get('signed_final_tickets') or [], sm.get('tickets') or [],
                                                       runners=runners, key=key)
    except Exception as exc:  # the trace never blocks the review
        (formal or paper or {})['nonbuy_trace'] = {'error': f'{type(exc).__name__}:{str(exc)[:120]}'}
    # B3 n92 頭別P2 の影の計測（Drive 精読 gap_tracker B3、証拠のみ・券面は変えない）
    from runtime.local_autopilot import head_p2
    try:
        hfeats = ({int(x['no']): {'PACE': x.get('PACE'), 'EVI': x.get('EVI'), 'win': x.get('win')}
                   for x in pf['prediction'].get('ranking') or [] if x.get('no') is not None} if pf else {})
        if paper:
            paper['head_p2'] = head_p2.race([int(x['no']) for x in pf['prediction']['ranking']], proles, order,
                                            feats=hfeats, key=key)
        if formal:
            formal['head_p2'] = head_p2.race([int(x) for x in sm.get('ranking') or []], froles, order, feats=hfeats, key=key)
    except Exception as exc:  # the measurement never blocks the review
        (formal or paper or {})['head_p2'] = {'error': f'{type(exc).__name__}:{str(exc)[:120]}'}

    # layer analysis
    layers = {}
    layers['SOURCE'] = ({'status': 'OK', 'evidence': 'Signed SOURCE frozen before cutoff; runner universe matched'}
                        if sm else {'status': 'UNKNOWN', 'evidence': 'no formal SOURCE for this race (PAPER only)'})
    if st.get('non_starters') or st.get('non_starters_inferred'):
        layers['SOURCE'] = {'status': 'ISSUE', 'evidence': f"non-starters after freeze {st.get('non_starters') or st.get('non_starters_inferred')}"}
    if idx_ev['status'] == 'OBSERVED':
        wr = {k: v['winner_rank'] for k, v in idx_ev['per_index'].items()}
        layers['INDEX'] = {'status': 'OBSERVED', 'evidence': {'winner_rank_by_index': wr,
                           'ruled_neutral_share': idx_ev['ruled_neutral_share']}}
    else:
        layers['INDEX'] = {'status': 'UNKNOWN', 'evidence': idx_ev.get('reason')}
    layers['DAY_STATE'] = {'status': 'UNKNOWN', 'evidence': 'body weight / paddock / track-bias effect not measured in the frozen artifacts'}
    layers['PACE'] = {'status': 'UNKNOWN', 'evidence': {'paper_pace_view': (paper or {}).get('pace_view'),
                      'note': 'actual running positions not in the stored result; cannot confirm'}}
    main = formal or paper
    e = main['evaluation']
    layers['ROLE'] = {'status': 'OK' if e['winner_in_W'] and e['second_in_P2'] and e['third_in_P3'] else 'ISSUE',
                      'evidence': {k: e[k] for k in ('winner_pre_rank', 'second_pre_rank', 'third_pre_rank',
                                                     'winner_in_W', 'second_in_P2', 'third_in_P3')}}
    kr = ((auto or {}).get('krs') or {})
    layers['KRS'] = {'status': 'UNKNOWN' if (kr.get('post_result_evaluation') or {}).get('classification') in (None, 'NOT_AVAILABLE')
                     else 'OBSERVED', 'evidence': kr or {'research_krs': list((r.get('research_krs') or {}).keys())}}
    conv = (auto or {}).get('conversion') or {}
    layers['TICKET'] = {'status': 'OK' if main['settlement']['payout'] else 'ISSUE',
                        'evidence': {'head_local_p2': e['head_local_p2'], 'pair_conditioned_third': e['pair_conditioned_third'],
                                     'trio_set_covered': e['trio_set_covered'],
                                     **{k: v for k, v in main['ticket_coverage'].items() if k != 'hit_but_loss'},
                                     'runtime_full_mec': {k: conv.get(k) for k in
                                     ('ordered_pair_ticket_coverage', 'top3_set_ticket_coverage', 'ordered_exact_ticket_coverage')}}}
    cap = (auto or {}).get('capital') or {}
    m = main['settlement']
    layers['CAPITAL'] = {'status': 'OK' if (m['pfs'] or 0) >= 100 else 'ISSUE' if m['effective_invest'] else 'UNKNOWN',
                         'evidence': {'pfs': m['pfs'], 'profit_loss': m['profit_loss'],
                                      'hit_but_loss': main['ticket_coverage']['hit_but_loss'],
                                      'hit_but_loss_runtime_full_mec': cap.get('hit_but_loss'),
                                      'tickets': len(formal['horses']) if False else (sm or {}).get('ticket_count')}}

    correct = [k for k, ok in (('winner_in_W', e['winner_in_W']), ('second_in_P2', e['second_in_P2']),
                               ('third_in_P3', e['third_in_P3']), ('winner_is_ticket_head', e['winner_is_ticket_head']),
                               ('head_local_p2', e['head_local_p2']), ('pair_conditioned_third', e['pair_conditioned_third']),
                               ('trio_set_covered', e['trio_set_covered']), ('payout_positive', bool(m['payout'])),
                               ('pfs_at_least_100', (m['pfs'] or 0) >= 100)) if ok]
    first = (formal or {}).get('first_material_failure') or main.get('first_failure') or 'UNKNOWN'

    # proposals
    P = []
    if sm and not (formal['refs'].get('result_receipt_verified')):
        P.append(_proposal('P0:RESULT_RECEIPT_UNVERIFIED', 'P0', 'EXECUTION', 'Signed RESULT not verified',
                           'formal settlement exists without a verified RESULT receipt', scope,
                           'next 20 formal races all carry verified RESULT receipts', 'monitor FORMAL_RESULT log + receipts',
                           'RESULT receipt verification rate = 100%'))
    if sm and result_ref_gaps(formal['refs']):
        P.append(_proposal('P0:RESULT_REF_INCONSISTENT', 'P0', 'EXECUTION', 'Verified RESULT flag without the RESULT it refers to',
                           f"result_receipt_verified=true but missing {result_ref_gaps(formal['refs'])} "
                           f"(effective {formal['refs'].get('effective_revision')})", scope,
                           'next 20 formal races: verified flag and RESULT references always come from the same revision',
                           'review refs join check', 'inconsistent races = 0'))
    if f and f.get('status') != 'SIGNED_FINAL':
        P.append(_proposal(f"P0:FORMAL_HOLD:{f.get('first_failed_stage')}", 'P0', 'EXECUTION',
                           'Formal path held before Signed FINAL', f"{f.get('first_failed_stage')}: {str(f.get('error'))[:160]}",
                           scope, 'next 20 eligible races reach Signed FINAL', 'formal completion rate per venue',
                           'formal Signed FINAL rate'))
    if sm and layers['KRS']['status'] == 'UNKNOWN':
        P.append(_proposal('P0:KRS_UTILITY_NOT_AVAILABLE', 'P0', 'KRS', 'KRS post-result evaluation not available',
                           'automatic review krs.post_result_evaluation = NOT_AVAILABLE (utility not frozen in FINAL)', scope,
                           'next formal races carry krs_prediction_utility in the FINAL package',
                           'check FINAL package krs_prediction_utility_shadow presence', 'KRS evaluation availability rate'))
    if not e['winner_in_W']:
        alt = []
        if paper and formal and paper['evaluation']['winner_pre_rank'] == 1:
            alt.append('PAPER ◎ was the winner')
        if idx_ev['status'] == 'OBSERVED':
            alt += [f"{k} ranked the winner #{v['winner_rank']}" for k, v in idx_ev['per_index'].items()
                    if v['winner_rank'] == 1]
        P.append(_proposal('P1:ROLE_W_MISS', 'P1', 'ROLE', 'Winner outside W',
                           {'winner_pre_rank': e['winner_pre_rank'], 'alternative_signals_that_had_winner_top': alt}, scope,
                           'over >=30 forward races at this venue/band the alternative signal top-1 does not beat the current '
                           'W set on W-capture', 'shadow-score the alternative signal vs current W on every forward race '
                           '(frozen pre-cutoff, same venue/distance band)', 'W-capture rate, PFS'))
    elif not e['second_in_P2']:
        P.append(_proposal('P1:ROLE_P2_MISS', 'P1', 'ROLE', 'Second outside P2', {'second_pre_rank': e['second_pre_rank']},
                           scope, '>=30 forward races: widening P2 by the next-ranked runner adds < its ticket cost in payout',
                           'counterfactual P2+1 on frozen forward races (no reselection)', 'P2 capture, PFS'))
    elif not e['third_in_P3']:
        P.append(_proposal('P1:ROLE_P3_MISS', 'P1', 'ROLE', 'Third outside P3', {'third_pre_rank': e['third_pre_rank']},
                           scope, '>=30 forward races: P3 tail extension does not raise PFS', 'counterfactual P3 tail on frozen races',
                           'P3 capture, PFS'))
    if e['winner_in_W'] and e['second_in_P2'] and e['head_local_p2'] is False:
        P.append(_proposal('P1:HEAD_LOCAL_P2_CONVERSION', 'P1', 'TICKET', 'Roles captured but ordered pair not ticketed',
                           conv or e, scope, '>=30 races: MEC ordered-pair coverage already complete when roles hit',
                           'audit MEC coverage on frozen FINALs where W/P2 hit', 'ordered-pair conversion rate'))
    if m['payout'] and (m['pfs'] or 0) < 100:
        P.append(_proposal('P1:HIT_BUT_LOSS', 'P1', 'CAPITAL', 'Hit but PFS < 100', {'pfs': m['pfs'],
                           'tickets': (sm or {}).get('ticket_count'), 'payout': m['payout']}, scope,
                           '>=30 hit races: ticket-count reduction would also remove the hit',
                           'counterfactual MEC compression on frozen settled arms (no reselection)', 'PFS on hit races'))
    P.append(_proposal('P2:CALIBRATION_BACKLOG', 'P2', 'CALIBRATION',
                       'Probability / EV / Kelly not computable (uncalibrated)', 'calibration status UNCALIBRATED',
                       scope, 'n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条)',
                       'accumulate frozen predictions + results per venue/distance band; Brier/ECE once thresholds met',
                       'Brier score, ECE, capture'))
    if idx_ev['status'] == 'OBSERVED' and (idx_ev.get('ruled_neutral_share') or 0) > 0.15:
        P.append(_proposal('P2:INDEX_OBSERVATION_COVERAGE', 'P2', 'INDEX', 'High RULED-NEUTRAL share in Full29',
                           {'ruled_neutral_share': idx_ev['ruled_neutral_share']}, scope,
                           'ruled-neutral share falls below 15% without source changes',
                           'per-venue observation rate in forward_summary', 'CALCULATED share'))

    body = {'profile': PROFILE, 'race_key': key, 'race_date': r.get('race_date') or day_dir.name, 'venue': venue,
            'race_no': r.get('race_no'), 'post': r.get('post_current'), 'scope': scope,
            'official_result': {'order': order, 'top3': order[:3], 'non_starters': st.get('non_starters'),
                                'payouts': {k: v for k, v in (_load(day_dir / f'{key}.result.json') or {}).get('payouts', {}).items()
                                            if k in ('WIN', 'EXACTA', 'TRIO', 'TRIFECTA')}},
            'paper': paper, 'formal_recommendation': formal, 'actual_purchase': 'NONE (no real purchase)',
            'automatic_post_result_review_sha256': (auto or {}).get('sha256'),
            'learning_state': ({'state_id': learning.get('state_id'), 'sha256': learning.get('sha256'),
                                'shadow_candidates': learning.get('shadow_candidates'),
                                'production_change_authorized': learning.get('production_change_authorized')} if learning else None),
            'index_evidence': idx_ev, 'layers': layers, 'correct_items': correct,
            'first_material_failure': first, 'proposals': P,
            'next_research_link': {'aggregated_in': ['review/daily_summary.json', 'review/period_summary.json'],
                                   'proposal_ids': [p['id'] for p in P]},
            'adoption_rule': ADOPTION}
    body['sha256'] = _sha(body)
    return body


def _md(b):
    fm, pa = b.get('formal_recommendation'), b.get('paper')
    L = [f"# {b['race_date']} {b['race_key']} 詳細反省（自動・実購入なし）", '',
         f"- 公式着順：{'-'.join(map(str, b['official_result']['order'][:5]))}（上位3頭 {b['official_result']['top3']}）",
         f"- 距離帯：{b['scope']['distance_band']}／第一実質失敗：**{b['first_material_failure']}**",
         f"- 正しく判断できた項目：{', '.join(b['correct_items']) or 'なし'}", '']
    for t in (pa, fm):
        if not t:
            continue
        e, m = t['evaluation'], t['settlement']
        L += [f"## {t['track']}", '',
              f"- 1着の事前順位 {e['winner_pre_rank']}／2着 {e['second_pre_rank']}／3着 {e['third_pre_rank']}；"
              f"W {e['winner_in_W']}・P2 {e['second_in_P2']}・P3 {e['third_in_P3']}",
              f"- Top3捕捉 {e['top3_capture']}／Top4捕捉 {e['top4_capture']}；Head-local P2 {e['head_local_p2']}；"
              f"Pair条件付き3着 {e['pair_conditioned_third']}",
              f"- 投資 {m['effective_invest']}／返還 {m['refund']}／払戻 {m['payout']}／損益 {m['profit_loss']}／PFS {m['pfs']}%"
              + (f"／NO-BET {m['no_bet_reason']}" if m['no_bet'] else ''),
              f"- 参照：{json.dumps(t.get('refs'), ensure_ascii=False)}", '']
    L += ['## 工程別', '', '| 工程 | 状態 | 根拠 |', '|---|---|---|']
    for k, v in b['layers'].items():
        L.append(f"| {k} | {v['status']} | {json.dumps(v['evidence'], ensure_ascii=False)[:180]} |")
    L += ['', '## 改善提案（PROPOSED・自動採用なし）', '', '| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |', '|---|---|---|---|---|---|']
    for p in b['proposals']:
        L.append(f"| {p['id']} | {p['tier']} | {json.dumps(p['evidence'], ensure_ascii=False)[:120]} | {p['falsification'][:80]} | "
                 f"{p['next_forward_oos'][:80]} | {p['expected_metric']} |")
    L += ['', f"<sub>review sha256 `{b['sha256'][:16]}`／Learning State `{(b.get('learning_state') or {}).get('sha256', '')[:12]}`</sub>"]
    return '\n'.join(L) + '\n'


def write_race(day_dir, key, r):
    b = build(day_dir, key, r)
    if b is None:
        return None
    d = Path(day_dir) / 'review'
    d.mkdir(exist_ok=True)
    (d / f'{key}.review.json').write_text(json.dumps(b, ensure_ascii=False, indent=1) + '\n')
    (d / f'{key}.review.md').write_text(_md(b))
    return b


def _impact(b):
    t = b.get('formal_recommendation') or b.get('paper') or {}
    pl = (t.get('settlement') or {}).get('profit_loss')
    return -pl if isinstance(pl, (int, float)) and pl < 0 else 0


ACC_KEYS = ('winner_pre_rank_1', 'winner_in_top3', 'winner_in_W', 'second_in_P2', 'third_in_P3',
            'winner_is_ticket_head', 'trio_set_covered')


ROLE_HIT = {'W': 'winner_in_W', 'P2': 'second_in_P2', 'P3': 'third_in_P3'}


def role_set_coverage(ev):
    """Role-set coverage next to its size and the size-matched random baseline (|set| / field), so a wider set
    is not read as better prediction (Charter R1 §11, v5.0-SHADOW §10). Descriptive evidence only: roles,
    tickets, MEC, the 60-point cap and KRS are unchanged; this is not a calibrated conformal set."""
    ev = [e for e in ev if isinstance(e.get('role_set_size'), dict) and e.get('field_size')]
    if not ev:
        return None
    out = {}
    for r, k in ROLE_HIT.items():
        n = len(ev)
        cov = 100 * sum(1 for e in ev if e.get(k) is True) / n
        base = 100 * sum(e['role_set_size'][r] / e['field_size'] for e in ev) / n
        out[r] = {'races': n, 'mean_size': round(sum(e['role_set_size'][r] for e in ev) / n, 2),
                  'coverage': round(cov, 1), 'random_baseline': round(base, 1), 'lift': round(cov - base, 1),
                  'empty_set_races': sum(1 for e in ev if e['role_set_size'][r] == 0)}
    return out


def _accuracy(reviews):
    """Accuracy measured separately from PFS (vision: 精度・回収・規格を別々に測る). Rates in %, per track,
    overall and per venue. Evidence only: never consumed by ranking, tickets or capital."""
    def one(bs, track):
        ev = [(b.get(track) or {}).get('evaluation') for b in bs]
        ev = [e for e in ev if e]
        if not ev:
            return None
        flag = {'winner_pre_rank_1': lambda e: e.get('winner_pre_rank') == 1,
                'winner_in_top3': lambda e: isinstance(e.get('winner_pre_rank'), int) and e['winner_pre_rank'] <= 3}
        out = {'races': len(ev)}
        for k in ACC_KEYS:
            f = flag.get(k, lambda e, k=k: e.get(k) is True)
            out[k] = round(100 * sum(1 for e in ev if f(e)) / len(ev), 1)
        out['mean_top3_capture'] = round(sum(e.get('top3_capture') or 0 for e in ev) / len(ev), 2)
        kp = [e['kms_static_parts'] for e in ev if e.get('kms_static_parts')]
        if kp:
            out['kms_static_parts'] = {'races': len(kp), 'role_40': round(sum(x['role_40'] for x in kp) / len(kp), 2),
                                       'rank_20': round(sum(x['rank_20'] for x in kp) / len(kp), 2)}
        rs = role_set_coverage(ev)
        if rs:
            out['role_set'] = rs
        return out
    venues = sorted({b['venue'] for b in reviews})
    return {track: {'all': one(reviews, track),
                    'by_venue': {v: one([b for b in reviews if b['venue'] == v], track) for v in venues}}
            for track in ('paper', 'formal_recommendation')}


def _aggregate(reviews):
    by_venue = defaultdict(lambda: {'races': 0, 'paper_eff': 0, 'paper_pay': 0, 'formal_eff': 0, 'formal_pay': 0,
                                    'first_failure': Counter(), 'role_miss_hits': []})
    props = defaultdict(lambda: {'count': 0, 'impact_yen': 0, 'races': [], 'tier': None, 'layer': None, 'title': None})
    for b in reviews:
        v = by_venue[b['venue']]
        v['races'] += 1
        for tk, ek, pk in (('paper', 'paper_eff', 'paper_pay'), ('formal_recommendation', 'formal_eff', 'formal_pay')):
            m = (b.get(tk) or {}).get('settlement') or {}
            v[ek] += m.get('effective_invest') or 0
            v[pk] += m.get('payout') or 0
        v['first_failure'][b['first_material_failure']] += 1
        if (b.get('formal_recommendation') or {}).get('hit_despite_role_miss'):
            v['role_miss_hits'].append(f"{b['race_date']}:{b['race_key']}")
        for p in b['proposals']:
            a = props[p['id']]
            a['count'] += 1
            a['impact_yen'] += _impact(b)
            a['races'].append(f"{b['race_date']}:{b['race_key']}")
            a['tier'], a['layer'], a['title'] = p['tier'], p['layer'], p['title']
    venues = {}
    for k, v in sorted(by_venue.items()):
        venues[k] = {'races': v['races'], 'paper_pfs': round(100 * v['paper_pay'] / v['paper_eff'], 1) if v['paper_eff'] else None,
                     'formal_pfs': round(100 * v['formal_pay'] / v['formal_eff'], 1) if v['formal_eff'] else None,
                     'paper_effective_invest': v['paper_eff'], 'paper_payout': v['paper_pay'],
                     'formal_effective_invest': v['formal_eff'], 'formal_payout': v['formal_pay'],
                     'first_failure': dict(v['first_failure']), 'role_miss_hits': v['role_miss_hits']}
    tier_rank = {'P0': 0, 'P1': 1, 'P2': 2}
    ranked = sorted(({'id': k, **{x: y for x, y in a.items() if x != 'races'}, 'race_count': len(a['races']),
                      'evidence_strength': 'RECURRING' if a['count'] >= 3 else 'SINGLE_OR_FEW (過大評価しない)'}
                     for k, a in props.items()),
                    key=lambda x: (tier_rank.get(x['tier'], 9), -x['count'], -x['impact_yen']))
    tot = lambda f: sum(v[f] for v in venues.values())
    from runtime.local_autopilot import robustness
    rob = {tk: robustness.aggregate([(b.get(tk) or {}).get('robustness') for b in reviews],
                                    keys=[f"{b.get('race_date')}:{b.get('race_key')}" for b in reviews])
           for tk in ('paper', 'formal_recommendation')}
    from runtime.local_autopilot import nonbuy_trace
    nbt = {tk: nonbuy_trace.aggregate([(b.get(tk) or {}).get('nonbuy_trace') for b in reviews
                                       if 'error' not in ((b.get(tk) or {}).get('nonbuy_trace') or {})])
           for tk in ('paper', 'formal_recommendation')}
    from runtime.local_autopilot import head_p2
    hp2 = {tk: head_p2.aggregate([(b.get(tk) or {}).get('head_p2') for b in reviews])
           for tk in ('paper', 'formal_recommendation')}
    return {'races': len(reviews), 'by_venue': venues, 'accuracy': _accuracy(reviews), 'robustness': rob,
            'nonbuy_trace': nbt,
            'head_p2': hp2,
            'all_local': {'paper_pfs': round(100 * tot('paper_payout') / tot('paper_effective_invest'), 1) if tot('paper_effective_invest') else None,
                          'formal_pfs': round(100 * tot('formal_payout') / tot('formal_effective_invest'), 1) if tot('formal_effective_invest') else None,
                          'first_failure': dict(sum((Counter(v['first_failure']) for v in venues.values()), Counter()))},
            'improvement_priority': ranked, 'adoption_rule': ADOPTION}


def _audit(day_dir, q):
    """日次自律監査 6項目 (Delivery / 計算完走 / 精度 / PFS / Learning / 障害・改善), from existing artifacts."""
    from runtime.local_autopilot import delivery_ledger
    led = delivery_ledger.build(q, day_dir)['summary']
    races = q['races'].values()
    formal = [r['formal'] for r in races if r.get('formal')]
    full29 = len(list((day_dir / 'formal').glob('*.full29.json'))) if (day_dir / 'formal').exists() else 0
    fset = [r['formal_settlement'] for r in races if (r.get('formal_settlement') or {}).get('result_receipt_verified')]
    bind = []
    for p in sorted((day_dir / 'formal').glob('*.summary.json')) if (day_dir / 'formal').exists() else []:
        try:
            bind.append(len(json.loads(p.read_text()).get('learning_state_bindings') or []))
        except ValueError:
            pass
    fo = Path(day_dir).parent / 'forward_oos_local.json'
    oos = json.loads(fo.read_text())['candidates'] if fo.exists() else None
    return {
        '1_delivery': {'races_managed': led['races_managed'], 'formal_eligible_attempted': led['formal']['attempted'],
                       'paper_prestart_submitted': led['paper']['submitted_prestart'],
                       'formal_prestart_submitted': led['formal']['submitted_prestart'],
                       # P0-07: kept as a record; the Owner decided 2026-11-20 that no per-delivery receipt is required
                       'user_reached_owner_confirmed': led['paper']['user_reached_owner_confirmed']
                       + led['formal']['user_reached_owner_confirmed'],
                       'user_receipt_required': False},
        '2_computation': {'full29': full29, 'signed_final': sum(1 for f in formal if f.get('status') == 'SIGNED_FINAL'),
                          'krs_5000': sum(1 for f in formal if f.get('krs_actual_run_count') == 5000),
                          'no_bet': sum(1 for f in formal if f.get('no_bet')),
                          'hold': dict(Counter(f.get('first_failed_stage') or 'UNKNOWN' for f in formal
                                               if f.get('status') != 'SIGNED_FINAL'))},
        '3_accuracy': 'see accuracy',
        '4_pfs': {'paper_pfs': None, 'formal_pfs': None, 'actual_purchase': 'NONE (実購入なし)'},
        '5_learning': {'result_receipts_verified': len(fset),
                       'learning_states_saved': sum(1 for x in fset if x.get('learning_state_id')),
                       'formal_races_binding_prior_states': sum(1 for b in bind if b),
                       'production_change_authorized': False},
        '6_failures': {'first_stops': led['first_stops'], 'formal_stops': led.get('formal_stops'),
                       'oos_progress': {k: v.get('stage') for k, v in (oos or {}).items()}},
    }


CLOSED_WITHOUT_RESULT = ('MISSED_DEADLINE', 'SOURCE_HOLD', 'PREDICTION_FAILURE', 'ABANDONED', 'RESULT_UNAVAILABLE')


def review_pending(r):
    """Settled, its own review not written yet, attempts left."""
    return r.get('settlement') is not None and not r.get('review') and r.get('review_attempts', 0) < 2


def open_races(q):
    """Why the day is not complete. P0 2027-01-01: 35 reviews of 36 races were reported as complete_day true (高知12R had
    settled, its review came 40 min later); a called-off race kept the day open for ever (2026-12-27 金沢)."""
    r = q['races']
    return {'unsettled': sorted(k for k, x in r.items() if x.get('settlement') is None and x.get('status') not in CLOSED_WITHOUT_RESULT),
            'not_reviewed': sorted(k for k, x in r.items() if x.get('settlement') is not None and not x.get('review'))}


def write_daily(day_dir, q):
    day_dir = Path(day_dir)
    reviews = [json.loads(p.read_text()) for p in sorted((day_dir / 'review').glob('*.review.json'))] \
        if (day_dir / 'review').exists() else []
    if not reviews:
        return None
    terminal = all(r.get('settlement') or r.get('status') in CLOSED_WITHOUT_RESULT for r in q['races'].values())
    # 2027-01-01 反省 P0-1：最終Rの結果 receipt はあるが個別 review が未生成のまま complete_day=true（35/36R・旧 PFS）
    # と出ていた。精算済みの全レースに review が揃うまで完了と見なさない（集計・正式券面は不変）。
    reviewed = {p.name[:-len('.review.json')] for p in (day_dir / 'review').glob('*.review.json')}
    settled = sorted(k for k, r in q['races'].items() if r.get('settlement'))
    missing = [k for k in settled if k not in reviewed]
    s = {'profile': PROFILE + '-DAILY', 'race_date': day_dir.name, 'complete_day': terminal and not missing,
         'review_coverage': {'settled': len(settled), 'reviewed': len(reviewed), 'missing_reviews': missing,
                             'queue_terminal': terminal},
         **_aggregate(reviews)}
    try:
        s['daily_audit'] = _audit(day_dir, q)
    except Exception as exc:  # the audit never blocks the review summary
        s['daily_audit'] = {'error': f'{type(exc).__name__}:{str(exc)[:120]}'}
    # 11/25 反省 P0-2：daily_audit.4_pfs が null のまま集計 PFS だけ出ていた表示不整合を、同じ集計値で埋める
    pf4 = (s.get('daily_audit') or {}).get('4_pfs')
    if isinstance(pf4, dict):
        pf4['paper_pfs'] = s['all_local']['paper_pfs']
        pf4['formal_pfs'] = s['all_local']['formal_pfs']
    s['sha256'] = _sha(s)
    (day_dir / 'review' / 'daily_summary.json').write_text(json.dumps(s, ensure_ascii=False, indent=1) + '\n')
    (day_dir / 'review' / 'daily_summary.md').write_text(_summary_md(f"{day_dir.name} 日次総括" + ('' if s['complete_day'] else '（途中）'), s))
    return s


def _summary_md(title, s):
    L = [f"# 地方版 {title}（自動・推薦試算・実購入なし）", '',
         f"- 反省済みRace {s['races']}／PAPER PFS {s['all_local']['paper_pfs']}%／正式推薦 PFS {s['all_local']['formal_pfs']}%",
         f"- 第一失敗：{s['all_local']['first_failure']}",
         f"- 役割では漏れたが券は当たった（第一失敗は役割で数える）：{sum(len(v.get('role_miss_hits') or []) for v in s['by_venue'].values())}R",
         '', '| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |', '|---|---|---|---|---|']
    for k, v in s['by_venue'].items():
        L.append(f"| {k} | {v['races']} | {v['paper_pfs']} | {v['formal_pfs']} | {v['first_failure']} |")
    au = s.get('daily_audit') or {}
    if au and 'error' not in au:
        d1, d2, d5, d6 = au['1_delivery'], au['2_computation'], au['5_learning'], au['6_failures']
        L += ['', '## 日次自律監査', '',
              f"1. 配送：管理 {d1['races_managed']}R／PAPER発走前送信 {d1['paper_prestart_submitted']}／正式試行 "
              f"{d1['formal_eligible_attempted']}・発走前送信 {d1['formal_prestart_submitted']}（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）",
              f"2. 計算完走：Full29 {d2['full29']}／Signed FINAL {d2['signed_final']}／KRS5000 {d2['krs_5000']}／NO-BET {d2['no_bet']}"
              f"／HOLD {d2['hold'] or 'なし'}",
              '3. 精度：下表', f"4. PFS：PAPER {s['all_local']['paper_pfs']}%／正式推薦 {s['all_local']['formal_pfs']}%／実購入なし",
              f"5. Learning：RESULT署名検証 {d5['result_receipts_verified']}／学習状態保存 {d5['learning_states_saved']}"
              f"／前Raceの学習状態を結合した正式Race {d5['formal_races_binding_prior_states']}（Production変更なし）",
              f"6. 障害・改善：停止 {d6['first_stops'] or 'なし'}／正式停止 {d6['formal_stops'] or 'なし'}／OOS進捗 {d6['oos_progress']}"]
    acc = s.get('accuracy') or {}
    L += ['', '## 精度（回収とは別に測定）', '',
          '| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |',
          '|---|---|---|---|---|---|---|---|---|---|']
    for track, label in (('paper', 'PAPER'), ('formal_recommendation', '正式推薦')):
        a = (acc.get(track) or {}).get('all')
        if a:
            L.append(f"| {label} | {a['races']} | " + ' | '.join(f"{a[k]}%" for k in ACC_KEYS) + f" | {a['mean_top3_capture']} |")
    for track, label in (('paper', 'PAPER'), ('formal_recommendation', '正式推薦')):
        rs = ((acc.get(track) or {}).get('all') or {}).get('role_set')
        if rs:
            L.append(f"- {label} 役割の頭数と的中（無作為＝頭数÷出走頭数）：" + '／'.join(
                f"{r} 平均{v['mean_size']}頭 的中{v['coverage']}%（無作為{v['random_baseline']}%、差{v['lift']:+}）"
                for r, v in rs.items()))
    for track, label in (('paper', 'PAPER'), ('formal_recommendation', '正式推薦')):
        kp = ((acc.get(track) or {}).get('all') or {}).get('kms_static_parts')
        if kp:
            L.append(f"- {label} KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 {kp['role_40']}/40（選択性補正込み）"
                     f"・能力順位 {kp['rank_20']}/20（{kp['races']}R平均）")
    from runtime.local_autopilot import robustness
    for track, label in (('paper', 'PAPER'), ('formal_recommendation', '正式推薦')):
        ra = (s.get('robustness') or {}).get(track)
        if ra:
            L.append(f"- {label} " + robustness.line(ra)[2:])
    for track, label in (('paper', 'PAPER'), ('formal_recommendation', '正式推薦')):
        nb = (s.get('nonbuy_trace') or {}).get(track)
        if nb and nb.get('races'):
            ax = nb.get('axis') or {}
            L.append(f"- {label} 実着順の組の行き先（B1・証拠のみ、{nb['races']}R×3券種）：購入 {ax.get('PURCHASED', 0)}"
                     f"／予算で削除 {ax.get('CAPITAL', 0)}／予想で除外 {ax.get('SEMANTIC', 0)}／未生成・券種なし {ax.get('STRUCTURE', 0)}"
                     f"／役割馬の行き先 {nb.get('role_horse_terminal')}")
    from runtime.local_autopilot import head_p2
    for track, label in (('paper', 'PAPER'), ('formal_recommendation', '正式推薦')):
        hl = head_p2.line((s.get('head_p2') or {}).get(track))
        if hl:
            L.append(f"- {label} {hl}")
    L += ['', '## 改善優先順位（P0→P1→P2、件数・影響額順）', '', '| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |', '|---|---|---|---|---|']
    for p in s['improvement_priority'][:20]:
        L.append(f"| {p['id']} | {p['tier']} | {p['count']} | {p['impact_yen']:,} | {p['evidence_strength']} |")
    L += ['', f"<sub>{s['adoption_rule']}</sub>"]
    return '\n'.join(L) + '\n'


def write_periods(root):
    root = Path(root)
    reviews = []
    for p in sorted(root.glob('20*/review/*.review.json')):
        try:
            reviews.append(json.loads(p.read_text()))
        except ValueError:
            continue
    if not reviews:
        return None
    weeks, months = defaultdict(list), defaultdict(list)
    for b in reviews:
        d = date.fromisoformat(b['race_date'])
        y, w, _ = d.isocalendar()
        weeks[f'{y}-W{w:02d}'].append(b)
        months[d.strftime('%Y-%m')].append(b)
    out = {'profile': PROFILE + '-PERIOD', 'weekly': {k: _aggregate(v) for k, v in sorted(weeks.items())},
           'monthly': {k: _aggregate(v) for k, v in sorted(months.items())}}
    out['sha256'] = _sha(out)
    (root / 'review_period_summary.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n')
    L = []
    for label, grp in (('週次', out['weekly']), ('月次', out['monthly'])):
        for k, s in list(grp.items())[-2:]:
            L.append(_summary_md(f'{label} {k}', s))
    (root / 'review_period_summary.md').write_text('\n'.join(L))
    return out
