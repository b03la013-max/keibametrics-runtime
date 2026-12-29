"""KeibaMetrics BAN ticket compiler — v4.0-BAN spec 第4章・第5章.

Order is irreversible (v3.7 Rev.2 'Universe First, Capital Second, Rendered Truth Last'):
 1 role inventory  2 every W gets a head terminal  3 Head x P2 terminal  4 Pair x Third terminal
 5 canonical universe freeze  6 per-ticket-type capital  7 compression from weak duplicates
 8 bidirectional closure (Pair+Trio -> Exact, Exact -> Pair)  9 mechanical expansion = truth.
Owner policy: 三連複 + 三連単, every race, cap 30 unique points (3,000円) per race.
"""
from itertools import combinations, permutations

CAP_TOTAL = 30
EXACT_RULE = None               # production None（1着固定）; shadow: 'BY_W'（正本 BAN-TAG: W1頭→1-3-5、2頭→2-3-4、3頭以上→三連単なし）/'2HEAD'（常に上位W2頭を頭に 2-3-4）
EXACTA_PRODUCTION_READY = True   # 馬単の本番対応（発走前オッズ run.fetch_odds umatan・券面ツリー render 馬単・精算 run.settle_race EXACTA・FORMAL exacta_gates）が
                                 # 2026-12-03 開催の無い日の作業 (b) でそろった。昇格そのものは registry が統計の条件（PROMOTE）で行う
SINGLE_MODE = None              # production None（三連複・三連単のまま）。shadow 'A'/'B'/'C'：馬単・三連単主戦／三連複保険（Owner 2026-11-28 21:46、同じ30点）
# 同じ30点の配分（2026-11-28 事前固定の研究用。本番の購入方針ではない）: (馬単, 三連単, 三連複) の上限
SINGLE_BUDGET = {'A': (12, 8, 10), 'B': (6, 16, 8), 'PROTECT': (8, 8, 14)}
EXACT_PICK = None               # production None; shadow 'UNIVERSE': 同じ点数のまま三連単を W×P2×P3 の全組合せから強い順に選ぶ（◎頭固定をやめる）
TRIO_FILL = None                # production None; shadow True: 圧縮後に上限30点に満たなければ、役割の全組合せ（W×P2×P3）の三連複を強い順に足す（EXACT_BY_W の「三連単なし→30点は三連複へ」を同じ30点で測る、2026-11-28 反省会）
EXACT_COND = None               # production None; shadow EXACT_COND（2026-12-27 開催の無い日の作業 (i)、exact_cond_study.py）:
                                # {'s1': [a, b], 's2': [a, b], 's3': [a, b]}。三連単の点数はそのまま、役割の組（W×P2×P3）から
                                # 段ごとの効用 a·own＋b·mkt の条件付き着順（Plackett-Luce）で強い順に選ぶ。単勝オッズか win_score の
                                # 欠けたレースは本番どおり。確率・EV は表示しない（組の並びにだけ使う）
FORCE_TRIO_AXIS_STRUCTS = None  # production None; shadow AXIS2_CLOSE: FORCE_TRIO_AXIS をレースの型（intel.race_structure）がこの中のときだけ使う
FORCE_TRIO_AXIS = None          # production None; challengers AXIS2 sets 2 (◎○2頭軸＋◎抜き○ライン)                      # Owner 2026-11-18 (= v2.2-BAN 標準型 総実点数30)
UNIT = 100


def shape(asi, aki):
    """BAN-CAP (v2.2 第73条) + 三連複の考え方. Returns (label, trio_shape, exact_shape)."""
    if asi >= 80 and aki <= 39:
        return 'SELECT', (1, 2, 4), (1, 3, 5)
    if asi >= 65:
        return 'STANDARD', (1, 2, 6), (1, 3, 5)
    if asi >= 50:
        return 'UPSET-GUARD', (2, 3, 7), (2, 3, 4)
    return 'LOW-CONFIDENCE', (2, 3, 7), None          # 三連単不発動 (BAN-TAG / BAN-JDA)


def exact_cond_scores(rows, combos):
    """EXACT_COND（影のみ）：組 (x, y, z) → 段ごとの対数の選ばれやすさの和。全馬に単勝オッズと win_score が無ければ None。"""
    import math
    if not isinstance(EXACT_COND, dict) or not EXACT_COND or not rows:
        return None
    try:
        def number(x):
            return type(x) in (int, float) and math.isfinite(x)
        def bib(n):
            return type(n) is int and n > 0
        if not all(isinstance(r, dict) and bib(r.get('no')) and number(r.get('odds'))
                   and r['odds'] > 0 and number(r.get('win_score')) for r in rows):
            return None
        if len({r['no'] for r in rows}) != len(rows):
            return None
        for stage in ('s1', 's2', 's3'):
            w = EXACT_COND.get(stage)
            if not isinstance(w, (tuple, list)) or len(w) != 2 or not all(map(number, w)):
                return None
        pool = list(combos)
        if not all(isinstance(c, tuple) and len(c) == 3 and all(map(bib, c))
                   and len(set(c)) == 3 for c in pool):
            return None
        out = _exact_cond_finite(rows, pool)
        return out if out and all(map(math.isfinite, out.values())) else None
    except (ArithmeticError, ValueError, TypeError):
        return None


def _exact_cond_finite(rows, combos):
    import math
    ws = [float(r['win_score']) for r in rows]
    m = sum(ws) / len(ws)
    sd = math.sqrt(sum((v - m) ** 2 for v in ws) / len(ws)) or 1.0
    q = [1.0 / float(r['odds']) for r in rows]
    tot = sum(q)
    feat = {r['no']: ((float(r['win_score']) - m) / sd, math.log(qi / tot)) for r, qi in zip(rows, q)}
    S = [{n: EXACT_COND[f's{k + 1}'][0] * f[0] + EXACT_COND[f's{k + 1}'][1] * f[1] for n, f in feat.items()}
         for k in range(3)]

    def lse(s, gone):
        vals = [v for n, v in s.items() if n not in gone]
        mx = max(vals)
        return mx + math.log(sum(math.exp(v - mx) for v in vals))
    out = {}
    for c in combos:
        x, y, z = c
        if not all(n in feat for n in c):
            return None
        out[c] = (S[0][x] - lse(S[0], ()) + S[1][y] - lse(S[1], (x,)) + S[2][z] - lse(S[2], (x, y)))
    return out


def _col(order, k, exclude=()):
    return [h for h in order if h not in exclude][:k]


def _structure(rows):
    import intel
    return intel.race_structure(rows)


def compile_race(ev):
    rows = {r['no']: r for r in ev['rows']}
    nos = list(rows)
    win = [r['no'] for r in sorted(ev['rows'], key=lambda r: r['win_rank'])]
    place = [r['no'] for r in sorted(ev['rows'], key=lambda r: r['place_rank'])]
    hole = [r['no'] for r in sorted(ev['rows'], key=lambda r: r['hole_rank'])]
    # 2着の列・3着の列の並び（engine.SECOND_EVAL の影だけが second_rank/third_rank を付ける。本番は複勝順位のまま）
    sec = [r['no'] for r in sorted(ev['rows'], key=lambda r: r.get('second_rank') or r['place_rank'])]
    thr = [r['no'] for r in sorted(ev['rows'], key=lambda r: r.get('third_rank') or r['place_rank'])]
    honmei = ev['honmei']
    label, tshape, eshape = shape(ev['asi'], ev['aki'])
    if EXACT_RULE and eshape:                                     # shadow only (production None)
        nw = sum(1 for n in win if rows[n]['role_w'] in ('STRONG', 'CONDITIONAL'))
        if EXACT_RULE == 'BY_W':
            eshape = (1, 3, 5) if nw <= 1 else (2, 3, 4) if nw == 2 else None
        elif EXACT_RULE == '2HEAD':
            eshape = (2, 3, 4)
    if FORCE_TRIO_AXIS and tshape and tshape[0] < FORCE_TRIO_AXIS and (     # shadow only (production None)
            not FORCE_TRIO_AXIS_STRUCTS or _structure(ev['rows']) in FORCE_TRIO_AXIS_STRUCTS):
        tshape = (FORCE_TRIO_AXIS,) + tuple(tshape[1:])

    # 1-5: role-valid universe (all legal cells) and its frozen terminal ledger
    W = [n for n in win if rows[n]['role_w']]
    P2 = [n for n in sec if rows[n]['role_p2']]
    P3 = [n for n in nos if rows[n]['role_p3']] or nos
    universe_exact = [(a, b, c) for a in W for b in P2 for c in P3 if len({a, b, c}) == 3]
    universe_trio = sorted({tuple(sorted(x)) for x in universe_exact})
    strict = strict_structure(rows, W, P2, nos, universe_exact)

    # 6: 三連複 formation (axis order: honmei first, then win/place order; ◎○ two-axis keeps ○ lines)
    a_n, b_n, c_n = tshape
    axis = [honmei] + _col(win, a_n - 1, (honmei,))
    second = _col([honmei] + sec, b_n, ()) if a_n == 1 else _col(sec, b_n, axis) + axis
    second = list(dict.fromkeys(axis + second))[:max(b_n, len(axis)) + (0 if a_n == 1 else 1)]
    second = second + [n for n in place if rows[n].get('phv') and n not in second]   # 4-19 PHV-B: 2列目にも配置
    third = list(dict.fromkeys(second + _col(thr + hole, c_n + 2)))
    trio = set()
    for x in axis:
        for y in second:
            for z in third:
                if len({x, y, z}) == 3:
                    trio.add(tuple(sorted((x, y, z))))
    if a_n == 2 and len(axis) == 2:
        # 2頭軸の是正: ◎が着外でも○から拾う → ○ x 2列目 x 3列目 (without ◎) is kept explicitly
        o = axis[1]
        for y in second:
            for z in third:
                if len({o, y, z}) == 3 and honmei not in (y, z):
                    trio.add(tuple(sorted((o, y, z))))

    formation_trio = set(trio)                                   # 理由の記録（removed_ext）用: 列の組み立てで作った三連複
    heads = seconds = thirds = ()
    # 6: 三連単 (only when the 1st column converges; BAN-TAG)
    exact = []
    if eshape:
        e1, e2, e3 = eshape
        heads = [n for n in win if rows[n]['role_w'] in ('STRONG', 'CONDITIONAL')][:e1] or [honmei]
        if honmei not in heads:
            heads = [honmei] + heads[:e1 - 1]
        seconds = _col(sec, e2 + len(heads), ())
        thirds = _col(thr + hole, e3 + len(heads) + 1, ())
        exact = [(a, b, c) for a in heads for b in seconds for c in thirds if len({a, b, c}) == 3]
        if EXACT_PICK == 'UNIVERSE' and exact:                    # shadow only: same point count, chosen from the universe
            strength = lambda c: (rows[c[0]]['win_rank'] + rows[c[1]]['place_rank'] + rows[c[2]]['place_rank'],
                                  rows[c[0]]['win_rank'], c)
            exact = sorted(universe_exact, key=strength)[:len(exact)] or exact

    # 8: bidirectional closure — every bought exact's trio is in 三連複 (BAN-EPRC / CTFP),
    #    and Pair+Trio -> Exact candidates are marked PESS-U when the trio is unique for that head.
    for e in exact:
        trio.add(tuple(sorted(e)))
    pess_u = set()
    for e in exact:
        same_head = [x for x in exact if x[0] == e[0] and set(x) == set(e)]
        if len(same_head) == 1:
            pess_u.add(e)

    # BAN-HAC / BAN-HSC: each S3H hole horse gets one representative trio (◎ + best partner + hole)
    protected = set()
    partner = next((n for n in place if n != honmei), None)
    for h in ev['s3h']:
        if partner and not any(h in t for t in trio):
            t = tuple(sorted((honmei, partner, h)))
            if len(set(t)) == 3:
                trio.add(t)
                protected.add(t)

    # 7: compression to the cap — weak duplicates first (BAN-PRN / BAN-CRP / BAN-MCSS)
    formed_trio, formed_exact = set(trio), list(exact)               # 圧縮の記録（証拠のみ）: 圧縮前に作った組
    weight = lambda c: sum(rows[n]['place_rank'] for n in c)          # larger = weaker
    removed = []
    def total():
        return len(trio) + len(exact)
    # (a) 三連単: thin third branches that duplicate a head already covered, never PESS-U of honmei line
    for e in sorted(exact, key=lambda c: (-rows[c[2]]['place_rank'], -rows[c[1]]['place_rank'])):
        if total() <= CAP_TOTAL:
            break
        if e in pess_u and e[0] == honmei and rows[e[1]]['place_rank'] <= 3:
            continue
        exact.remove(e)
        removed.append(('三連単', e, 'REDUNDANT-THIN-THIRD'))
    # (b) 三連複: drop the weakest combos that do not contain honmei or the ○ axis
    keep = set(axis)
    for t in sorted(trio, key=lambda c: -weight(c)):
        if total() <= CAP_TOTAL:
            break
        if t in protected or (keep & set(t) and any(tuple(sorted(e)) == t for e in exact)):
            continue                                             # hole link / closure backing an exact
        trio.discard(t)
        removed.append(('三連複', t, 'LOW-MATERIALITY'))
    # (c) last resort: stop 三連単 entirely (BAN-PRN 6)
    while total() > CAP_TOTAL and exact:
        e = exact.pop()
        removed.append(('三連単', e, 'CAP-STOP-EXACT'))
    before_cond = set(exact) if EXACT_COND else None
    sc = None
    if EXACT_COND and exact:                                      # shadow only (production None): 圧縮の後、同じ点数・同じ三連複のまま
        # 三連単の組を「買う三連複の中の役割の組（W×P2×P3）」と元の三連単から、条件付き着順の強い順に選び直す
        # （三連複・点数・閉包 G-CONNECT は変わらない＝同じ30点の比較。選ばれなかった組は NOT_SELECTED_POINT_BUDGET）
        ue = set(universe_exact)
        pool = sorted({p for t in trio for p in permutations(t) if p in ue} | set(exact))
        sc = exact_cond_scores(ev['rows'], pool)
        if sc:
            exact = sorted(pool, key=lambda c: (-sc[c], c))[:len(exact)]
    pre_fill = set(trio)
    if TRIO_FILL:                                                  # shadow only (production None)
        roled = sorted(set(W) | set(P2) | set(P3))                # 役割のある馬だけ（W×P2×P3 → 役割馬3頭の組の順）
        extra = sorted(set(combinations(roled, 3)) - set(universe_trio), key=lambda c: (weight(c), c))
        for t in sorted(universe_trio, key=lambda c: (weight(c), c)) + extra:
            if total() >= CAP_TOTAL:
                break
            trio.add(tuple(t))

    # terminal ledger: every W has a head terminal; every BUY P3 appears somewhere or has a reason
    terminal = {}
    for n in W:
        in_exact = any(e[0] == n for e in exact)
        in_trio = any(n in t for t in trio)
        terminal[n] = ('HEAD-PURCHASED' if in_exact else 'HEAD-COMPENSATED-TRIO' if in_trio
                       else 'HEAD-REASONED-ZERO:CAP')
    hole_link = {n: any(n in t for t in trio) or any(n in e for e in exact) for n in ev['s3h']}
    trio_l = sorted(trio, key=lambda c: (weight(c), c))
    gates = {
        'G-ROLE': 'PASS' if all(v != 'UNRESOLVED' for v in terminal.values()) else 'FAIL',
        'G-CONNECT': 'PASS' if all(tuple(sorted(e)) in trio for e in exact) else 'FAIL',
        'G-FREEZE': 'PASS' if universe_trio else 'FAIL',
        'G-CAPITAL': 'PASS' if len(trio_l) + len(exact) <= CAP_TOTAL else 'FAIL',
        'G-HOLE': 'PASS' if all(hole_link.values()) else 'GUARDED',
    }
    compression = compression_ledger(universe_trio, universe_exact, formed_trio, formed_exact, removed, trio_l, exact)
    if EXACT_COND:
        # Keep the compression record intact. A later swap is not a cap removal.
        entry = compression['exact']
        if not before_cond:
            entry['conditional_status'] = 'NO_EXACT'
        elif not sc:
            entry['conditional_status'] = 'HELD_INPUT'
        else:
            new = set(exact)
            dropped = before_cond - new
            added = new - before_cond
            entry['conditional_status'] = 'RESELECTED'
            entry['universe_reselected_out'] = len(dropped & ue)
            entry['reselection'] = {
                'method': 'EXACT_COND', 'added': sorted(added), 'dropped': sorted(dropped),
                'restored': sorted(added & {tuple(e) for name, e, _ in removed if name == '三連単'}),
            }
    prov = {'reselected': bool(sc), 'formation_trio': formation_trio, 'closure_trio': formed_trio - formation_trio - protected,
            'protected': protected, 'fill': set(trio) - pre_fill, 'axis': axis, 'honmei': honmei, 'eshape': eshape,
            'heads': list(heads), 'single': False}
    if SINGLE_MODE:                                                    # shadow only
        trio_l, exact, exacta, single = _single_alloc(ev, rows, trio_l, exact)
        prov['single'] = True
        gates = dict(gates, **exacta_gates(trio_l, exact, exacta, rows))
        out = {'shape': label, 'trio_shape': tshape, 'exact_shape': eshape, 'axis': axis, 'second': second, 'third': third,
               'trio': trio_l, 'exact': exact, 'exacta': exacta, 'single': single, 'removed': removed,
               'removed_ext': removed_ext(rows, trio_l, exact, removed, prov),
               'pess_u': sorted(pess_u), 'terminal': terminal, 'hole_link': hole_link, 'gates': gates,
               'universe': {'trio': len(universe_trio), 'exact': len(universe_exact)}, 'compression': compression,
               'exposure': _exposure(trio_l, exact),
               'points': len(trio_l) + len(exact) + len(exacta), 'stake': (len(trio_l) + len(exact) + len(exacta)) * UNIT,
               'formality': formality(gates), 'strict_structure': strict}
        return out
    return {'shape': label, 'trio_shape': tshape, 'exact_shape': eshape,
            'axis': axis, 'second': second, 'third': third,
            'trio': trio_l, 'exact': exact, 'removed': removed, 'pess_u': sorted(pess_u),
            'removed_ext': removed_ext(rows, trio_l, exact, removed, prov),
            'terminal': terminal, 'hole_link': hole_link, 'gates': gates,
            'universe': {'trio': len(universe_trio), 'exact': len(universe_exact)}, 'compression': compression,
            'exposure': _exposure(trio_l, exact),
            'points': len(trio_l) + len(exact), 'stake': (len(trio_l) + len(exact)) * UNIT,
            'formality': formality(gates), 'strict_structure': strict}


# ばんえい司令部3 2026-12-07 非開催日検収 §4（Drive q-1121）: P3（3着候補の旗）が空のとき券面の組み立ては全馬で代えるが
# （P3 = ... or nos）、厳密な役割の組（W×P2×P3、P3 を全馬で代えない）は空になり、G-FREEZE は代替後の組で PASS する。
# その境界を記録する（記録のみ。G-FREEZE・券面・30点上限・券面SHA は変えない。PASS-STRUCTURE-ONLY は正式 PASS を意味しない）。
def strict_structure(rows, W, P2, nos, compiler_exact):
    P3s = [n for n in nos if rows[n]['role_p3']]
    strict = [(a, b, c) for a in W for b in P2 for c in P3s if len({a, b, c}) == 3]
    return {'status': 'PASS-STRUCTURE-ONLY' if strict else 'UNRESOLVED',
            'p3_fallback_all': not P3s, 'strict_exact': len(strict), 'compiler_exact': len(compiler_exact),
            'mismatch': len(strict) != len(compiler_exact),
            # 司令部3 2026-12-08（Drive q-1147）§2-2：件数一致だけでは同数・異内容を見落とすので集合差も記録（記録のみ）
            'set_mismatch': set(strict) != {tuple(x) for x in compiler_exact},
            'strict_only': len(set(strict) - {tuple(x) for x in compiler_exact}),
            'compiler_only': len({tuple(x) for x in compiler_exact} - set(strict)), 'record_only': True}


# Owner 2026-12-07 決定10: 役割（1着候補 W × 2着候補 P2 × 3着候補 P3）の組の外にある券と、役割上は成立するが買わなかった組
# （未採択セル）に理由コードを残す（removed の拡張、記録のみ・券面は変えない）。役割の集合は review.role_receipt_audit と同じ
# 厳密な定義（role_w・role_p2・role_p3 の旗。P3 が空でも全馬で代えない）。記録の形は removed と同じ (券種, 組, 理由)。
OUTSIDE_REASONS = {
    'OUTSIDE_ROLE_ANA_MARK': '穴印（S3H）の馬を1点は券面につなぐ線（BAN-HAC：◎＋相手1頭＋穴）',
    'OUTSIDE_ROLE_TRIO_FILL': '三連複の補充（TRIO_FILL、影の候補だけ）で役割馬3頭の組から足した線',
    'OUTSIDE_ROLE_EXACT_CLOSURE': '買った三連単の3頭を三連複にも入れる閉包（BAN-EPRC）で入った組',
    'OUTSIDE_ROLE_HONMEI_HEAD': '◎を三連単の頭に置く規則（◎が W でないとき）',
    'OUTSIDE_ROLE_FORMATION': '列の組み立て（◎軸・2列目・3列目は勝ち／複勝／穴の順位で作り、役割の旗に依らない）',
    'OUTSIDE_ROLE_SINGLE_ALLOC': '同じ30点の配分（SINGLE_MODE、影の候補だけ）',
}
NOT_SELECTED_REASONS = {
    'NOT_SELECTED_COMPRESSION': '作ったが30点への圧縮（弱い重複から：REDUNDANT-THIN-THIRD・LOW-MATERIALITY）で外した',
    'NOT_SELECTED_CAP30': '30点上限の最後の手段（CAP-STOP-EXACT）または補充が上限に達して入らなかった',
    'NOT_SELECTED_NO_EXACT_SHAPE': '券面の型が三連単不発動（LOW-CONFIDENCE、BAN-TAG）',
    'NOT_SELECTED_HEAD_LIMIT': '三連単の頭の数（型の1列目の頭数）に入らなかった',
    'NOT_SELECTED_COLUMN_LIMIT': '列の幅（2列目・3列目の頭数）に入らず組み立てで作られなかった',
    'NOT_SELECTED_AXIS': '三連複の軸（◎、2頭軸なら○も）を含まない組',
    'NOT_SELECTED_POINT_BUDGET': '同じ点数のまま強い順に選ぶ（EXACT_PICK=UNIVERSE、影の候補だけ）で選ばれなかった',
    'NOT_SELECTED_SINGLE_BUDGET': '同じ30点の配分（SINGLE_MODE、影の候補だけ）の枠に入らなかった',
}


def removed_ext(rows, trio, exact, removed, prov):
    """役割の組の外の券（outside）と、役割上は成立するが買わなかった組（not_selected）の理由（removed の拡張、記録のみ）。"""
    W = [n for n in rows if rows[n].get('role_w')]
    P2 = [n for n in rows if rows[n].get('role_p2')]
    P3 = [n for n in rows if rows[n].get('role_p3')]
    U = {(a, b, c) for a in W for b in P2 for c in P3 if len({a, b, c}) == 3}
    UT = {tuple(sorted(x)) for x in U}
    T = {tuple(sorted(x)) for x in trio}
    E = {tuple(x) for x in exact}
    rem = {}
    for r in removed:
        key = (r[0], tuple(sorted(r[1])) if r[0] == '三連複' else tuple(r[1]))
        rem.setdefault(key, r[2])
    single = prov.get('single')
    outside, not_sel = [], []
    for t in sorted(T - UT):
        why = ('OUTSIDE_ROLE_SINGLE_ALLOC' if single else 'OUTSIDE_ROLE_TRIO_FILL' if t in prov['fill']
               else 'OUTSIDE_ROLE_ANA_MARK' if t in prov['protected']
               else 'OUTSIDE_ROLE_EXACT_CLOSURE' if t in prov['closure_trio'] else 'OUTSIDE_ROLE_FORMATION')
        outside.append(('三連複', list(t), why))
    for e in sorted(E - U):
        why = ('OUTSIDE_ROLE_SINGLE_ALLOC' if single else
               'OUTSIDE_ROLE_HONMEI_HEAD' if e[0] not in W and e[0] == prov['honmei'] else 'OUTSIDE_ROLE_FORMATION')
        outside.append(('三連単', list(e), why))
    for t in sorted(UT - T):
        r = rem.get(('三連複', t))
        why = ('NOT_SELECTED_SINGLE_BUDGET' if single else 'NOT_SELECTED_COMPRESSION' if r
               else 'NOT_SELECTED_CAP30' if TRIO_FILL and t not in prov['formation_trio']
               else 'NOT_SELECTED_AXIS' if not set(prov['axis']) & set(t) else 'NOT_SELECTED_COLUMN_LIMIT')
        not_sel.append(('三連複', list(t), why))
    for e in sorted(U - E):
        r = rem.get(('三連単', e))
        why = ('NOT_SELECTED_SINGLE_BUDGET' if single else
               ('NOT_SELECTED_CAP30' if r == 'CAP-STOP-EXACT' else 'NOT_SELECTED_COMPRESSION') if r
               else 'NOT_SELECTED_NO_EXACT_SHAPE' if not prov['eshape']
               else 'NOT_SELECTED_POINT_BUDGET' if EXACT_PICK == 'UNIVERSE' or prov.get('reselected')
               else 'NOT_SELECTED_HEAD_LIMIT' if e[0] not in prov['heads'] else 'NOT_SELECTED_COLUMN_LIMIT')
        not_sel.append(('三連単', list(e), why))
    counts = {}
    for _, _, why in outside + not_sel:
        counts[why] = counts.get(why, 0) + 1
    return {'role_set': 'role_w×role_p2×role_p3（review.role_receipt_audit と同じ厳密な集合）', 'U': len(U), 'UT': len(UT),
            'outside': outside, 'not_selected': not_sel, 'counts': dict(sorted(counts.items())), 'record_only': True}


def formality(gates):
    return 'FORMAL' if all(v in ('PASS', 'GUARDED', 'NOT-APPLICABLE') for v in gates.values()) else 'REFERENCE-RENDERED'


def exacta_gates(trio, exact, exacta, rows):
    """馬単を含む券面の自動検査（2026-12-03 (b)。本番の三連複・三連単だけの券面では呼ばない）。
    - G-CAPITAL: 馬単・三連単・三連複の合計が30点以内
    - G-CONNECT: 三連単の3頭の組が三連複にある（本番と同じ閉包）
    - G-EXACTA: 馬単は2頭・別の馬・重複なし、1着は W（role_w）、2着は P2 か W（役割の無い馬を馬単に置かない）"""
    tset = {tuple(sorted(t)) for t in trio}
    ok = all(len(e) == 2 and e[0] != e[1] and e[0] in rows and e[1] in rows and rows[e[0]].get('role_w')
             and (rows[e[1]].get('role_p2') or rows[e[1]].get('role_w')) for e in exacta) \
        and len({tuple(e) for e in exacta}) == len(exacta)
    return {'G-CAPITAL': 'PASS' if len(trio) + len(exact) + len(exacta) <= CAP_TOTAL else 'FAIL',
            'G-CONNECT': 'PASS' if all(tuple(sorted(e)) in tset for e in exact) else 'FAIL',
            'G-EXACTA': ('PASS' if ok else 'FAIL') if exacta else 'NOT-APPLICABLE'}


def compression_ledger(universe_trio, universe_exact, formed_trio, formed_exact, removed, trio, exact):
    """圧縮の記録（2026-12-02 開催の無い日の作業 (a)、証拠のみ・券面は変えない）。券種ごとに
    universe＝役割の全組合せ（W×P2×P3）の数、formed＝1〜3列目の組み立てで作った数（圧縮前）、removed＝30点への圧縮で
    外した数（規則ごと）、kept＝買った数、universe_kept／universe_removed／universe_not_formed＝役割の全組合せのうち
    買った・圧縮で外した・組み立てで作られなかった数。"""
    ut, ue = {tuple(sorted(x)) for x in universe_trio}, {tuple(x) for x in universe_exact}
    kt, ke = {tuple(sorted(x)) for x in trio}, {tuple(x) for x in exact}
    ft, fe = {tuple(sorted(x)) for x in formed_trio}, {tuple(x) for x in formed_exact}
    out = {'cap': CAP_TOTAL}
    for kind, name, U, F, K, norm in (('trio', '三連複', ut, ft, kt, lambda c: tuple(sorted(c))),
                                       ('exact', '三連単', ue, fe, ke, tuple)):
        rem = [r for r in removed if r[0] == name]
        by_rule = {}
        for r in rem:
            by_rule[r[2]] = by_rule.get(r[2], 0) + 1
        R = {norm(r[1]) for r in rem}
        out[kind] = {'universe': len(U), 'formed': len(F), 'removed': len(rem), 'removed_by_rule': by_rule, 'kept': len(K),
                     'universe_kept': len(U & K), 'universe_removed': len(U & (R - K)), 'universe_not_formed': len(U - F - K)}
    return out


def _single_alloc(ev, rows, base_trio, base_exact):
    """馬単・三連単を主戦、三連複を保険にした同じ30点の配分（SINGLE_MODE の影の候補だけ）。

    予想（印・役割・順位）は本番と同じものを使い、券面だけを組み替える。
    - 1着候補: W（role_w）を勝ちの順位で全部。◎だけを1着に固定しない
    - 馬単: 1着候補 × 2着候補（role_p2 か role_w）を、勝ち順位＋複勝順位の小さい順
    - 三連単: 1着候補 × 2着候補 × 3着候補（role_p3・p2・w）を、勝ち順位＋複勝順位×2 の小さい順
    - 三連複（保険）: 選んだ三連単の3頭の組を先に入れ（着順の入れ替わりを守る）、残りを本番の三連複の順で足す
    - モード: A＝馬単重点、B＝三連単重点、C＝レースの型（intel.race_structure）で 一強→B・二強/三強→A・混戦→保護（三連複厚め）
    点数は合計30点以内。足りない券種の余りは三連複に回す。
    """
    import intel
    mode = SINGLE_MODE
    struct = intel.race_structure(list(rows.values()))
    if mode == 'C':
        key = {'ONE': 'B', 'TWO': 'A', 'THREE': 'A'}.get(struct, 'PROTECT')
    else:
        key = mode
    b_ex, b_tri, b_trio = SINGLE_BUDGET[key]
    hon = ev.get('honmei')
    wr = lambda n: rows[n]['win_rank']
    pr = lambda n: rows[n]['place_rank']
    heads = sorted([n for n, r in rows.items() if r.get('role_w')], key=wr) or ([hon] if hon in rows else [])
    seconds = sorted([n for n, r in rows.items() if r.get('role_p2') or r.get('role_w')], key=pr)
    thirds = sorted([n for n, r in rows.items() if r.get('role_p3') or r.get('role_p2') or r.get('role_w')], key=pr)
    exacta_u = sorted({(a, b) for a in heads for b in seconds if a != b}, key=lambda c: (wr(c[0]) + pr(c[1]), c))
    tri_u = sorted({(a, b, c) for a in heads for b in seconds for c in thirds if len({a, b, c}) == 3},
                   key=lambda c: (wr(c[0]) + 2 * pr(c[1]) + pr(c[2]), c))
    exacta = exacta_u[:b_ex]
    exact = tri_u[:b_tri]
    trio_room = CAP_TOTAL - len(exacta) - len(exact)
    trio = []
    for t in [tuple(sorted(e)) for e in exact] + [tuple(x) for x in base_trio]:
        if t not in trio and len(trio) < min(trio_room, b_trio + (b_ex - len(exacta)) + (b_tri - len(exact))):
            trio.append(t)
    single = {'mode': mode, 'used': key, 'structure': struct, 'budget': {'exacta': b_ex, 'trifecta': b_tri, 'trio': b_trio},
              'heads': heads, 'points': {'exacta': len(exacta), 'trifecta': len(exact), 'trio': len(trio)}}
    return [list(t) for t in trio], [tuple(e) for e in exact], [tuple(e) for e in exacta], single


def _exposure(trio, exact):
    """horse_role_exposure_trace (KRS-BAN Compiler v1.3.0; evidence only): per horse, how many bought
    三連単 have it as HEAD / P2 / P3 and how many 三連複 contain it. Single-hub dependence is visible here."""
    out = {}
    for t in trio:
        for n in t:
            out.setdefault(str(n), {'head': 0, 'p2': 0, 'p3': 0, 'trio': 0})['trio'] += 1
    for e in exact:
        for k, n in zip(('head', 'p2', 'p3'), e):
            out.setdefault(str(n), {'head': 0, 'p2': 0, 'p3': 0, 'trio': 0})[k] += 1
    return dict(sorted(out.items(), key=lambda kv: int(kv[0])))
