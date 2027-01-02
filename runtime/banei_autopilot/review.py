"""ばんえい版 反省会（post-result review）— 全レースの結果が出たら自動で作る。

反省・較正条項 v2.2 / KMS v2.2 の型（地方版 review.py と同じ P0/P1/P2）:
  P0 = 実行・情報の欠陥（締切超過・情報源欠落・FORMAL不成立・直前見直し失敗）→ コードの欠陥は夜間タスクが修正する
  P1 = 役割・接続の欠陥（勝ち馬がW外・2着がP2外・3着がP3外・穴印の未接続）→ 件数を数え、R30でOwnerへ判断材料
  P2 = 較正候補（券種別PFS・1枠外の取りこぼし・Rev1/Rev2）→ 影の計測のみ。単日では数値を変えない（R30/R100＋Owner承認）
原因コード C0 入力 / C1 指数 / C2 役割 / C3 接続 / C4 資金・幅 / C5 実券 / C6 較正。
"""
import json
import re
from pathlib import Path
from collections import Counter

DECISION_STAGES = (30, 100)


def _j(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def _ret(tk, pay, kind):
    k, src = {'trio': ('TRIO', tk['trio']), 'exacta': ('EXACTA', tk.get('exacta') or [])}.get(kind, ('TRIFECTA', tk['exact']))
    P = pay.get(k, {})
    return sum(P.get('-'.join(map(str, x)), 0) for x in src)


def cross_pair_third(exact, order):
    """Cross-Pair Compensation（v3.7-BAN Rev.2 起案根拠、帯広 2026-09-05 6R・7R）: 1-2着の並び（頭×P2）は三連単で
    買っていたのに、3着馬はその並びの3着に無く、別の並びの3着にだけ買っていた（別の並びの3着を補償とみなす誤り）。
    証拠のみ（券面・点数には影響しない）。"""
    if not exact or not order or len(order) < 3:
        return None
    w, s, t = (str(x) for x in order[:3])
    ex = [tuple(str(n) for n in x) for x in exact if len(x) == 3]
    pair_thirds = {x[2] for x in ex if x[0] == w and x[1] == s}
    other_thirds = {x[2] for x in ex if not (x[0] == w and x[1] == s)}
    return {'pair_bought': bool(pair_thirds), 'third_under_pair': t in pair_thirds,
            'third_elsewhere': t in other_thirds,
            'cross_pair_third': bool(pair_thirds) and t not in pair_thirds and t in other_thirds}


def role_set_coverage(rows, order):
    """役割の被覆と集合の大きさを一緒に保存する（地方 根幹思想 Rev1 §11 Coverage≠Discrimination・
    Scientific Reset §6）。無作為基準＝集合の頭数÷出走頭数（その頭数を無作為に選んだときの的中確率）。
    較正済みの conformal 集合ではない。証拠のみ（券面・点数には影響しない）。"""
    if not rows or not order or len(order) < 3:
        return None
    n = len(rows)
    has_pop = any(x.get('pop') is not None for x in rows)
    by_pop = [str(x['no']) for x in sorted(rows, key=lambda x: (x.get('pop') is None, x.get('pop') or 0, int(x['no'])))]
    out = {}
    for pos, role in (('1', 'role_w'), ('2', 'role_p2'), ('3', 'role_p3')):
        members = {str(x['no']) for x in rows if x.get(role)}
        target = str(order[int(pos) - 1])
        out[role] = {'size': len(members), 'hit': target in members,
                     'random_base': round(len(members) / n, 3) if n else None}
        if has_pop:
            # 同じ頭数を凍結時点の人気順に選んだ対照（ChatGPT 司令部 ばんえい 12/29 全12R独立反省 §1：
            # 「同じ候補頭数の人気順対照」）。役割が市場より多く捕まえているかを見るだけ（証拠のみ）。
            out[role]['pop_hit'] = target in set(by_pop[:len(members)])
    return out


def top2_gap(rows, key='win_score'):
    """上位2頭の得点差（地方 KRS-Engine 運用接続規程 v1.6 Rev.4 の LOW-DISCRIMINATION を読み替え）。
    差が小さいレースは馬の区別がついていない。閾値は置かず、差の大小で◎の成績を分けて数えるだけ（証拠のみ）。"""
    sc = sorted((x.get(key) for x in rows or [] if x.get(key) is not None), reverse=True)
    return round(sc[0] - sc[1], 2) if len(sc) >= 2 else None


def coverage_summary(revs):
    """累計：役割ごとの的中率と無作為基準の平均、上位2頭の差（中央値で上下に分けた◎1着数）。"""
    cov = [x['role_coverage'] for x in revs if x.get('role_coverage')]
    res = {}
    for role in ('role_w', 'role_p2', 'role_p3'):
        c = [x[role] for x in cov]
        if c:
            res[role] = {'races': len(c), 'hit_rate': round(sum(x['hit'] for x in c) / len(c), 3),
                         'random_base': round(sum(x['random_base'] or 0 for x in c) / len(c), 3),
                         'mean_size': round(sum(x['size'] for x in c) / len(c), 2)}
            cp = [x for x in c if 'pop_hit' in x]
            if cp:
                res[role]['pop_races'] = len(cp)
                res[role]['pop_hit_rate'] = round(sum(x['pop_hit'] for x in cp) / len(cp), 3)
                res[role]['role_hit_on_pop_races'] = round(sum(x['hit'] for x in cp) / len(cp), 3)
    g = sorted(x['top2_gap'] for x in revs if x.get('top2_gap') is not None)
    if g:
        med = g[len(g) // 2]
        lo = [x for x in revs if x.get('top2_gap') is not None and x['top2_gap'] < med]
        hi = [x for x in revs if x.get('top2_gap') is not None and x['top2_gap'] >= med]
        res['top2_gap'] = {'median': med, 'low_races': len(lo), 'low_honmei_win': sum(x['honmei_finish'] == 1 for x in lo),
                           'high_races': len(hi), 'high_honmei_win': sum(x['honmei_finish'] == 1 for x in hi)}
    return res or None


def longshot_lane_trend(revs, min_pop=6, split=5):
    """人気薄の好走馬だけで走路の偏りを読む（Owner 追加 YouTube「トラックバイアスって何？」2026-11-23 精読：
    1〜3番人気の決着は能力で決まっただけかもしれないので偏りの根拠にせず、6番人気以下で3着内に来た馬の通り道を見る）。
    ばんえいでは馬番＝走路番号なので、内側（1〜split）と外側（split+1〜）の占有を、3着内の全馬と比べて数える。
    閾値・補正は置かない。証拠のみ（券面・点数には影響しない）。"""
    allf, ls = [0, 0], [0, 0]
    for x in revs:
        for f in (x.get('finishers') or {}).values():
            no, pop = f.get('no'), f.get('pop')
            if no is None:
                continue
            side = 0 if int(no) <= split else 1
            allf[side] += 1
            if pop is not None and int(pop) >= min_pop:
                ls[side] += 1
    if not sum(ls):
        return None
    return {'min_pop': min_pop, 'split': split, 'longshot_inner': ls[0], 'longshot_outer': ls[1],
            'longshot_inner_share': round(ls[0] / sum(ls), 3),
            'all_inner_share': round(allf[0] / sum(allf), 3) if sum(allf) else None, 'all_top3': sum(allf)}


def result_orders(res):
    """同着を含む成立着順（11/23 ChatGPT 反省 P0-2：4R 3着 7・8 同着）。三連単の払戻組番が2つ以上あれば
    そのすべてを、無ければ order の先頭3頭を返す。精算（run.settle_race）は払戻表の全組を見るので正しいが、
    反省の first_failure・役割の当否は order[:3] だけを見ていた。証拠のみ。"""
    tri = ((res or {}).get('payouts') or {}).get('TRIFECTA') or {}
    outs = []
    for k in tri:
        try:
            o = tuple(int(x) for x in str(k).split('-'))
        except ValueError:
            continue
        if len(o) == 3 and o not in outs:
            outs.append(o)
    base = tuple(int(x) for x in (res or {}).get('order', [])[:3])
    if len(outs) >= 2:
        return sorted(outs, key=lambda o: (o != base, o))
    return [base] if len(base) == 3 else []


CHAIN = ('HORSE', 'ROLE_W', 'ROLE_P2', 'ROLE_P3', 'TRIO', 'HEAD', 'ORDERED_PAIR', 'THIRD')


def pair_via(tk, w, s):
    """1-2着の組をどの券で持っていたか（Drive 精読 n347 の ban 接続、証拠のみ）。
    EXACTA=馬単券に w-s／TRIFECTA_ONLY=三連単の頭2頭のみ／TRIO_ONLY=三連複に2頭とも入るのみ／None=無し。
    pair_in_tickets は三連単・三連複を合わせた被覆なので、馬単券の的中（exacta_ticket_hit）とは別に数える。"""
    if any(len(x) == 2 and x[0] == w and x[1] == s for x in tk.get('exacta') or []):
        return 'EXACTA'
    if any(len(x) == 3 and x[0] == w and x[1] == s for x in tk.get('exact') or []):
        return 'TRIFECTA_ONLY'
    if any({w, s} <= set(x) for x in tk.get('trio') or []):
        return 'TRIO_ONLY'
    return None


def compression_loss(fin, order3, tk):
    """着順の組が役割の全組合せ（W×P2×P3）にあったのに、30点への圧縮で券面から外れたか（証拠のみ）。"""
    w_, s_, t_ = order3
    in_univ = all(fin[k]['in_role'] for k in ('1', '2', '3'))
    return {'in_universe': in_univ,
            'compressed_out_trio': bool(in_univ and not any(set(x) == {w_, s_, t_} for x in tk.get('trio') or [])),
            'compressed_out_exact': bool(in_univ and not any(tuple(x) == (w_, s_, t_) for x in tk.get('exact') or []))}


def compression_loss_what(path_trio, path_exact):
    """P1:COMPRESSION_LOSS の説明を、着順の組が実際に消えた段階（drop_path の経路）に合わせる（2026-12-05 反省会）。

    12/05 11R は圧縮で外した券が 0 件で、着順の組は三連複・三連単とも NOT_FORMED（◎1頭軸の組み立てで作られず）
    だったのに「30点への圧縮で券面から外れた」と表示され、原因（組み立てか圧縮か）を取り違えやすかった。
    id と数え方は変えない（累計の P1 件数は従来どおり）。説明の文言だけを経路で分ける。
    """
    paths = [str(p or '') for p in (path_trio, path_exact)]
    removed = any(p.startswith('REMOVED') for p in paths)
    not_formed = any(p == 'NOT_FORMED' for p in paths)
    if 'RESELECTED_OUT:EXACT_COND' in paths:
        stage = '三連単は圧縮後の再選定で外れた'
    elif removed and not_formed:
        stage = '30点への圧縮で消えた券と、1〜3列目の組み立てで作られなかった券がある'
    elif removed:
        stage = '30点への圧縮で券面から外れた'
    elif not_formed:
        stage = '1〜3列目の組み立て（◎軸・列の構成）で作られず券面に無かった（圧縮で外した券ではない）'
    else:
        stage = '30点に収める段階で券面から外れた'
    return f'1〜3着は役割に入っていたのに、{stage}（三連複 {paths[0] or "-"}・三連単 {paths[1] or "-"}）'


def compression_loss_stage(path_trio, path_exact):
    """P1:COMPRESSION_LOSS の段階の区分（2026-12-22 Drive 精読 HQ3_BAN_CP012 B12_MATCH・TRANSITIONS）。
    12/13〜21 の60R で既存の圧縮損失ラベル8件は8件とも頭（組み立て）の時点で着順の組が作られておらず、5件では
    削除された券すら無かった。id と数え方は変えず、集計で分けられるよう evidence に段階を残す（記録のみ）。
    REMOVED＝作ったが30点への圧縮で削除／NOT_FORMED＝組み立てで作られず／MIXED＝券種で両方／OTHER＝それ以外。"""
    paths = [str(p or '') for p in (path_trio, path_exact)]
    removed = any(p.startswith('REMOVED') for p in paths)
    not_formed = any(p == 'NOT_FORMED' for p in paths)
    if 'RESELECTED_OUT:EXACT_COND' in paths:
        return 'RESELECTION'
    return 'MIXED' if removed and not_formed else 'REMOVED' if removed else 'NOT_FORMED' if not_formed else 'OTHER'


def trio_in_unordered_universe(roles, trio):
    """三連複の組 {a,b,c} が順序なしの役割集合にあるか（W・P2・P3 に別々の馬を1頭ずつ割り当てられるか）。

    司令部3 2026-12-13（Drive q-1195）§5：12/13 4R の正解三連複 2-8-10 は 1着8番が W 外でも、10番 W・2番 P2・8番 P3 で
    無順序の集合にあり、組み立て（AXIS）で作られなかった。従来の path_trio は着順どおり（1着∈W・2着∈P2・3着∈P3）で
    役割外と数えるため、三連複の経路を無順序の定義で別に記録する（証拠のみ、従来の数え方は変えない）。
    roles: {馬番(int): {'W','P2','P3'} の部分集合}。
    """
    from itertools import permutations
    a = [int(x) for x in trio]
    return any('W' in roles.get(x, ()) and 'P2' in roles.get(y, ()) and 'P3' in roles.get(z, ())
               for x, y, z in permutations(a, 3))


def drop_path(fin, order3, tk, roles=None):
    """着順の組が券面に無かった経路（11/30 ChatGPT 反省 P0-2・P0-3 の読み替え、地方版の正解経路の内訳と同じ考え。証拠のみ）。

    券種ごとに SELECTED（買った）／REMOVED:<理由>（作ったが30点への圧縮で消した、tickets.removed に記録あり）／
    NOT_FORMED（役割の全組合せにはあったが、1〜3列目の組み立てで作られなかった＝削除の記録が残らない）／
    OUT_OF_ROLE（役割の段階で無い）。役割外の馬を含む組が当たったときは hit_outside_role（穴印の線などで拾った当たり）。
    """
    w_, s_, t_ = (int(x) for x in order3)
    in_univ = all(fin[k]['in_role'] for k in ('1', '2', '3'))
    removed = tk.get('removed') or []

    def _path(kind, bought, key):
        if bought:
            return 'SELECTED'
        if kind == '三連単':
            trace = ((tk.get('compression') or {}).get('exact') or {}).get('reselection') or {}
            if trace.get('method') == 'EXACT_COND' and any(key(x) for x in trace.get('dropped', [])):
                return 'RESELECTED_OUT:EXACT_COND'
        for r in removed:
            if len(r) >= 3 and r[0] == kind and key(r[1]):
                return f'REMOVED:{r[2]}'
        return 'NOT_FORMED' if in_univ else 'OUT_OF_ROLE'

    is_trio = lambda x: {int(v) for v in x} == {w_, s_, t_}
    is_exact = lambda x: tuple(int(v) for v in x) == (w_, s_, t_)
    trio_b = any(is_trio(x) for x in tk.get('trio') or [])
    exact_b = any(is_exact(x) for x in tk.get('exact') or [])
    out = {'path_trio': _path('三連複', trio_b, is_trio),
           'path_exact': _path('三連単', exact_b, is_exact) if tk.get('exact') or any(r[0] == '三連単' for r in removed) else 'NO_EXACT',
           'hit_outside_role': bool((trio_b or exact_b) and not in_univ)}
    if roles is not None:                                  # 無順序の定義での三連複の経路（記録のみ）
        p = out['path_trio']
        if p == 'OUT_OF_ROLE' and trio_in_unordered_universe(roles, (w_, s_, t_)):
            p = 'NOT_FORMED'
        out['path_trio_unordered'] = p
    return out


def drop_path_summary(revs):
    """drop_path の累計（券種ごとの経路の数と、役割外で拾った当たりのレース数）。"""
    out = {'trio': Counter(), 'exact': Counter(), 'hit_outside_role': 0}
    for x in revs:
        d = (x.get('funnel') or {})
        if 'path_trio' not in d:
            continue
        out['trio'][d['path_trio'].split(':')[0]] += 1
        out['exact'][d['path_exact'].split(':')[0]] += 1
        out['hit_outside_role'] += bool(d.get('hit_outside_role'))
        if 'path_trio_unordered' in d:
            out.setdefault('trio_unordered', Counter())[d['path_trio_unordered'].split(':')[0]] += 1
    res = {'trio': dict(out['trio']), 'exact': dict(out['exact']), 'hit_outside_role': out['hit_outside_role']}
    if 'trio_unordered' in out:
        res['trio_unordered'] = dict(out['trio_unordered'])
    return res


def role_receipt_audit(rows, tk):
    """役割集合と券面の構造監査（12/02 ばんえい司令部3 BAN-ROLE-RECEIPT-AUDIT-r1、結果を使わない。証拠のみ）。

    凍結時点の role_w/role_p2/role_p3 から U＝W×P2×P3（同じ馬の重複を除く）と UT＝順序なしの集合を作り、
    券面の三連単・三連複のうち集合外の組（ROLE_EXCEPTION_REVIEW：承認済みの例外を排除しない）と、
    U にあるのに三連単で買わず tickets.removed にも記録が無い組の数（UNRESOLVED_SELECTION：全件購入は要求しない）を数える。
    三連複での出現を1着の代替とは見なさない。券面・係数は変えない。
    """
    W = [int(x['no']) for x in rows if x.get('role_w')]
    P2 = [int(x['no']) for x in rows if x.get('role_p2')]
    P3 = [int(x['no']) for x in rows if x.get('role_p3')]
    U = {(a, b, c) for a in W for b in P2 for c in P3 if len({a, b, c}) == 3}
    UT = {tuple(sorted(x)) for x in U}
    E = {tuple(int(v) for v in x) for x in tk.get('exact') or []}
    T = {tuple(sorted(int(v) for v in x)) for x in tk.get('trio') or []}
    RE = {tuple(int(v) for v in r[1]) for r in tk.get('removed') or [] if len(r) >= 2 and r[0] == '三連単'}
    # Owner 2026-12-07 決定10: tickets.removed_ext（役割の組の外の券・未採択セルの理由コード）も読む。記録の無い古い券面は従来どおり
    ext = tk.get('removed_ext') or {}
    norm = lambda kind, c: tuple(sorted(int(v) for v in c)) if kind == '三連複' else tuple(int(v) for v in c)
    out_why = {(r[0], norm(r[0], r[1])): r[2] for r in ext.get('outside') or [] if len(r) >= 3}
    ns_why = {(r[0], norm(r[0], r[1])): r[2] for r in ext.get('not_selected') or [] if len(r) >= 3}
    NE = {c for k, c in ns_why if k == '三連単'}
    oE = sorted(E - U)
    oT = sorted(T - UT)
    unlogged = len([x for x in U if x not in E and x not in RE and x not in NE])
    status = 'REVIEW' if (not P3 or oE or oT or unlogged) else 'NO_SET_MISMATCH'
    outside_reasons, not_selected_reasons = Counter(), Counter()
    unreasoned = 0
    for kind, xs in (('三連単', oE), ('三連複', oT)):
        for x in xs:
            w = out_why.get((kind, x))
            if w:
                outside_reasons[w] += 1
            else:
                unreasoned += 1
    for (kind, c), w in ns_why.items():
        if (kind == '三連単' and c in U and c not in E) or (kind == '三連複' and c in UT and c not in T):
            not_selected_reasons[w] += 1
    return {'U': len(U), 'UT': len(UT), 'outside_exact': [list(x) for x in oE], 'outside_trio': [list(x) for x in oT],
            'unlogged': unlogged, 'no_p3': not P3, 'points': len(E) + len(T), 'status': status,
            'reason_ledger': bool(ext), 'outside_reasons': dict(sorted(outside_reasons.items())),
            'outside_unreasoned': unreasoned, 'not_selected_reasons': dict(sorted(not_selected_reasons.items()))}


def role_receipt_summary(revs):
    """role_receipt_audit の累計（集合外の券の点数・レース数、未記録の未採択セル）。"""
    a = [x['role_receipt'] for x in revs if x.get('role_receipt')]
    return {'races': len(a), 'review': sum(1 for x in a if x['status'] == 'REVIEW'),
            'outside_exact': sum(len(x['outside_exact']) for x in a), 'outside_trio': sum(len(x['outside_trio']) for x in a),
            'races_outside': sum(1 for x in a if x['outside_exact'] or x['outside_trio']),
            'unlogged': sum(x['unlogged'] for x in a)}


def role_reason_summary(revs):
    """役割の組の外の券・未採択セルの理由コードの累計（Owner 2026-12-07 決定10、tickets.removed_ext を読んだ記録だけ）。"""
    a = [x['role_receipt'] for x in revs if (x.get('role_receipt') or {}).get('reason_ledger')]
    out, ns = Counter(), Counter()
    for x in a:
        out.update(x.get('outside_reasons') or {})
        ns.update(x.get('not_selected_reasons') or {})
    return {'races': len(a), 'outside_reasons': dict(sorted(out.items())),
            'outside_unreasoned': sum(x.get('outside_unreasoned', 0) for x in a),
            'not_selected_reasons': dict(sorted(ns.items()))}


def winner_off_ticket(tk, winner, stake=None):
    """勝ち馬が券面のどの組にも入らないまま点数を使ったか（中央 11/23 反省 P0-05「W 被覆なしの点数拡張」の読み替え。証拠のみ）。"""
    if winner is None or not tk.get('points'):
        return None
    on = any(winner in x for x in (tk.get('trio') or [])) or any(winner in x for x in (tk.get('exact') or []))
    return {'winner_on_ticket': on, 'points': tk['points'], 'wasted_points': 0 if on else tk['points'],
            'wasted_stake': 0 if on or stake is None else stake}


def axis_dependency(tk, order):
    """二頭軸の共倒れ監査（Drive q461「JRA_20261107_P0_P2_Verification」京都2R：三連複の全券が2頭の同時好走に依存して全損、の読み替え）。
    tickets.axis が2頭（◎○二頭軸）のとき、両軸を含む券の点数・割合、両軸とも3着内だったか、片軸が3着外で両軸依存の券が全部外れたか。
    1頭軸のときは軸を含む券の割合と軸の3着内だけ。証拠のみ（券面・点数・見送りには使わない）。"""
    axis = [int(a) for a in (tk.get('axis') or [])]
    if not axis or not order or len(order) < 3:
        return None
    top3 = {int(n) for n in order[:3]}
    tix = [tuple(int(n) for n in x) for x in (tk.get('trio') or [])] + [tuple(int(n) for n in x) for x in (tk.get('exact') or [])]
    if not tix:
        return None
    dep = [x for x in tix if all(a in x for a in axis)]
    in3 = [a in top3 for a in axis]
    out = {'axis': axis, 'n_axis': len(axis), 'tickets': len(tix), 'axis_tickets': len(dep),
           'axis_share': round(len(dep) / len(tix), 2), 'axis_in_top3': sum(in3),
           'all_axis_top3': all(in3)}
    out['axis_wipeout'] = bool(dep) and not out['all_axis_top3']      # 軸依存の券は1点も当たらない
    out['wipeout_points'] = len(dep) if out['axis_wipeout'] else 0
    out['co_failure'] = len(axis) >= 2 and not any(in3)                # 二頭軸が両方とも3着外
    return out


def failure_chain(rows, marks, tk, order):
    """断線の多層記録（11/23 ChatGPT 反省 P0-5：単一の first_failure だけで原因を決めない）。
    HORSE（3頭とも印内）→ ROLE_W/P2/P3（着順ごとの役割）→ TRIO（三連複の組）→ HEAD（三連単の頭に勝ち馬）
    → ORDERED_PAIR（1→2着の並び）→ THIRD（1→2→3着の並び）の各層の成否を全部残し、欠けた層の一覧と最初の欠損を返す。
    三連単を買っていないレースは HEAD 以降を None。証拠のみ（券面・点数には影響しない）。"""
    if not order or len(order) < 3:
        return None
    w, s, t = (str(x) for x in order[:3])
    R = {str(x['no']): x for x in (rows or [])}
    mk = {str(k): v for k, v in (marks or {}).items()}
    ex = [tuple(str(n) for n in x) for x in (tk.get('exact') or []) if len(x) == 3]
    trio = {tuple(sorted(str(n) for n in x)) for x in (tk.get('trio') or [])}
    st = {'HORSE': all(mk.get(n) for n in (w, s, t)),
          'ROLE_W': bool((R.get(w) or {}).get('role_w')),
          'ROLE_P2': bool((R.get(s) or {}).get('role_p2')),
          'ROLE_P3': bool((R.get(t) or {}).get('role_p3')),
          'TRIO': tuple(sorted((w, s, t))) in trio if trio else None,
          'HEAD': any(x[0] == w for x in ex) if ex else None,
          'ORDERED_PAIR': any(x[:2] == (w, s) for x in ex) if ex else None,
          'THIRD': (w, s, t) in set(ex) if ex else None}
    failed = [k for k in CHAIN if st[k] is False]
    return {'layers': st, 'failed': failed, 'first': failed[0] if failed else 'NONE',
            'exact_set': exact_set_path(ex, (w, s, t))}


def exact_set_path(ex, order3):
    """三連単の買い目に正解の3頭がいたか（Drive HQ3_BAN_CP042・043 の経路分類のうち、買った券だけで読める部分）。
    HIT＝正順を買っていた／SET_WRONG_ORDER＝同じ3頭の別の並びだけを買っていた／NO_SET＝正解の3頭の並びを1点も買っていない／
    None＝三連単なし。最終券面のみの分類。候補段階での消失と配分ゼロは区別できない。
    証拠のみ（券面・点数・本番の判定には影響しない）。"""
    if not ex:
        return None
    o = tuple(str(n) for n in order3)
    if o in set(ex):
        return 'HIT'
    return 'SET_WRONG_ORDER' if any(sorted(x) == sorted(o) for x in ex) else 'NO_SET'


def exact_set_all(tk, res, rows, classify):
    """Post-result ticket evidence. The legacy single-order chain remains unchanged.
    Return a separate HOLD when the paid orders cannot support a classification.
    The observation applies to the ticket set only, never to the unobserved pool.
    """
    import itertools

    def hold(reason):
        return {"status": "HOLD", "reason": reason}

    def number(n):
        if type(n) is int and n > 0:
            return str(n)
        if type(n) is str and n.isascii() and n.isdigit() and not n.startswith("0"):
            return n
        return None

    if (
        not isinstance(rows, (list, tuple))
        or len(rows) < 3
        or any(not isinstance(x, dict) for x in rows)
    ):
        return hold("ROSTER")
    active = {number(x.get("no")) for x in rows}
    if None in active or len(active) != len(rows):
        return hold("ROSTER")

    def trip(seq):
        if not isinstance(seq, (list, tuple)) or len(seq) != 3:
            return None
        key = tuple(number(n) for n in seq)
        return key if len(set(key)) == 3 and set(key) <= active else None

    if not isinstance(tk, dict) or not isinstance(tk.get("exact"), (list, tuple)):
        return hold("TICKET_EVIDENCE")
    lines = [trip(item) for item in tk["exact"]]
    if None in lines or len(set(lines)) != len(lines):
        return hold("TICKET_EVIDENCE")
    if not lines:
        return {"status": "NO_EXACT_TICKETS", "best": None}
    if not isinstance(res, dict) or not isinstance(res.get("payouts"), dict):
        return hold("PAYOUTS")
    raw = res["payouts"].get("TRIFECTA")
    if not isinstance(raw, dict) or not raw:
        return hold("PAYOUTS")
    orders = set()
    for t, value in raw.items():
        path = trip(t.split("-")) if isinstance(t, str) else None
        if not path or path in orders or type(value) is not int or value <= 0:
            return hold("PAID_ORDER")
        orders.add(path)
    basis = res.get("order")
    display = trip(basis[:3]) if isinstance(basis, (list, tuple)) else None
    if display not in orders:
        return hold("ORDER_CONFLICT")
    # A tied group may extend beyond third. Require all observable permutations of its occupied slots.
    choices = [{o[j] for o in orders} for j in range(3)]
    if any(a & b and a != b for a, b in itertools.combinations(choices, 2)):
        return hold("TIE_CONFLICT")
    if choices[0] == choices[2] and choices[1] != choices[0]:
        return hold("TIE_CONFLICT")
    if any(len(h) != choices.count(h) for h in choices if h != choices[2]):
        return hold("TIE_CONFLICT")
    if len(orders) != sum(len(set(o)) == 3 for o in itertools.product(*choices)):
        return hold("TIE_INCOMPLETE")
    by = {"-".join(t): classify(lines, t) for t in sorted(orders)}
    classes = ("HIT", "SET_WRONG_ORDER", "NO_SET")
    counts = {s: sum(v == s for v in by.values()) for s in classes}
    best = next(s for s in classes if counts[s])
    return {
        "status": "CHECKED",
        "orders": len(by),
        "by_order": by,
        "counts": counts,
        "best": best,
        "any_hit": best == "HIT",
        "legacy_order": "-".join(display),
        "scope": "ISSUED_EXACT_ONLY",
    }


def half_below(points, known, below):
    """券の半数以上が、当たっても投資割れか。値の無い券があるときは、どう埋めても変わらない場合だけ True / False、
    ほかは None（#803：5点中4点だけ値があり2点が投資割れなら、実際は 2〜3点で、半数とは言い切れない）。"""
    if not points or not known:
        return None
    if below * 2 >= points:
        return True
    return False if (below + max(points - known, 0)) * 2 < points else None


def odds_after_post(od):
    """n505（Drive HQ3_LOCAL_CP057 l71、地方 combo_odds の読み替え）：保存した組合せオッズが発走以降に届いていないか。
    True＝どれかの券種の受信（新形式 audit[kind].received_at、旧形式は保存時刻 fetched_at）が発走以降、
    None＝時刻が読めない・時差なし・受信が要求より前、False＝すべて発走前。証拠のみ（本番の点数・券面に影響しない）。"""
    from datetime import datetime
    if not od:
        return False
    try:
        post = datetime.fromisoformat(od['post'])
        times = [datetime.fromisoformat(od['fetched_at'])]
        for a in (od.get('audit') or {}).values():
            if isinstance(a, dict) and a.get('received_at'):
                b = datetime.fromisoformat(a['received_at'])
                if a.get('requested_at') and b < datetime.fromisoformat(a['requested_at']):
                    return None
                times.append(b)
        if post.utcoffset() is None or any(t.utcoffset() is None for t in times):
            return None
        return any(t >= post for t in times)
    except (KeyError, TypeError, ValueError):
        return None


def check10_publish_lag(r, od, cutoff_min=5):
    """CHECK10から証拠用オッズの取得完了時刻まで。配信・push・Forward成立の証明には使わない。
    後者が締切以後なら、この版の直列経路は締切前に公開できない。
    旧形式の取得完了時刻だけを使った推定は区別し、現行形式の欠落は保留する。
    """
    from datetime import datetime, timedelta

    def stamp(s):
        t = datetime.fromisoformat(s)
        if t.utcoffset() is None:
            raise ValueError("timezone")
        return t

    if not isinstance(r, dict) or not isinstance(r.get('check10'), dict):
        return None
    c = r['check10']
    dec = c.get('decision')
    if not isinstance(dec, str) or not dec.strip():
        return None
    if dec.startswith('MISSED_WINDOW'):
        return {'status': 'CHECK10_MISSED'}
    if not dec.startswith('REVISION_2'):
        return {'status': 'NO_REVISION'} if dec.startswith(('KEEP', 'NO_REVISION')) else None
    try:
        post = stamp(r['post'])
        fin = stamp(c['finished_at'])
        if 'started_at' in c and stamp(c['started_at']) > fin:
            return None
        cut = post - timedelta(minutes=cutoff_min)
        base = {'margin_after_check10_s': round((cut - fin).total_seconds(), 3)}
        if od is None or od == {}:
            return {'status': 'REV2_NO_ODDS', **base}
        if not isinstance(od, dict) or ('post' in od and stamp(od['post']) != post):
            return None
        done = stamp(od['fetched_at'])
        if done < fin:
            return None
        if 'audit' not in od:
            last, basis = done, 'legacy_fetched_at'
        else:
            audit = od['audit']
            keys = ('sanrenfuku', 'sanrentan')
            if not isinstance(audit, dict) or set(audit) != set(keys):
                return None
            last = fin
            for kind in keys:
                item = audit[kind]
                if not isinstance(item, dict):
                    return None
                start, end = stamp(item['requested_at']), stamp(item['received_at'])
                if not last <= start <= end <= done:
                    return None
                last = end
            basis = 'both_receipts'
        return {'status': 'REV2_PUBLISH_BLOCKED' if done >= cut else 'REV2_IN_TIME', **base,
                'odds_wait_s': round((last - fin).total_seconds(), 3),
                'left_after_odds_s': round((cut - last).total_seconds(), 3),
                'left_after_fetch_s': round((cut - done).total_seconds(), 3),
                'basis': basis, 'publish_verified': False}
    except (KeyError, TypeError, ValueError, OverflowError):
        return None


def check10_publish_lag_summary(revs):
    """日次・累計の集計：状態ごとのレース数（CHECK10_MISSED は公開遅延と別の行）。"""
    from collections import Counter
    return dict(Counter(((x.get('check10_publish') or {}).get('status')) for x in revs if x.get('check10_publish')))


def odds_completeness(od, field):
    """組合せオッズの取得完全性（B5 n264）。三連複 C(n,3)・三連単 P(n,3) と保存件数を照合する。
    status: COMPLETE（全組あり）／NO_VOTE（一覧の行数は揃い、欠けは票数なし・発売前の行）／
    UNLISTED（HTML は完全・一覧の行は全部読めたが、一覧に載っていない組がある。12/19 1R・3R・4R の三連単 6・7・9組）／
    INCOMPLETE（行数不足・tbody 未閉・HTML 途中切れ、または欠けが組数の 5% 超）／UNVERIFIED（欠けはあるが
    取得時の行数記録が無い＝旧形式）。INCOMPLETE は投資割れ分析（LOW_PAYOUT_STRUCTURE）から外す。証拠のみ。"""
    import math
    if not od or not field or field < 3:
        return None
    out = {}
    kinds = (('sanrenfuku', math.comb(field, 3)), ('sanrentan', math.perm(field, 3)))
    if 'umatan' in od:                                        # 馬単を買った券面のときだけ取得している
        kinds += (('umatan', math.perm(field, 2)),)
    for kind, exp in kinds:
        got = len(od.get(kind) or {})
        a = (od.get('audit') or {}).get(kind)
        miss = max(exp - got, 0)
        # 12/19（司令部 P0）：HTML が完全でも、楽天の一覧に行が無い組がある（1R・3R・4R の三連単 6・7・9組）。
        # 以前は「一覧の行数＜組数」を取得の欠け（INCOMPLETE）にしていたが、取得の欠けは HTML の途中切れだけとし、
        # 行が無い組は UNLISTED として分ける（欠けが組数の 5% を超えるときは従来どおり INCOMPLETE）
        if a and (not a.get('tbody_found') or not a.get('tbody_closed') or a.get('html_closed') is False):
            st = 'INCOMPLETE'
        elif miss == 0:
            st = 'COMPLETE'
        elif miss > 0.05 * exp:
            st = 'INCOMPLETE'
        elif a and (a.get('rows') or 0) < exp:
            st = 'UNLISTED'     # HTML は完全で一覧の行は全部読めたが、楽天の一覧にその組の行が無い（票なし等。取得の欠けではない）
        elif a:
            st = 'NO_VOTE'      # 行はあるが票数なし（0.0）
        else:
            st = 'UNVERIFIED'
        out[kind] = {'expected': exp, 'got': got, 'missing': miss, 'status': st,
                     **({'rows': a.get('rows'), 'bytes': a.get('bytes'), 'sha256': (a.get('sha256') or '')[:16]} if a else {})}
    out['status'] = ('INCOMPLETE' if any(v['status'] == 'INCOMPLETE' for v in out.values())
                     else 'COMPLETE' if all(v['status'] == 'COMPLETE' for v in out.values()) else 'PARTIAL_OK')
    out['field'] = field
    return out


def odds_completeness_summary(revs):
    """odds_completeness の累計：保存があったR数、状態別のR数、券種別の欠け組数。"""
    xs = [x['odds_completeness'] for x in revs if x.get('odds_completeness')]
    if not xs:
        return None
    return {'races': len(xs), 'status': dict(Counter(x['status'] for x in xs)),
            'missing': {k: sum(x[k]['missing'] for x in xs) for k in ('sanrenfuku', 'sanrentan')},
            'kind_status': {k: dict(Counter(x[k]['status'] for x in xs)) for k in ('sanrenfuku', 'sanrentan')}}


def market_drift(changes, order, honmei=None):
    """直前見直しの2時点オッズ（check10 の変更台帳 changes の odds の before/after）から、オッズが下がった馬（売れた）・
    上がった馬（売れなかった）と3着内の対応を残す（中央 next_execution_prompt §P1-02「同一レース内2時点の市場」の読み替え。
    証拠のみ、閾値なし、本番の点数・印・券面には使わない）。"""
    if not changes or not isinstance(changes, dict) or not isinstance(changes.get('diffs'), list) or len(order) < 3:
        return None
    top3 = {str(n) for n in order[:3]}
    short, drift = [], []
    for d in changes['diffs']:
        if d.get('field') != 'odds':
            continue
        a, b = d.get('before'), d.get('after')
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)) or a <= 0 or a == b:
            continue
        (short if b < a else drift).append({'no': d.get('no'), 'before': a, 'after': b, 'ratio': round(b / a, 3)})
    hon = next((x for x in short + drift if str(x['no']) == str(honmei)), None) if honmei is not None else None
    return {'shortened': len(short), 'drifted': len(drift),
            'shortened_top3': sum(1 for x in short if str(x['no']) in top3),
            'drifted_top3': sum(1 for x in drift if str(x['no']) in top3),
            'winner_move': next(('short' if x in short else 'drift' for x in short + drift if str(x['no']) == str(order[0])), 'none'),
            'honmei_move': None if hon is None else ('short' if hon in short else 'drift'),
            'moves': sorted(short + drift, key=lambda x: x['ratio'])[:6], 'evidence_only': True}


def market_drift_summary(revs):
    """market_drift の集計：見直しで2時点オッズがあったR数、売れた馬・売れなかった馬それぞれの頭数と3着内数、勝ち馬の動き。"""
    xs = [x['market_drift'] for x in revs if x.get('market_drift')]
    if not xs:
        return None
    from collections import Counter
    out = {'races': len(xs)}
    for k in ('shortened', 'drifted', 'shortened_top3', 'drifted_top3'):
        out[k] = sum(x[k] for x in xs)
    out['winner_move'] = dict(Counter(x['winner_move'] for x in xs))
    out['honmei_move'] = dict(Counter(x['honmei_move'] or 'none' for x in xs))
    return out



# 個別レースの反省（Owner 2026-11-29 18:54「各レース1つずつやって個別競馬場の個別レースの精度を上げる。全レース1つずつ、永続的に」）
CLASS_RE = re.compile(r'(BG[123]|重賞|オープン|OP|[A-D][1-4]|[A-D]-\d+|新馬|未勝利|受賞|産地限定)')
AGE_RE = re.compile(r'(?<!\d)([2-4]歳)(?=\s|$)')   # 「23歳生誕」「95歳おめでとう」はレース名の一部なので数えない
PRIMARY_ORDER = ('P0', 'P1', 'P2')
P2_PRIMARY = ('P2:HIT_BUT_LOSS', 'P2:LOW_PAYOUT_STRUCTURE', 'P2:CROSS_PAIR_THIRD', 'P2:OUTSIDE_ROLE_RANK')


def race_condition(header, moisture_band, field):
    """レースの条件（クラス・世代・水分帯・頭数帯・時間帯）。同じ条件の過去の成績を積み上げるための鍵。"""
    h = header or {}
    name = h.get('race_name') or ''
    ms, a = CLASS_RE.findall(name), AGE_RE.search(name)
    cls = ms[-1] if ms else 'OTHER'                  # 格付けはレース名の最後に付く（「…記念 2歳 D-6」「…特別 A2混合」）
    if any(m in ('BG1', 'BG2', 'BG3', '重賞') for m in ms):
        cls = 'GRADED'                                # 「ばんえいオークス(BG1) 3歳 牝馬オープン定量」は重賞（11/29 反省会：オープンと数えていた）
    if cls in ('BG1', 'BG2', 'BG3', '重賞'):
        cls = 'GRADED'
    elif cls in ('OP',):
        cls = 'オープン'
    elif cls[0] in 'ABCD' and (cls[1:].isdigit() or cls[1:2] == '-'):
        cls = cls[0]                                  # A1/A2・2歳の A-1 → A（数字は細分）
    post = str(h.get('post') or '')
    hour = int(post[:2]) if post[:2].isdigit() else None
    return {'race_name': name, 'class': cls, 'age': a.group(1) if a else None,
            'moisture_band': moisture_band, 'field_band': ('<=7' if field <= 7 else '8-9' if field <= 9 else '10'),
            'slot': None if hour is None else ('EARLY' if hour < 16 else 'MID' if hour < 19 else 'LATE')}


PRIMARY_RECORD_ONLY = ('P0:CHECK10_MISSED', 'P0:DEAD_HEAT', 'P1:XDI_FINISHER')   # 断線の原因ではなく記録の印（一番の問題は他を先に見る）


def check10_issue(decision):
    """直前見直し（発走10分前）の実行の欠陥を P0 にする（記録だけ）。失敗（CHECK_FAILED）に加え、時間帯を逃した
    MISSED_WINDOW も数える（12/20 5R は警告 CHECK10_MISSED が出たのに反省カードは「P0: なし」だった）。
    逃した回は Rev1 が有効なままなので、着順の断線の原因とは限らない（PRIMARY_RECORD_ONLY）。"""
    d = str(decision or '')
    if 'CHECK_FAILED' in d:
        return [{'id': 'P0:CHECK10_FAILED', 'level': 'P0', 'what': d}]
    if d.startswith('MISSED_WINDOW'):
        return [{'id': 'P0:CHECK10_MISSED', 'level': 'P0', 'what': d}]
    return []


def primary_issue(P, pfs):
    """そのレースで一番重い問題を1つ選ぶ（全レースに必ず1つ付ける。問題が無ければ OK）。
    P0:DEAD_HEAT（同着の記録）と P1:XDI_FINISHER（水分ボンバー上位の馬が3着内）は実行の欠陥・断線の原因とは限らないので、
    他の P0/P1 を先に選び、それが無く不的中のレースだけ一番の問題にする（12/13 3・5・10R、12/14 3R、12/19 5・9・10R で
    的中したレースや別の断線があるレースの一番の問題になっていた）。記録だけの分類で、本番・券面・精算・昇格は不変。"""
    for lv in PRIMARY_ORDER[:2]:
        for p in P:
            if p['level'] == lv and p['id'] not in PRIMARY_RECORD_ONLY:
                return p['id']
    if not (pfs or 0) > 0:
        for pid in reversed(PRIMARY_RECORD_ONLY):
            if any(p['id'] == pid for p in P):
                return pid
    for pid in P2_PRIMARY:
        if any(p['id'] == pid for p in P):
            return pid
    return 'OK' if (pfs or 0) >= 100 else 'P2:TICKET_SELECTION'


def compression_md(rv):
    """反省カードの圧縮の記録（券種ごと：役割の全組合せ → 組み立て → 圧縮で外した数（規則）→ 買った数、着順の組の経路）。"""
    c, fu = rv.get('compression') or {}, rv.get('funnel') or {}
    if not c:
        return []
    L = ['', '## 圧縮の記録（証拠のみ）']
    for kind, name in (('trio', '三連複'), ('exact', '三連単')):
        x = c.get(kind) or {}
        rules = '・'.join(f"{k} {v}" for k, v in (x.get('removed_by_rule') or {}).items()) or 'なし'
        L.append(f"- {name}: 役割の全組合せ {x.get('universe')}／組み立て {x.get('formed')}／圧縮で外した {x.get('removed')}（{rules}）"
                 f"／買った {x.get('kept')}（全組合せのうち 買った {x.get('universe_kept')}・圧縮で外した {x.get('universe_removed')}"
                 f"・作られなかった {x.get('universe_not_formed')}）")
        if x.get('conditional_status') == 'RESELECTED':
            swap = x['reselection']
            L.append(f"- 圧縮後の再選定で役割内から外した {x['universe_reselected_out']} 組"
                     f"／役割外を含む入替は {len(swap['added'])} 組、うち圧縮から復帰 {len(swap['restored'])} 組")
        elif x.get('conditional_status') == 'HELD_INPUT':
            L.append('- 再選定は入力不成立で保留')
    if fu.get('path_trio'):
        L.append(f"- 着順の組の経路: 三連複 {fu.get('path_trio')}・三連単 {fu.get('path_exact')}")
    return L


def race_card_md(rv, recent=None):
    """1レースずつの反省カード（機械の部分）。夜間の反省会がこの下に考察と改善の行動を書く（R*.analysis.md）。
    recent＝recent_same_condition の結果（渡されたときだけ「同じ条件の直近の成績」を載せる）。"""
    f, c = rv['finishers'], rv.get('condition') or {}
    L = [f"# R{int(rv['key'])} {c.get('race_name', '')}", '',
         f"- 条件: クラス {c.get('class')}・世代 {c.get('age') or '-'}・水分帯 {c.get('moisture_band')}・頭数 {rv['field']}・時間帯 {c.get('slot')}",
         f"- 着順 {'-'.join(map(str, rv['order']))}／◎ {rv['honmei']}（{rv.get('honmei_pop')}番人気・{rv.get('honmei_finish') or '着外'}）",
         f"- 投資 {rv['stake']}円・払戻 {rv['return']}円・PFS {rv['pfs']}%／三連複 {'的中' if rv['trio_hit'] else '不的中'}・三連単 {'的中' if rv['exact_hit'] else '不的中'}",
         f"- 最初の断線 {rv['ffl']}・原因 {rv.get('cause') or '-'}・一番の問題 {rv.get('primary')}",
         '', '| 着 | 馬番 | 印 | 人気 | 勝順位 | 連順位 | 穴順位 | 役割内 | 三連複の券 | 三連単の券 |', '|---|---|---|---|---|---|---|---|---|---|']
    for k in ('1', '2', '3'):
        x = f[k]
        L.append(f"| {k} | {x['no']} | {x['mark'] or ''} | {x['pop']} | {x['win_rank']} | {x['place_rank']} | {x['hole_rank']} | "
                 f"{'○' if x['in_role'] else '×'} | {'○' if x.get('in_trio_tickets') else '×'} | {'○' if x.get('in_exact_tickets') else '×'} |")
    L += compression_md(rv)
    L += recent_condition_md(recent)
    L += ['', '## P0・P1・P2']
    for lv in PRIMARY_ORDER:
        ids = [p['id'] + '：' + p['what'] for p in rv['proposals'] if p['level'] == lv]
        L.append(f"- {lv}: " + ('／'.join(ids) if ids else 'なし'))
    sh = rv.get('shadow') or {}
    base = (sh.get('BASE') or {}).get('return') or 0
    better = sorted(((v.get('return') or 0) - base, k) for k, v in sh.items()
                    if k != 'BASE' and isinstance(v, dict) and (v.get('return') or 0) > base)
    worse = sum(1 for k, v in sh.items() if k != 'BASE' and isinstance(v, dict) and (v.get('return') or 0) < base)
    L.append('- 影の候補（本番より払戻が多かったもの）: ' + ('、'.join(f"{k}（+{d:,}円）" for d, k in reversed(better[-8:])) or 'なし')
             + f"／本番より少なかった候補 {worse}本")
    return '\n'.join(L) + '\n'


def _cell():
    return {'races': 0, 'winner_in_W': 0, 'second_in_P2': 0, 'third_in_P3': 0, 'trio_hit': 0, 'exact_hit': 0,
            'honmei_win': 0, 'stake': 0, 'return': 0}


def cohort(age, day):
    """レース名の年齢表記（2歳・3歳・4歳）と開催日から生年の世代（例 '2024年生'）。2027-01-02 反省会 ⑨：
    2歳の事前固定は年が替わると同じ世代が「3歳」になり、年齢の条件のままでは続けて数えられない。
    年齢表記は暦年で1月1日に一斉に上がるので、生年＝開催年−年齢。年齢か開催日が無ければ None。記録のみ（券面・指数は変えない）。"""
    m = re.match(r'([2-4])歳$', str(age or ''))
    y = re.match(r'(\d{4})-?\d{2}-?\d{2}$', str(day or ''))
    return f"{int(y.group(1)) - int(m.group(1))}年生" if m and y else None


def condition_ledger(revs):
    """個別の条件ごとの累計（クラス・世代・水分帯・頭数帯・時間帯、とクラス×水分帯）。"""
    out = {}
    for x in revs:
        c = x.get('condition')
        if not c:
            continue
        keys = [('class', c['class']), ('age', c.get('age') or '-'), ('moisture_band', c.get('moisture_band')),
                ('field_band', c.get('field_band')), ('slot', c.get('slot')), ('class×moisture', f"{c['class']}×{c.get('moisture_band')}")]
        if x.get('structure'):
            keys.append(('structure', x['structure']))          # レースの型（一強・二強・三強・混戦、intel.race_structure）
        co = cohort(c.get('age'), x.get('day'))
        if co:
            keys.append(('cohort', co))                         # 生年の世代（1月に 2歳→3歳 と表記が変わっても同じ世代を続けて数える、記録のみ）
        f = x['finishers']
        for dim, v in keys:
            d = out.setdefault(dim, {}).setdefault(str(v), _cell())
            d['races'] += 1
            d['winner_in_W'] += bool(f['1']['in_role'])
            d['second_in_P2'] += bool(f['2']['in_role'])
            d['third_in_P3'] += bool(f['3']['in_role'])
            d['trio_hit'] += bool(x['trio_hit'])
            d['exact_hit'] += bool(x['exact_hit'])
            d['honmei_win'] += x.get('honmei_finish') == 1
            d['stake'] += x['stake'] or 0
            d['return'] += x['return'] or 0
    for dim in out.values():
        for d in dim.values():
            d['pfs'] = round(100 * d['return'] / d['stake'], 1) if d['stake'] else None
    return out


def condition_ledger_md(led):
    nm = COND_NAMES
    L = ['## 個別条件の成績（R・勝ち馬∈W・2着∈P2・3着∈P3・三連複的中・三連単的中・◎1着・PFS）']
    for dim, cells in led.items():
        L.append(f"- {nm.get(dim, dim)}: " + '／'.join(
            f"{k} {d['races']}R・{d['winner_in_W']}・{d['second_in_P2']}・{d['third_in_P3']}・{d['trio_hit']}・{d['exact_hit']}・{d['honmei_win']}・{d['pfs']}%"
            for k, d in sorted(cells.items(), key=lambda kv: -kv[1]['races'])))
    return '\n'.join(L) + '\n'

COND_NAMES = {'class': 'クラス', 'age': '世代', 'moisture_band': '水分帯', 'field_band': '頭数', 'slot': '時間帯',
              'class×moisture': 'クラス×水分帯', 'structure': 'レースの型', 'cohort': '世代（生年）'}
STRUCT_NAMES = {'ONE': '一強', 'TWO': '二強', 'THREE': '三強', 'MIXED': '混戦'}
CARD_RECENT_N = 20          # 反省カードの「同じ条件の直近の成績」で数える直近のレース数
CARD_WEAK_PFS = 80.0        # その条件のこれまでの累計 PFS がこれ未満なら「弱い条件」としてカードに出す（記録のみ・券面は変えない）
CARD_WEAK_MIN_RACES = 5     # 累計がこの R 数に満たない条件は弱いと決めない
CARD_DIMS = ('class', 'age', 'moisture_band', 'field_band', 'structure', 'class×moisture')


def condition_values(x):
    """反省1件の条件の値（condition_ledger と同じ鍵）。世代なしは '-'。"""
    c = x.get('condition') or {}
    if not c:
        return {}
    v = {'class': c.get('class'), 'age': c.get('age') or '-', 'moisture_band': c.get('moisture_band'),
         'field_band': c.get('field_band'), 'class×moisture': f"{c.get('class')}×{c.get('moisture_band')}"}
    if x.get('structure'):
        v['structure'] = x['structure']
    return {k: str(val) for k, val in v.items() if val is not None}


def recent_same_condition(history, rv, n=CARD_RECENT_N):
    """(c) 弱い条件の「同じ条件の直近の成績」。history はそのレースより前の反省だけ（発走順・結果既知の過去のみ）。
    条件ごとに累計（そのレースより前の全部）と直近 n R の 勝ち馬∈W・2着∈P2・3着∈P3・三連複的中・PFS を出し、
    累計 PFS が CARD_WEAK_PFS 未満（CARD_WEAK_MIN_RACES R 以上）の条件だけを weak とする。券面・指数は変えない。"""
    cur = condition_values(rv)
    out = []
    for dim in CARD_DIMS:
        val = cur.get(dim)
        if val is None:
            continue
        same = [x for x in history if condition_values(x).get(dim) == val]
        if not same:
            continue
        def cell(xs):
            d = _cell()
            for x in xs:
                f = x.get('finishers') or {}
                d['races'] += 1
                d['winner_in_W'] += bool((f.get('1') or {}).get('in_role'))
                d['second_in_P2'] += bool((f.get('2') or {}).get('in_role'))
                d['third_in_P3'] += bool((f.get('3') or {}).get('in_role'))
                d['trio_hit'] += bool(x.get('trio_hit'))
                d['exact_hit'] += bool(x.get('exact_hit'))
                d['honmei_win'] += x.get('honmei_finish') == 1
                d['stake'] += x.get('stake') or 0
                d['return'] += x.get('return') or 0
            d['pfs'] = _pct(d['return'], d['stake']) if d['stake'] else None
            return d
        tot, rec = cell(same), cell(same[-n:])
        weak = tot['races'] >= CARD_WEAK_MIN_RACES and tot['pfs'] is not None and tot['pfs'] < CARD_WEAK_PFS
        out.append({'dim': dim, 'value': val, 'weak': weak, 'total': tot, 'recent': rec})
    return out


def recent_condition_md(items):
    if items is None:
        return []
    weak = [x for x in items if x['weak']]
    L = ['', f'## 同じ条件の直近の成績（弱い条件＝これまでの累計 PFS {CARD_WEAK_PFS:g}% 未満、このレースより前だけ）']
    if not weak:
        return L + ['- 弱い条件に該当なし']
    for x in weak:
        t, r = x['total'], x['recent']
        v = STRUCT_NAMES.get(x['value'], x['value']) if x['dim'] == 'structure' else x['value']
        L.append(f"- {COND_NAMES.get(x['dim'], x['dim'])} {v}：直近 {r['races']}R 勝ち馬∈W {r['winner_in_W']}・2着∈P2 {r['second_in_P2']}"
                 f"・3着∈P3 {r['third_in_P3']}・三連複 {r['trio_hit']}・PFS {r['pfs']}%（累計 {t['races']}R・PFS {t['pfs']}%）")
    return L


def history_reviews(root, before_day):
    """output_ban/ の日付フォルダのうち before_day より前の反省（R*.review.json）を発走順に。"""
    out = []
    root = Path(root)
    if not root.exists():
        return out
    for d in sorted(p for p in root.iterdir() if p.is_dir() and p.name < str(before_day)):
        if _held_inputs(d / 'review'):
            continue
        out += [backfill_condition(_j(f), d) for f in sorted((d / 'review').glob('R*.review.json'))]
    return [x for x in out if x]


def race_review(out, key, r):
    """レースの反省（Blue）に、KAG-BAN の結果後の Red（発走前の指摘が当たっていたか）を足す。"""
    rv = _race_review_core(out, key, r)
    if rv and rv.get('governance_pre'):
        try:
            import governance
            rv['governance'] = governance.post_result(rv['governance_pre'], rv)
        except Exception as e:                                    # 統治の集計は反省を止めない
            rv['governance'] = {'error': f'{type(e).__name__}:{str(e)[:80]}'}
    return rv


def _race_review_core(out, key, r):
    res = _j(out / f'R{key}.result.json')
    eff = '.rev2' if r.get('effective') == 'rev2' else ''
    rec = _j(out / f'R{key}{eff}.json')
    if not res or not rec:
        return None
    ev, tk = rec['evaluation'], rec['tickets']
    tables = res.get('payouts')
    for kind, name in RSP_KEYS:
        if tk.get(kind) and (not isinstance(tables, dict)
                            or not _valid_review_table(tables.get(name), kind)):
            raise ReviewInputHold('UNVERIFIED_' + name)
    rows = {str(x['no']): x for x in ev['rows']}
    w, s, t = (str(n) for n in res['order'][:3])
    marks = {str(k): v for k, v in (ev.get('marks') or {}).items()}

    def info(n, role):
        x = rows.get(n) or {}
        return {'no': int(n), 'mark': marks.get(n, ''), 'dcr': x.get('dcr'), 'pop': x.get('pop'), 'win_rank': x.get('win_rank'),
                'place_rank': x.get('place_rank'), 'hole_rank': x.get('hole_rank'), 'in_role': bool(x.get(role))}
    fin = {'1': info(w, 'role_w'), '2': info(s, 'role_p2'), '3': info(t, 'role_p3')}
    trio_ret = _ret(tk, tables, 'trio') if tk['trio'] else 0
    ex_ret = _ret(tk, tables, 'exact') if tk['exact'] else 0
    trio_st, ex_st = len(tk['trio']) * 100, len(tk['exact']) * 100
    import run as _run
    ffl = _run.first_failure(tk, res['order'])                  # recomputed (11/21 results carried a key-type bug)
    # 原因コード
    if r.get('state') == 'MISSED_DEADLINE':
        cause = 'C0'
    elif ffl == 'ROLE':
        # 情報不足（2歳・出走経験が少ない等で DCR<70）を能力不足と混同しない（11/21 ChatGPT反省 P1-2）
        wdcr = (rows.get(w) or {}).get('dcr')
        cause = 'C0-INFO' if (wdcr is not None and wdcr < 70) else ('C1' if (fin['1']['win_rank'] or 99) > 5 else 'C2')
    elif ffl in ('HEAD-P2-TERMINAL', 'PAIR-P3-TERMINAL'):
        cause = 'C3'
    elif ffl == 'EXACT' or (ffl == 'NONE' and (res['pfs'] or 0) < 100):
        cause = 'C4'
    else:
        cause = None
    P = []
    feeds = set(rec.get('feeds_present') or [])
    for f in ('kintaro', 'sbo', 'keibabook'):
        if f not in feeds:
            P.append({'id': f'P0:FEED_MISSING:{f}', 'level': 'P0', 'what': f'{f} が予想に入っていない'})
    if tk['formality'] != 'FORMAL':
        P.append({'id': 'P0:NOT_FORMAL', 'level': 'P0', 'what': f"区分 {tk['formality']}"})
    c10 = (r.get('check10') or {}).get('decision', '')
    P += check10_issue(c10)
    if not fin['1']['in_role']:
        P.append({'id': 'P1:ROLE_W_MISS', 'level': 'P1', 'what': '勝ち馬がW外', 'evidence': fin['1']})
    if not fin['2']['in_role']:
        P.append({'id': 'P1:ROLE_P2_MISS', 'level': 'P1', 'what': '2着馬がP2外', 'evidence': fin['2']})
    if not fin['3']['in_role']:
        P.append({'id': 'P1:ROLE_P3_MISS', 'level': 'P1', 'what': '3着馬がP3外', 'evidence': fin['3']})
    in_tk = {str(n) for c in tk['trio'] for n in c}
    for k, f in fin.items():
        if f['mark'] in ('穴', '注', '☆') and str(f['no']) not in in_tk:
            P.append({'id': 'P1:HOLE_NOT_LINKED', 'level': 'P1', 'what': f'{k}着の穴印馬が券面に無い', 'evidence': f})
    # P2: shadow measures (no money moved)
    near = {k: f[{'1': 'win_rank', '2': 'place_rank', '3': 'place_rank'}[k]] for k, f in fin.items() if not f['in_role']}
    P.append({'id': 'P2:COMPONENT_PFS', 'level': 'P2', 'what': '券種別の収支',
              'evidence': {'trio_stake': trio_st, 'trio_return': trio_ret, 'exact_stake': ex_st, 'exact_return': ex_ret}})
    if near:
        P.append({'id': 'P2:OUTSIDE_ROLE_RANK', 'level': 'P2', 'what': '役割外だった着順馬の順位', 'evidence': near})
    shadow = shadow_metrics(out, key, eff, res, rec)
    # 変換ファネル（FNB 第227条ほか）: 勝ち馬をWに → 1-2着の組 → 三連複 → 三連単 → 収支プラス
    w_, s_, t_ = res['order'][:3]
    funnel = {'winner_in_W': fin['1']['in_role'],
              'pair_in_tickets': any(len(x) == 3 and x[0] == w_ and x[1] == s_ for x in tk['exact'])
              or any({w_, s_} <= set(x) for x in tk['trio']),
              'trio_bought': trio_ret > 0, 'exact_bought': ex_ret > 0, 'profit': (res['return'] or 0) > (res['stake'] or 0)}
    funnel['pair_via'] = pair_via(tk, w_, s_)
    funnel['exacta_ticket_hit'] = funnel['pair_via'] == 'EXACTA' if tk.get('exacta') else None
    # 圧縮で消えた勝ち筋（Coverage Preservation の点検、証拠のみ）: 着順の組が役割の全組合せ（Universe）には
    # あったのに、30点への圧縮で券面から外れたか。役割の段階で無ければ圧縮の責任ではない。
    funnel.update(compression_loss(fin, (w_, s_, t_), tk))
    roles = {int(x['no']): {k for k, f in (('W', 'role_w'), ('P2', 'role_p2'), ('P3', 'role_p3')) if x.get(f)}
             for x in ev['rows']}
    funnel.update(drop_path(fin, (w_, s_, t_), tk, roles=roles))
    # 着順馬ごとの経路（Formal Post-Race Review 16〜18節の簡易版）: 役割 → 三連複に入ったか → 三連単に入ったか
    for k, f in fin.items():
        n_ = f['no']
        f['in_trio_tickets'] = any(n_ in x for x in tk['trio'])
        f['in_exact_tickets'] = any(n_ in x for x in tk['exact'])
        f['xdi'] = bool((rows.get(str(n_)) or {}).get('xdi'))
    # 一極集中（園田 第559-561条・exposure）: 最多出現馬の三連複占有率、その馬が3着外なら残る点数
    cnt = {}
    for x in tk['trio']:
        for n_ in x:
            cnt[n_] = cnt.get(n_, 0) + 1
    hub = max(cnt, key=cnt.get) if cnt else None
    hub_share = round(cnt[hub] / len(tk['trio']), 2) if hub else None
    exposure = {'hub': hub, 'hub_share': hub_share, 'extreme_hub': bool(hub_share and hub_share >= 0.9),
                'hub_failed': bool(hub and hub not in res['order'][:3])}
    exposure['winner_off_ticket'] = winner_off_ticket(tk, w_, res.get('stake'))
    exposure['axis_dependency'] = axis_dependency(tk, res['order'])
    cpt = cross_pair_third(tk['exact'], res['order'])
    exposure['cross_pair_third'] = bool(cpt and cpt['cross_pair_third'])
    if exposure['cross_pair_third']:
        P.append({'id': 'P2:CROSS_PAIR_THIRD', 'level': 'P2',
                  'what': '1-2着の並びは三連単で買ったが、3着馬は別の並びの3着にだけ入っていた', 'evidence': cpt})
    # 安すぎる買い目（FNB 第219条 Low-Payout Structure）: 発走前オッズで、当たっても投資額に届かない券の割合
    od = _j(out / f'R{key}.odds.json')
    low = None
    oc = odds_completeness(od, len(ev['rows']))
    oap = odds_after_post(od)
    if od and oap is not False:                         # n505: 発走以降に届いた（または時刻を確かめられない）値は発走前オッズに使わない
        low = {'excluded': 'ODDS_AFTER_POST' if oap else 'ODDS_TIME_UNVERIFIED', 'odds_at': od.get('fetched_at')}
    elif od and oc and oc['status'] == 'INCOMPLETE':     # B5 n264: 取得が欠けたオッズは投資割れ分析に使わない
        low = {'excluded': 'ODDS_INCOMPLETE', 'odds_at': od.get('fetched_at')}
    elif od:
        stake_all = tk['points'] * 100
        tri = [od.get('sanrenfuku', {}).get('-'.join(map(str, sorted(x)))) for x in tk['trio']]
        exa = [od.get('sanrentan', {}).get('-'.join(map(str, x))) for x in tk['exact']]
        uma = [od.get('umatan', {}).get('-'.join(map(str, x))) for x in tk.get('exacta') or []]
        known = [o for o in tri + exa + uma if o]
        low = {'tickets_with_odds': len(known), 'below_stake': sum(1 for o in known if o * 100 < stake_all),
               'trio_min': min([o for o in tri if o], default=None), 'exact_min': min([o for o in exa if o], default=None),
               'odds_at': od.get('fetched_at')}
        miss = tk['points'] - len(known)
        if miss > 0:                                          # #803: 値の無い券があるときは「券の半数」を言い切れる場合だけ数える
            low['missing_odds'] = miss
        low['half_below'] = half_below(tk['points'], len(known), low['below_stake'])
        if low['half_below']:
            P.append({'id': 'P2:LOW_PAYOUT_STRUCTURE', 'level': 'P2',
                      'what': '発走前オッズで券の半数以上が当たっても投資割れ', 'evidence': low})
    if (res['return'] or 0) > 0 and (res['return'] or 0) < (res['stake'] or 0):
        P.append({'id': 'P2:HIT_BUT_LOSS', 'level': 'P2', 'what': '的中したが投資割れ（点数の広さ・低配当）',
                  'evidence': {'stake': res['stake'], 'return': res['return'], 'points': tk['points']}})
    xdi_miss = [f for f in fin.values() if f['xdi']]
    if xdi_miss:
        P.append({'id': 'P1:XDI_FINISHER', 'level': 'P1', 'what': '水分ボンバー上位3頭なのに内部下位半分だった馬が3着内',
                  'evidence': xdi_miss})
    if all(f['in_role'] for f in fin.values()) and (funnel.get('compressed_out_trio') or funnel.get('compressed_out_exact')) \
            and not (trio_ret or ex_ret):
        P.append({'id': 'P1:COMPRESSION_LOSS', 'level': 'P1',
                  'what': compression_loss_what(funnel.get('path_trio'), funnel.get('path_exact')),
                  'evidence': {**{k: funnel.get(k) for k in ('compressed_out_trio', 'compressed_out_exact', 'path_trio', 'path_exact')},
                               'stage': compression_loss_stage(funnel.get('path_trio'), funnel.get('path_exact')),
                               'compression': tk.get('compression')}})   # どの規則で外したか（REMOVED:<規則>）と券面の圧縮の記録
    chain = failure_chain(ev['rows'], ev.get('marks'), tk, res['order'])
    orders = result_orders(res)
    dead_heat = None
    if len(orders) >= 2:
        dead_heat = {'orders': [list(o) for o in orders],
                     'ffl_by_order': {'-'.join(map(str, o)): _run.first_failure(tk, list(o)) for o in orders},
                     'chain_by_order': {'-'.join(map(str, o)): (failure_chain(ev['rows'], ev.get('marks'), tk, list(o)) or {}).get('first')
                                        for o in orders}}
        P.append({'id': 'P0:DEAD_HEAT', 'level': 'P0', 'what': '3着以内に同着：成立着順ごとに断線を記録', 'evidence': dead_heat})
    return {'key': key, 'order': res['order'][:3], 'shadow': shadow, 'chain': chain, 'dead_heat': dead_heat, 'funnel': funnel, 'exposure': exposure,
            'exact_set_all': exact_set_all(tk, res, ev['rows'], exact_set_path),
            'compression': tk.get('compression'),
            'random_same_points': random_same_points(tk, res['payouts'], len(ev['rows']) - len({str(h) for h in (res.get('non_starters') or [])} & set(rows))),
            'low_payout': low, 'odds_completeness': oc,
            'check10_publish': check10_publish_lag(r, od),
            'refund': res.get('refund'),
            'moisture_band': ev.get('moisture_band'), 'field': len(ev['rows']), 'pfs': res['pfs'], 'stake': res['stake'], 'return': res['return'],
            'ffl': ffl, 'cause': cause, 'formality': tk['formality'], 'revision': res.get('effective_revision'),
            'rev_audit': res.get('rev_audit'), 'paper': res.get('paper'), 'finishers': fin,
            'component_auc': component_auc(_full_rows(out, key, eff, ev['rows']), res['order']),
            'component_health': component_health(_full_rows(out, key, eff, ev['rows']), res['order']),
            'component_corr': component_corr(_full_rows(out, key, eff, ev['rows'])),
            'feeds_present': rec.get('feeds_present'),
            'structure': __import__('intel').race_structure(ev['rows']),
            'governance_pre': _j(out / f'R{key}{eff}.gov.json'),
            'honmei': ev.get('honmei'), 'honmei_pop': (rows.get(str(ev.get('honmei'))) or {}).get('pop'),
            'honmei_finish': next((i + 1 for i, n in enumerate(res['order'][:3])
                                                               if str(n) == str(ev.get('honmei'))), None),
            'trio_hit': trio_ret > 0, 'exact_hit': ex_ret > 0,
            'role_coverage': role_set_coverage(ev['rows'], res['order']), 'top2_gap': top2_gap(ev['rows']),
            'info_coverage': info_coverage(ev['rows']), 'role_counts': role_counts(ev['rows']),
            'flat_components': flat_components_full(out, key, eff, ev['rows']),
            'market_drift': market_drift((r.get('check10') or {}).get('changes'), res['order'], ev.get('honmei')),
            'components': {'trio': [trio_st, trio_ret], 'exact': [ex_st, ex_ret],
                           **({'exacta': [len(tk['exacta']) * 100, _ret(tk, res['payouts'], 'exacta')]} if tk.get('exacta') else {})},
            **({'exacta_hit': _ret(tk, res['payouts'], 'exacta') > 0} if tk.get('exacta') else {}),
            'proposals': P,
            'condition': race_condition(rec.get('header'), ev.get('moisture_band'), len(ev['rows'])),
            'role_receipt': role_receipt_audit(ev['rows'], tk),
            'primary': primary_issue(P, res['pfs'])}


def place_split_metrics(c, w, s, t):
    """2着・3着を別々に測る（司令部3 2026-12-16 P0-2、PRED-SECOND・Pair-local Third）。凍結した roles が無い古い記録は空。
    - second_in_p2 / third_in_p3：実2着∈P2・実3着∈P3、p2_size / p3_size：その集合の頭数、field：出走頭数
    - place_capture_excess：(2着∈P2 − |P2|/頭数) + (3着∈P3 − |P3|/頭数)（無作為に同じ頭数を選んだときの期待を引いた捕捉。
      頭数を増やすだけでは上がらない＝Coverage と Discrimination を分ける）
    - second_rank_cond：実1着を除いた2着の列での実2着の順位、third_rank_cond：実1・2着を除いた3着の列での実3着の順位"""
    roles = c.get('roles')
    if not roles or not c.get('second_order'):
        return {}
    n = len(c['second_order'])
    p2, p3 = set(roles.get('P2') or []), set(roles.get('P3') or [])
    so = [x for x in c['second_order'] if x != w]
    to = [x for x in c.get('third_order') or [] if x not in (w, s)]
    s2, t3 = s in p2, t in p3
    return {'second_in_p2': s2, 'third_in_p3': t3, 'p2_size': len(p2), 'p3_size': len(p3), 'field': n,
            'place_capture_excess': round((s2 - len(p2) / n) + (t3 - len(p3) / n), 4) if n else None,
            'second_rank_cond': so.index(s) + 1 if s in so else None,
            'third_rank_cond': to.index(t) + 1 if t in to else None}


def place_split_dead_heat(c, res):
    """3着以内に同着があるときは、成立した着順（result_orders）ごとに place_split_metrics を出して平均する
    （12/19 10R：2着同着 4-1-10・4-10-1。1つの着順だけで測ると、もう1頭の2着を3着として数えてしまう）。
    同着でなければ従来どおり。ばらつかない値（頭数）はそのまま、真偽は成立した着順での割合になる。"""
    orders = [list(o) for o in result_orders(res)] or [res['order'][:3]]
    ms = [place_split_metrics(c, *o[:3]) for o in orders]
    if len(ms) == 1 or not ms[0]:
        return ms[0]
    out = {}
    for k in ms[0]:
        vals = [m.get(k) for m in ms]
        if any(v is None for v in vals):
            out[k] = None
        else:
            out[k] = round(sum(float(v) for v in vals) / len(vals), 4)
    out['dead_heat_orders'] = len(orders)
    return out


def shadow_metrics(out, key, eff, res, rec):
    """Same yardsticks for BASE and every pre-registered challenger (challengers.PREREG)."""
    sh = _j(out / f'R{key}{eff}.shadow.json')
    if not sh:
        return None
    w, s, t = res['order'][:3]
    pay = res['payouts']
    m = {}
    base = sh['candidates'].get('BASE') or {}
    for cid, c in sh['candidates'].items():
        if 'error' in c:
            m[cid] = {'error': c['error']}
            continue
        wo, po = c['win_order'], c['place_order']
        tr = sum(pay.get('TRIO', {}).get('-'.join(map(str, x)), 0) for x in c['trio'])
        ex = sum(pay.get('TRIFECTA', {}).get('-'.join(map(str, x)), 0) for x in c['exact'])
        ea = sum(pay.get('EXACTA', {}).get('-'.join(map(str, x)), 0) for x in c.get('exacta') or [])
        m[cid] = {'winner_win_rank': wo.index(w) + 1 if w in wo else None,
                  'top3_in_place5': sum(1 for n in (w, s, t) if n in po[:5]),
                  'honmei_top3': c['honmei'] in (w, s, t),
                  'trio_hit': tr > 0, 'exact_hit': ex > 0,
                  **({'exacta_hit': ea > 0, 'by_kind': {'exacta': [len(c['exacta']) * 100, ea], 'trifecta': [len(c['exact']) * 100, ex],
                                                        'trio': [len(c['trio']) * 100, tr]}, 'single': c.get('single')}
                     if 'exacta' in c else {}),
                  **place_split_dead_heat(c, res),
                  'stake': c['points'] * 100, 'return': tr + ex + ea,
                  'config_sha': c.get('config_sha'), 'frozen_at': sh.get('frozen_at'),
                  'race_id': sh.get('race_id'), 'shadow_revision': sh.get('revision'),          # 司令部3 2026-12-10 対の Receipt（記録のみ）
                  'formula_sha': sh.get('formula_sha'), 'input_sha': sh.get('input_sha'),
                  'differs': bool(base) and (c['trio'] != base.get('trio') or c['exact'] != base.get('exact')
                                             or wo != base.get('win_order'))}
    return m


def shadow_table(revs):
    """Aggregate challenger metrics over races where both BASE and the candidate exist."""
    from statistics import mean
    agg = {}
    for x in revs:
        for cid, m in (x.get('shadow') or {}).items():
            if 'error' not in m:
                agg.setdefault(cid, []).append((m, x.get('moisture_band')))
    rows = []
    for cid, L in agg.items():
        ms = [m for m, _ in L]
        n = len(ms)
        st, rt = sum(m['stake'] for m in ms), sum(m['return'] for m in ms)
        top = max((m['return'] for m in ms), default=0)
        wr = [m['winner_win_rank'] for m in ms if m['winner_win_rank']]
        band = {}
        for m, b in L:
            band.setdefault(b, []).append(m['winner_win_rank'] or 9)
        rows.append({'id': cid, 'n': n, 'winner_rank_mean': round(mean(wr), 2) if wr else None,
                     'winner_top1': sum(1 for v in wr if v == 1), 'winner_top3': sum(1 for v in wr if v <= 3),
                     'top3_in_place5_mean': round(mean(m['top3_in_place5'] for m in ms), 2),
                     'honmei_top3': sum(m['honmei_top3'] for m in ms), 'trio_hit': sum(m['trio_hit'] for m in ms),
                     'exact_hit': sum(m['exact_hit'] for m in ms), 'stake': st, 'return': rt, 'pfs': _pct(rt, st),
                     'pfs_ex_top1': _pct(rt - top, st), 'winner_rank_by_band': {k: round(mean(v), 2) for k, v in band.items()}})
    return sorted(rows, key=lambda r: (r['id'] != 'BASE', r['id']))


def _shadow_md(rows, registered=None):
    """registered: challenger_registry.json の candidates（registry.py が後から登録した候補の内容・状態を表に出す）。"""
    import challengers
    C = dict(challengers.PREREG['candidates'])
    C.update({k: v for k, v in (registered or {}).items() if isinstance(v, dict)})
    L = ['| 候補 | 内容 | 状態 | R | 勝ち馬の評価順位(平均) | 1位 | 3位内 | 3着内馬の複順位5位内(平均) | ◎3着内 | 三連複 | 三連単 | PFS | 最高1本除く |',
         '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for r in rows:
        c = C.get(r['id'], {})
        L.append(f"| {r['id']} | {c.get('what', '')} | {c.get('status', '')} | {r['n']} | {r['winner_rank_mean']} | {r['winner_top1']} | "
                 f"{r['winner_top3']} | {r['top3_in_place5_mean']} | {r['honmei_top3']} | {r['trio_hit']} | {r['exact_hit']} | "
                 f"{r['pfs']} | {r['pfs_ex_top1']} |")
    return '\n'.join(L) + '\n'


def _pct(a, b):
    return round(100 * a / b, 1) if b else None


RSP_KEYS = (('trio', 'TRIO'), ('exact', 'TRIFECTA'), ('exacta', 'EXACTA'))


class ReviewInputHold(ValueError):
    """Review only. This cannot change settlement, issue status, or ticket counts."""


def _valid_review_table(table, kind):
    # Missing and explicitly empty tables cannot establish a zero payout.
    if not isinstance(table, dict) or not table:
        return False
    width = 2 if kind == 'exacta' else 3
    for key, amount in table.items():
        if type(amount) is not int or amount <= 0 or not isinstance(key, str):
            return False
        fields = key.split('-')
        if (len(fields) != width or len(set(fields)) != width
                or not all(re.fullmatch('[1-9][0-9]?', x) for x in fields)):
            return False
        if kind == 'trio' and fields != sorted(fields, key=int):
            return False
    return True


def _held_inputs(folder):
    status = folder / 'input_hold.json'
    if not status.exists():
        return False
    rec = _j(status)
    return not (isinstance(rec, dict) and rec.get('held') == {})


def _write_input_hold(folder, held):
    status = folder / 'input_hold.json'
    if held or status.exists():
        from tempfile import NamedTemporaryFile
        with NamedTemporaryFile('w', encoding='utf-8', dir=folder, delete=False) as f:
            json.dump({'held': held}, f, sort_keys=True)
        Path(f.name).replace(status)


def random_same_points(tk, payouts, field):
    """同じ点数を全組合せから無作為・非復元に選んだときの期待払戻（ヌルモデル、証拠のみ。本番の点数・券面に影響しない）。
    出典：Drive HQ3_BAN_CP064（生成候補から同数を一様に抜く対照：三連単 平均7.66件・92.73%）・HQ3_LOCAL_CP099
    （全合法券からの同数抽出 49.73%）、地方版 robustness.random_same_points の読み替え。券種ごとに
    点数／全組合せ数 × その券種の払戻合計（同着で払戻組が複数なら全組を足す）。field＝取消・除外を除いた出走頭数。
    返還（凍結後の取消）は控除しない概算。払戻表に券種が無ければ expected_payout は None。"""
    n = int(field or 0)
    if n < 3 or not isinstance(payouts, dict):
        return None
    combos = {'trio': n * (n - 1) * (n - 2) // 6, 'exact': n * (n - 1) * (n - 2), 'exacta': n * (n - 1)}
    exp, act, stake, ok, by = 0.0, 0, 0, True, {}
    for kind, key in RSP_KEYS:
        pts = len(tk.get(kind) or [])
        if not pts:
            continue
        stake += pts * 100
        P = payouts.get(key)
        if not _valid_review_table(P, kind):
            ok = False
            by[kind] = {'points': pts, 'combos': combos[kind], 'expected': None, 'actual': None}
            continue
        a = _ret(tk, payouts, kind)
        act += a
        tot = sum(P.values())
        e = min(pts, combos[kind]) / combos[kind] * tot
        exp += e
        by[kind] = {'points': pts, 'combos': combos[kind], 'expected': round(e, 1), 'actual': a}
    if not by:
        return None
    return {'field': n, 'stake': stake, 'actual_payout': act if ok else None, 'expected_payout': round(exp) if ok else None, 'by_kind': by}


def random_same_points_summary(revs):
    """random_same_points の累計（期待払戻が計算できたレースだけで、実際の PFS と無作為の期待 PFS を並べる）。"""
    xs = [x['random_same_points'] for x in revs if (x.get('random_same_points') or {}).get('expected_payout') is not None]
    if not xs:
        return None
    S = sum(x['stake'] for x in xs)
    E = sum(x['expected_payout'] for x in xs)
    A = sum(x['actual_payout'] for x in xs)
    return {'races': len(xs), 'stake': S, 'expected_payout': E, 'actual_payout': A,
            'expected_pfs': _pct(E, S), 'actual_pfs': _pct(A, S),
            'races_missing': sum(1 for x in revs if x.get('random_same_points') and x['random_same_points'].get('expected_payout') is None)}


def payout_robustness(revs, k=3):
    """上位払戻 1..k レースを除いた PFS・最長連敗・収支プラスの R 数（証拠のみ、本番の点数・券面に影響しない）。
    出典：Drive 園田 v2.6-SON 改定要約（単一レース依存）・地方版 forward.robustness の読み替え（帯広1場）。"""
    bought = [x for x in revs if (x.get('stake') or 0) > 0]
    if not bought:
        return None
    order = sorted(range(len(bought)), key=lambda i: bought[i]['return'], reverse=True)
    S = sum(x['stake'] for x in bought)
    B = sum(x['return'] for x in bought)
    out = {'races': len(bought), 'profit_races': sum(1 for x in bought if x['return'] > x['stake'])}
    for n in range(1, k + 1):
        drop = order[:n]
        s_ = S - sum(bought[i]['stake'] for i in drop)
        b_ = B - sum(bought[i]['return'] for i in drop)
        out[f'pfs_without_top{n}'] = _pct(b_, s_) if len(bought) > n else None
        # 払戻だけ除き投資はそのまま（HQ3 BAN CP052：33.9% が2つの定義の両方に丸めで一致し、どちらか書かれていなかった）
        out[f'pfs_without_top{n}_payout_only'] = _pct(b_, S) if len(bought) > n else None
    run = best = 0
    for x in bought:
        run = run + 1 if x['return'] == 0 else 0
        best = max(best, run)
    out['longest_losing_streak'] = best
    return out


def by_moisture_band(revs):
    """水分帯（engine.moisture_band）ごとの本番の成績：R数・◎1着・◎3着内・勝ち馬∈W・投資・払戻・PFS（証拠のみ、閾値なし）。
    出典：Drive YouTube（q-1052 同水分帯・別水分帯の実績の分離）の読み替え。単日・少数Rでは数値を変えない（R30/R100＋Owner承認）。"""
    out = {}
    for x in revs:
        b = x.get('moisture_band') or 'UNKNOWN'
        d = out.setdefault(b, {'races': 0, 'honmei_win': 0, 'honmei_top3': 0, 'winner_in_W': 0, 'stake': 0, 'return': 0})
        d['races'] += 1
        d['honmei_win'] += int(x.get('honmei_finish') == 1)
        d['honmei_top3'] += int(bool(x.get('honmei_finish')))
        d['winner_in_W'] += int(bool(((x.get('finishers') or {}).get('1') or {}).get('in_role')))
        d['stake'] += x.get('stake') or 0
        d['return'] += x.get('return') or 0
    for d in out.values():
        d['pfs'] = _pct(d['return'], d['stake'])
    return out or None


POP_BANDS = (('1', 1, 1), ('2-3', 2, 3), ('4-6', 4, 6), ('7+', 7, 99))


def by_honmei_pop_band(revs):
    """◎の人気帯（1番人気・2-3・4-6・7番人気以下）ごとの本番の成績：R数・◎1着・◎3着内・投資・払戻・PFS（証拠のみ、閾値なし）。
    出典：Drive「馬券購入法」（q424 単勝オッズ帯別の回収率）と亀谷「スマート出馬表」（q425 人気で調整して比べる）の読み替え。
    ばんえいは人気帯で本命を選び直さない（本番の点数・印・券面には使わない）。"""
    out = {}
    for x in revs:
        try:
            pop = int(x.get('honmei_pop'))
        except (TypeError, ValueError):
            pop = None
        b = next((n for n, lo, hi in POP_BANDS if pop is not None and lo <= pop <= hi), 'UNKNOWN')
        d = out.setdefault(b, {'races': 0, 'honmei_win': 0, 'honmei_top3': 0, 'stake': 0, 'return': 0})
        d['races'] += 1
        d['honmei_win'] += int(x.get('honmei_finish') == 1)
        d['honmei_top3'] += int(bool(x.get('honmei_finish')))
        d['stake'] += x.get('stake') or 0
        d['return'] += x.get('return') or 0
    for d in out.values():
        d['pfs'] = _pct(d['return'], d['stake'])
    return out or None


def info_coverage(rows):
    """レースの情報充足（各馬の DCR の平均・最小、TPI が欠けて中立で埋めた頭数）。証拠のみ。
    出典：Drive「JRA Complete Audit Brief」（q448 Base13 構成充足 61.90%、欠測を中立で埋めた値を能力と読まない）の読み替え。"""
    d = [x['dcr'] for x in (rows or []) if x.get('dcr') is not None]
    if not rows:
        return None
    return {'dcr_mean': round(sum(d) / len(d), 1) if d else None, 'dcr_min': min(d) if d else None,
            'tpi_unknown': sum(1 for x in rows if x.get('tpi') is None), 'field': len(rows)}


DCR_BANDS = (('<70', 0, 70), ('70-84', 70, 85), ('85+', 85, 101))


def by_info_coverage(revs):
    """情報充足帯（レースの DCR 平均 <70・70-84・85+）ごとの本番の成績：R・◎1着・◎3着内・勝ち馬∈W・PFS（証拠のみ、閾値なし）。
    情報が薄いレースの成績を能力評価の失敗と混同しないための物差し。本番の点数・印・券面・見送りには使わない。"""
    out = {}
    for x in revs:
        m = (x.get('info_coverage') or {}).get('dcr_mean')
        b = next((n for n, lo, hi in DCR_BANDS if m is not None and lo <= m < hi), 'UNKNOWN')
        d = out.setdefault(b, {'races': 0, 'honmei_win': 0, 'honmei_top3': 0, 'winner_in_W': 0, 'tpi_unknown': 0,
                               'stake': 0, 'return': 0})
        d['races'] += 1
        d['honmei_win'] += int(x.get('honmei_finish') == 1)
        d['honmei_top3'] += int(bool(x.get('honmei_finish')))
        d['winner_in_W'] += int(bool(((x.get('finishers') or {}).get('1') or {}).get('in_role')))
        d['tpi_unknown'] += (x.get('info_coverage') or {}).get('tpi_unknown') or 0
        d['stake'] += x.get('stake') or 0
        d['return'] += x.get('return') or 0
    for d in out.values():
        d['pfs'] = _pct(d['return'], d['stake'])
    return out or None


FLAT_KEYS = ('idx', 'bsi', 'isv', 'lis', 'bta', 'mpa', 'brs', 'wda', 'front_bonus', 'jbr', 'adf', 'bwl', 'cci', 'cpu',
             'tpi', 'dcr')


def flat_components(rows, keys=FLAT_KEYS):
    """レース内で全頭が同じ値（分散ゼロ）の指数の成分を挙げる。そのレースでは識別力ゼロなのに指数の1枠として
    並んでいる成分を見えるようにする（証拠のみ、点数・印・券面には使わない）。
    出典：Drive「JRA_20261101 11R」（q516：全18頭で TRI=53.92・VMI=50.00 と同値、中立値の定数化を検出する仕組みが無い）の読み替え。
    値が None の馬は除いて比べ、値のある馬が3頭未満の成分は判定しない（UNJUDGED）。"""
    if not rows:
        return None
    flat, unjudged = [], []
    for k in keys:
        v = [x.get(k) for x in rows if isinstance(x.get(k), (int, float)) and not isinstance(x.get(k), bool)]
        if len(v) < 3:
            unjudged.append(k)
        elif max(v) - min(v) < 1e-9:
            flat.append(k)
    return {'flat': flat, 'unjudged': unjudged, 'field': len(rows)}


# KCP-BAN CAL-01（ChatGPT 11/26 KRS 較正計画の読み替え）: ばんえい v4.0 に KRS は無いので、較正の対象は
# 指数の成分そのもの。成分ごとに「実際の1〜3着馬が、そのレースで他の馬より高い値だったか」を AUC で測る
# （0.5＝識別なし、1.0＝完全）。isv は小さいほど安定なので向きを逆にする。証拠のみ・閾値なし・点数は変えない。
COMPONENT_KEYS = ('idx', 'bsi', 'isv', 'lis', 'bta', 'mpa', 'brs', 'wda', 'front_bonus', 'jbr', 'adf', 'bwl', 'cci',
                  'cpu', 'tpi', 'win_score', 'place_score', 'dcr', 'pop')
LOWER_IS_BETTER = {'isv', 'pop'}          # pop＝市場（人気）。指数の各成分と同じ物差しで並べる参考の基準線


def flat_components_full(out, key, eff, rows):
    """flat_components を AUC・健康診断と同じ行（非公開キャッシュの BSI・指数・ISV を含む行）で判定する。
    公開の行だけで判定すると idx・bsi・isv が毎回「未判定」と出て、欠損と誤読される（ChatGPT 11/28 帯広反省 P0-5 の指摘。
    同じ日の AUC では bsi・isv が12Rで計算できていた）。記録に残るのは成分名だけで、生の値は出ない。証拠のみ。"""
    return flat_components(_full_rows(out, key, eff, rows))


def _full_rows(out, key, eff, rows):
    """Mac の非公開キャッシュ（run.predict が書く R*.full.json）に BSI・指数・ISV があれば、その行で置き換える。
    公開の記録には集計した AUC だけが残り、生の値は出ない。"""
    import os
    cache = Path(os.environ.get('KM_BAN_CACHE', out.parent / '.cache')) / out.name / f'R{key}{eff}.full.json'
    try:
        return json.loads(cache.read_text())['evaluation']['rows']
    except Exception:
        return rows


def _auc(pos, neg):
    if not pos or not neg:
        return None
    w = sum(1.0 if a > b else 0.5 if a == b else 0.0 for a in pos for b in neg)
    return w / (len(pos) * len(neg))


def component_auc(rows, order, keys=COMPONENT_KEYS):
    """1レース分：成分ごとの AUC（3着内 対 4着以下、1着 対 その他）。値のある馬が4頭未満・全頭同値の成分は None。"""
    top3, win = {str(n) for n in order[:3]}, str(order[0]) if order else None
    out = {}
    for k in keys:
        v = {str(x['no']): x.get(k) for x in rows
             if isinstance(x.get(k), (int, float)) and not isinstance(x.get(k), bool)}
        if len(v) < 4 or max(v.values()) - min(v.values()) < 1e-9:
            out[k] = None
            continue
        sg = -1 if k in LOWER_IS_BETTER else 1
        val = {n: sg * x for n, x in v.items()}
        out[k] = {'top3': _auc([x for n, x in val.items() if n in top3], [x for n, x in val.items() if n not in top3]),
                  'win': _auc([x for n, x in val.items() if n == win], [x for n, x in val.items() if n != win])}
    return out


def component_auc_summary(revs):
    """成分ごとの平均 AUC と判定したレース数（KCP-BAN Baseline Error Report の CAL-01 部分）。"""
    acc = {}
    for x in revs:
        for k, d in (x.get('component_auc') or {}).items():
            if not d:
                continue
            a = acc.setdefault(k, {'n': 0, 'top3': 0.0, 'win': 0.0, 'n_win': 0})
            if d.get('top3') is not None:
                a['n'] += 1
                a['top3'] += d['top3']
            if d.get('win') is not None:
                a['n_win'] += 1
                a['win'] += d['win']
    return {k: {'races': a['n'], 'auc_top3': round(a['top3'] / a['n'], 3) if a['n'] else None,
                'auc_win': round(a['win'] / a['n_win'], 3) if a['n_win'] else None}
            for k, a in sorted(acc.items())} or None


# KIEP-BAN（Owner 2026-11-26 21:43「KIEP を永続的に実施」）: 成分の健康診断を AUC 以外にも広げる。
# 単調性（レース内で上位・中位・下位の3群に分けた3着内率）、欠損率（値の無い馬の割合）、重複（成分どうしの
# レース内順位相関）、情報源の取得率。どれも証拠のみ・閾値なし。外す候補の自動登録は registry.KCP が行う。
REDUNDANCY_KEYS = ('bsi', 'bta', 'mpa', 'brs', 'wda', 'front_bonus', 'jbr', 'cci', 'bwl', 'pop')


def _ranks(vals):
    order = sorted(vals, key=lambda kv: kv[1])
    out, i = {}, 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and order[j + 1][1] == order[i][1]:
            j += 1
        for k in range(i, j + 1):
            out[order[k][0]] = (i + j) / 2.0 + 1
        i = j + 1
    return out


def component_health(rows, order, keys=COMPONENT_KEYS):
    """1レース分：成分ごとの 欠損数・頭数と、上位/中位/下位の3群それぞれの 3着内の頭数・頭数。"""
    top3 = {str(n) for n in order[:3]}
    out = {}
    for k in keys:
        v = [(str(x['no']), x.get(k)) for x in rows]
        have = [(n, (-1 if k in LOWER_IS_BETTER else 1) * x) for n, x in v
                if isinstance(x, (int, float)) and not isinstance(x, bool)]
        d = {'field': len(v), 'missing': len(v) - len(have)}
        if len(have) >= 6 and max(x for _, x in have) - min(x for _, x in have) > 1e-9:
            r = _ranks(have)                                # 1 = 最小、len = 最大
            n = len(have)
            for g, lo, hi in (('high', 2 * n / 3, n + 1), ('mid', n / 3, 2 * n / 3), ('low', 0, n / 3)):
                mem = [h for h, rk in r.items() if lo < rk <= hi] if g != 'low' else [h for h, rk in r.items() if rk <= hi]
                d[g] = [sum(1 for h in mem if h in top3), len(mem)]
        out[k] = d
    return out


def component_corr(rows, keys=REDUNDANCY_KEYS):
    """1レース分：成分どうしのレース内順位相関（Spearman）。値のある馬が5頭未満・全頭同値の組は None。"""
    vals = {k: [(str(x['no']), (-1 if k in LOWER_IS_BETTER else 1) * x[k]) for x in rows
                if isinstance(x.get(k), (int, float)) and not isinstance(x.get(k), bool)] for k in keys}
    out = {}
    for i, a in enumerate(keys):
        for b in keys[i + 1:]:
            ra, rb = dict(vals[a]), dict(vals[b])
            common = sorted(set(ra) & set(rb))
            if len(common) < 5:
                continue
            xa, xb = _ranks([(n, ra[n]) for n in common]), _ranks([(n, rb[n]) for n in common])
            ma, mb = sum(xa.values()) / len(common), sum(xb.values()) / len(common)
            va = sum((xa[n] - ma) ** 2 for n in common)
            vb = sum((xb[n] - mb) ** 2 for n in common)
            if va < 1e-9 or vb < 1e-9:
                continue
            out[f'{a}~{b}'] = round(sum((xa[n] - ma) * (xb[n] - mb) for n in common) / (va * vb) ** 0.5, 3)
    return out


def kiep_summary(revs):
    """KIEP-BAN の期間集計：成分の単調性・欠損率、重複（平均順位相関が |0.6| 以上の組）、情報源の取得率。"""
    health, corr, feeds, n = {}, {}, {}, 0
    for x in revs:
        n += 1
        for f in x.get('feeds_present') or []:
            feeds[f] = feeds.get(f, 0) + 1
        for k, d in (x.get('component_health') or {}).items():
            h = health.setdefault(k, {'field': 0, 'missing': 0, 'high': [0, 0], 'mid': [0, 0], 'low': [0, 0], 'races': 0,
                                      'unmeasured_races': 0})
            if d['field'] and d['missing'] == d['field']:      # 全頭に値が無い＝そのレースは計測していない（11/24以前の BSI・ISV など）
                h['unmeasured_races'] += 1                  # 欠損率には入れず、未計測のレース数として別に数える（ChatGPT 12/01「欠損率48.2%」）
                continue
            h['field'] += d['field']
            h['missing'] += d['missing']
            if 'high' in d:
                h['races'] += 1
                for g in ('high', 'mid', 'low'):
                    h[g][0] += d[g][0]
                    h[g][1] += d[g][1]
        for pair, r in (x.get('component_corr') or {}).items():
            c = corr.setdefault(pair, [0.0, 0])
            c[0] += r
            c[1] += 1
    comp = {}
    for k, h in health.items():
        comp[k] = {'missing_rate': round(h['missing'] / h['field'], 3) if h['field'] else None, 'races': h['races'],
                   'unmeasured_races': h['unmeasured_races'],
                   **{f'top3_rate_{g}': round(h[g][0] / h[g][1], 3) if h[g][1] else None for g in ('high', 'mid', 'low')}}
        hi, mi, lo = (comp[k][f'top3_rate_{g}'] for g in ('high', 'mid', 'low'))
        comp[k]['monotonic'] = None if None in (hi, mi, lo) else bool(hi >= mi >= lo)
    red = {p: round(c[0] / c[1], 3) for p, c in corr.items() if c[1] >= 5}
    return {'races': n, 'components': comp, 'redundant_pairs': {p: r for p, r in sorted(red.items(), key=lambda kv: -abs(kv[1]))
                                                              if abs(r) >= 0.6},
            'mean_rank_corr': red, 'feed_rate': {f: round(c / n, 3) for f, c in sorted(feeds.items())} if n else {}}


def flat_components_summary(revs):
    """成分ごとに、全頭同値だったレース数・値が3頭未満で判定しなかったレース数・判定したレース数（証拠のみ）。"""
    out = {}
    for x in revs:
        fc = x.get('flat_components')
        if not fc:
            continue
        for k in FLAT_KEYS:
            d = out.setdefault(k, {'flat': 0, 'unjudged': 0, 'judged': 0})
            if k in fc.get('unjudged', []):
                d['unjudged'] += 1
            else:
                d['judged'] += 1
                d['flat'] += int(k in fc.get('flat', []))
    out = {k: d for k, d in out.items() if d['flat'] or d['unjudged']}
    return out or None


def role_counts(rows):
    """役割ごとの頭数（W・P2・P3）。証拠のみ。"""
    if not rows:
        return None
    return {k: sum(1 for x in rows if x.get(f'role_{k.lower()}')) for k in ('W', 'P2', 'P3')}


def by_w_count(revs):
    """W の頭数（1・2・3・4頭以上）ごとの本番の成績：R・勝ち馬∈W・2着∈P2・投資・払戻・PFS（証拠のみ、閾値なし）。
    出典：Drive「JRA_20261101_改修結果監査」（q489 W単独24R は W捕捉4・払戻0円、W複数9R は W捕捉5）と
    「改修プロンプト（1101結果反映）」（q481 単独W Shadow）の読み替え。W の頭数の決め方・券面は変えない。"""
    out = {}
    for x in revs:
        n = (x.get('role_counts') or {}).get('W')
        b = 'UNKNOWN' if n is None else '4+' if n >= 4 else str(n)
        d = out.setdefault(b, {'races': 0, 'winner_in_W': 0, 'second_in_P2': 0, 'stake': 0, 'return': 0})
        f = x.get('finishers') or {}
        d['races'] += 1
        d['winner_in_W'] += int(bool((f.get('1') or {}).get('in_role')))
        d['second_in_P2'] += int(bool((f.get('2') or {}).get('in_role')))
        d['stake'] += x.get('stake') or 0
        d['return'] += x.get('return') or 0
    for d in out.values():
        d['pfs'] = _pct(d['return'], d['stake'])
    return out or None



def by_gap_wcount(revs):
    """確信度（上位2頭の得点差 top2_gap、期間の中央値で上下）× W の頭数（1頭／2頭以上）の交差表：
    R・勝ち馬∈W・投資・払戻・PFS（証拠のみ、閾値なし）。
    出典：Drive「KeibaMetrics_JRA_20261031_Live_Status (5)」（q503 ASI>=75 の堅判定 18R は2的中、ASI<75 の 15R は7的中、
    事後分割の仮説）の読み替え。「堅いと判定したレースほど単独 W で外す」かを見るだけで、W の頭数・券面は変えない。"""
    g = sorted(x['top2_gap'] for x in revs if x.get('top2_gap') is not None)
    if not g:
        return None
    med = g[len(g) // 2]
    out = {}
    for x in revs:
        gap, n = x.get('top2_gap'), (x.get('role_counts') or {}).get('W')
        if gap is None or not n:
            continue
        b = ('HIGH' if gap >= med else 'LOW') + ':' + ('W1' if n == 1 else 'W2+')
        d = out.setdefault(b, {'races': 0, 'winner_in_W': 0, 'stake': 0, 'return': 0})
        d['races'] += 1
        d['winner_in_W'] += int(bool(((x.get('finishers') or {}).get('1') or {}).get('in_role')))
        d['stake'] += x.get('stake') or 0
        d['return'] += x.get('return') or 0
    for d in out.values():
        d['pfs'] = _pct(d['return'], d['stake'])
    return {'median': med, 'cells': out} if out else None


def rank_discrimination(revs):
    """実1〜3着馬の指数順位（win_rank・place_rank・hole_rank）の分布：着順ごとに 平均順位・1位・3位以内・5位以内の数
    （Mapping Discrimination、証拠のみ・閾値なし）。出典：Drive「Formal Post-Race Review（Prediction Utility）」§5
    （q491、実1〜3着馬の各指数順位で識別力を測る）の読み替え。指数・役割・券面は変えない。"""
    out = {}
    for x in revs:
        for pos, f in (x.get('finishers') or {}).items():
            for idx in ('win_rank', 'place_rank', 'hole_rank'):
                v = (f or {}).get(idx)
                if not v:
                    continue
                d = out.setdefault(pos, {}).setdefault(idx, {'n': 0, 'sum': 0, 'top1': 0, 'top3': 0, 'top5': 0})
                d['n'] += 1
                d['sum'] += v
                d['top1'] += int(v == 1)
                d['top3'] += int(v <= 3)
                d['top5'] += int(v <= 5)
    for byidx in out.values():
        for d in byidx.values():
            d['mean'] = round(d.pop('sum') / d['n'], 2)
    return out or None


def axis_dependency_summary(revs):
    """axis_dependency の集計：軸の頭数別に R数・軸依存の券の平均割合・全損R（片軸以上が3着外）・全損点数・二頭とも3着外のR。"""
    out = {}
    for x in revs:
        a = (x.get('exposure') or {}).get('axis_dependency')
        if not a:
            continue
        d = out.setdefault(str(a['n_axis']), {'races': 0, 'share_sum': 0.0, 'all_axis_top3': 0, 'wipeout': 0,
                                              'wipeout_points': 0, 'co_failure': 0})
        d['races'] += 1
        d['share_sum'] += a['axis_share']
        d['all_axis_top3'] += int(a['all_axis_top3'])
        d['wipeout'] += int(a['axis_wipeout'])
        d['wipeout_points'] += a['wipeout_points']
        d['co_failure'] += int(a['co_failure'])
    for d in out.values():
        d['axis_share_mean'] = round(d.pop('share_sum') / d['races'], 2)
    return out or None


def summarize(revs, missed):
    S = sum(x['stake'] for x in revs)
    B = sum(x['return'] for x in revs)
    tr = [sum(x['components']['trio'][i] for x in revs) for i in (0, 1)]
    ex = [sum(x['components']['exact'][i] for x in revs) for i in (0, 1)]
    from collections import Counter
    ffl = Counter(x['ffl'] for x in revs)
    cause = Counter(x['cause'] for x in revs if x['cause'])
    p = Counter(pp['id'].split(':')[0] + ':' + pp['id'].split(':')[1] for x in revs for pp in x['proposals']
                if pp['level'] in ('P0', 'P1'))
    if missed:
        p['P0:MISSED_DEADLINE'] = missed                        # 予想を出せなかったレース（停止・遅延）
    top = sorted((x['return'] for x in revs), reverse=True)
    rev2 = [x for x in revs if x.get('rev_audit')]
    a = {k: sum(x['rev_audit'][k] for x in rev2) for k in ('rev1_stake', 'rev1_return', 'rev2_stake', 'rev2_return')} if rev2 else None
    return {'races': len(revs), 'missed': missed, 'stake': S, 'return': B, 'pfs': _pct(B, S),
            'pfs_without_top1': _pct(B - (top[0] if top else 0), S - (next((x['stake'] for x in revs if x['return'] == top[0]), 0) if top else 0)),
            'trio_hit': sum(x['trio_hit'] for x in revs), 'exact_hit': sum(x['exact_hit'] for x in revs),
            'trio_pfs': _pct(tr[1], tr[0]), 'exact_pfs': _pct(ex[1], ex[0]),
            'honmei_win': sum(x['honmei_finish'] == 1 for x in revs), 'honmei_top3': sum(bool(x['honmei_finish']) for x in revs),
            'winner_in_W': sum(x['finishers']['1']['in_role'] for x in revs),
            'second_in_P2': sum(x['finishers']['2']['in_role'] for x in revs),
            'third_in_P3': sum(x['finishers']['3']['in_role'] for x in revs),
            'ffl': dict(ffl), 'cause': dict(cause), 'p0p1': dict(p), 'rev_audit': a,
            'funnel': {k: sum(1 for x in revs if (x.get('funnel') or {}).get(k)) for k in
                       ('winner_in_W', 'pair_in_tickets', 'trio_bought', 'exact_bought', 'profit',
                        'in_universe', 'compressed_out_trio', 'compressed_out_exact')},
            'hit_but_loss': sum(1 for x in revs if 0 < x['return'] < x['stake']),
            'extreme_hub': sum(1 for x in revs if (x.get('exposure') or {}).get('extreme_hub')),
            'hub_failed': sum(1 for x in revs if (x.get('exposure') or {}).get('hub_failed')),
            'cross_pair_third': sum(1 for x in revs if (x.get('exposure') or {}).get('cross_pair_third')),
            'pair_via': dict(Counter((x.get('funnel') or {}).get('pair_via') for x in revs
                                     if (x.get('funnel') or {}).get('pair_in_tickets'))),
            'winner_off_ticket': sum(1 for x in revs if ((x.get('exposure') or {}).get('winner_off_ticket') or {}).get('winner_on_ticket') is False),
            'winner_off_ticket_stake': sum(((x.get('exposure') or {}).get('winner_off_ticket') or {}).get('wasted_stake') or 0 for x in revs),
            'coverage': coverage_summary(revs), 'longshot_lane': longshot_lane_trend(revs),
            'chain_failed': {k: sum(1 for x in revs if k in ((x.get('chain') or {}).get('failed') or [])) for k in CHAIN},
            'chain_first': dict(Counter((x.get('chain') or {}).get('first') for x in revs if x.get('chain'))),
            'dead_heat': sum(1 for x in revs if x.get('dead_heat')),
            'robustness': payout_robustness(revs), 'random_same_points': random_same_points_summary(revs), 'by_moisture_band': by_moisture_band(revs),
            'by_honmei_pop_band': by_honmei_pop_band(revs), 'by_info_coverage': by_info_coverage(revs),
            'by_w_count': by_w_count(revs), 'by_gap_wcount': by_gap_wcount(revs), 'rank_discrimination': rank_discrimination(revs),
            'component_auc': component_auc_summary(revs), 'kiep': kiep_summary(revs),
            'axis_dependency': axis_dependency_summary(revs), 'market_drift': market_drift_summary(revs),
            'flat_components': flat_components_summary(revs), 'drop_path': drop_path_summary(revs),
            'role_receipt': role_receipt_summary(revs), 'role_reasons': role_reason_summary(revs), 'odds_completeness': odds_completeness_summary(revs),
            'check10_publish': check10_publish_lag_summary(revs)}


def _md(title, s, revs=None):
    L = [f'# {title}', '',
         f"- 精算 {s['races']}R（締切超過 {s['missed']}R）／投資 {s['stake']:,}円・払戻 {s['return']:,}円・PFS {s['pfs']}%"
         f"（最高配当のレースを投資ごと除くと {s['pfs_without_top1']}%）",
         f"- 三連複 的中 {s['trio_hit']}R・PFS {s['trio_pfs']}%／三連単 的中 {s['exact_hit']}R・PFS {s['exact_pfs']}%",
         f"- ◎ 1着 {s['honmei_win']}・3着内 {s['honmei_top3']}／勝ち馬∈W {s['winner_in_W']}・2着∈P2 {s['second_in_P2']}・3着∈P3 {s['third_in_P3']}",
         f"- 最初の断線: {s['ffl']}／原因コード: {s['cause']}",
         f"- 断線の多層記録（欠けた層ごとのレース数）: {s.get('chain_failed')}／最初の欠損: {s.get('chain_first')}／同着 {s.get('dead_heat', 0)}R",
         f"- 変換ファネル: 勝ち馬∈W {s['funnel']['winner_in_W']} → 1-2着の組 {s['funnel']['pair_in_tickets']} → 三連複 {s['funnel']['trio_bought']}"
         f" → 三連単 {s['funnel']['exact_bought']} → 収支プラス {s['funnel']['profit']}／的中したが投資割れ {s['hit_but_loss']}"
         f"／一極集中 {s['extreme_hub']}・最多出現馬が3着外 {s['hub_failed']}"
         f"／勝ち馬が券面に無いまま買った {s.get('winner_off_ticket', 0)}R（{s.get('winner_off_ticket_stake', 0):,}円）",
         f"- 1-2着の組を持っていた券（EXACTA 馬単券／TRIFECTA_ONLY 三連単のみ／TRIO_ONLY 三連複のみ）: {s.get('pair_via') or {}}",
         f"- 圧縮で消えた勝ち筋: 着順の組が役割の全組合せにあった {s['funnel'].get('in_universe', 0)}R のうち、"
         f"30点に収める段階（組み立て・圧縮。内訳は次の行の NOT_FORMED／REMOVED）で三連複から外れた {s['funnel'].get('compressed_out_trio', 0)}R・三連単から外れた {s['funnel'].get('compressed_out_exact', 0)}R",
         f"- 着順の組の経路（SELECTED 買った／REMOVED 圧縮で削除／NOT_FORMED 組み立てで作られず／OUT_OF_ROLE 役割外）: "
         f"三連複 {(s.get('drop_path') or {}).get('trio', {})}・三連単 {(s.get('drop_path') or {}).get('exact', {})}"
         f"／役割外の馬で拾った当たり {(s.get('drop_path') or {}).get('hit_outside_role', 0)}R"
         + (f"／三連複を無順序の役割集合で数えた経路 {(s.get('drop_path') or {}).get('trio_unordered')}"
            if (s.get('drop_path') or {}).get('trio_unordered') else ''),
         f"- 役割集合と券面の構造監査（結果を使わない）: 集合外の券 三連単 {(s.get('role_receipt') or {}).get('outside_exact', 0)}点・"
         f"三連複 {(s.get('role_receipt') or {}).get('outside_trio', 0)}点（{(s.get('role_receipt') or {}).get('races_outside', 0)}R）"
         f"／役割の組で買わず削除記録も無い三連単 {(s.get('role_receipt') or {}).get('unlogged', 0)}組",
         *([f"- 役割の組の外の券・未採択の組の理由（{(s.get('role_reasons') or {}).get('races')}R、記録のみ）: 組の外 "
            f"{(s.get('role_reasons') or {}).get('outside_reasons')}（理由なし {(s.get('role_reasons') or {}).get('outside_unreasoned', 0)}点）"
            f"／未採択 {(s.get('role_reasons') or {}).get('not_selected_reasons')}"] if (s.get('role_reasons') or {}).get('races') else []),
         f"- P0/P1: {s['p0p1'] or 'なし'}"]
    ca = s.get('component_auc') or {}
    if ca:
        cells = sorted(((k, v) for k, v in ca.items() if v.get('auc_top3') is not None and v['races'] >= 5),
                       key=lambda kv: -kv[1]['auc_top3'])
        L.append('- 成分の識別力（KCP-BAN CAL-01、3着内 AUC／1着 AUC、0.5＝識別なし、pop＝人気の基準線）: '
                 + '、'.join(f"{k} {v['auc_top3']}/{v['auc_win']}（{v['races']}R）" for k, v in cells))
    cv = s.get('coverage') or {}
    if any(k in cv for k in ('role_w', 'role_p2', 'role_p3')):
        L.append('- 役割の被覆（的中率／無作為基準・平均頭数）: ' + '・'.join(
            f"{nm} {cv[k]['hit_rate']:.0%}／{cv[k]['random_base']:.0%}・{cv[k]['mean_size']}頭"
            for k, nm in (('role_w', 'W'), ('role_p2', 'P2'), ('role_p3', 'P3')) if k in cv))
        pc = [(nm, cv[k]) for k, nm in (('role_w', 'W'), ('role_p2', 'P2'), ('role_p3', 'P3'))
              if k in cv and cv[k].get('pop_races')]
        if pc:
            L.append('- 役割と同じ頭数の人気順対照（役割／人気順・対象R）: ' + '・'.join(
                f"{nm} {v['role_hit_on_pop_races']:.0%}／{v['pop_hit_rate']:.0%}・{v['pop_races']}R" for nm, v in pc))
    if cv.get('top2_gap'):
        g = cv['top2_gap']
        L.append(f"- 上位2頭の得点差（中央値 {g['median']}）: 差が小さい {g['low_races']}R の◎1着 {g['low_honmei_win']}"
                 f"／差が大きい {g['high_races']}R の◎1着 {g['high_honmei_win']}")
    if s.get('longshot_lane'):
        g = s['longshot_lane']
        L.append(f"- 人気薄（{g['min_pop']}番人気以下）の3着内 {g['longshot_inner'] + g['longshot_outer']}頭の走路: "
                 f"内側1〜{g['split']} {g['longshot_inner_share']:.0%}（3着内の全馬 {g['all_inner_share']:.0%}）")
    if s.get('robustness'):
        r = s['robustness']
        L.append(f"- 回収の頑健性（購入 {r['races']}R）: 上位払戻のレースを投資ごと除いた PFS 1R除き {r['pfs_without_top1']}%"
                 f"・2R除き {r['pfs_without_top2']}%・3R除き {r['pfs_without_top3']}%"
                 f"（払戻だけ除き投資は残す: {r.get('pfs_without_top1_payout_only')}%・{r.get('pfs_without_top2_payout_only')}%"
                 f"・{r.get('pfs_without_top3_payout_only')}%）"
                 f"／収支プラス {r['profit_races']}R／最長連敗 {r['longest_losing_streak']}R")
    if s.get('random_same_points'):
        q = s['random_same_points']
        L.append(f"- 同じ点数を全組合せから無作為に選んだ場合の期待（ヌルモデル、{q['races']}R・投資 {q['stake']:,}円）: "
                 f"期待払戻 {q['expected_payout']:,}円・期待PFS {q['expected_pfs']}%／実際 {q['actual_payout']:,}円・PFS {q['actual_pfs']}%"
                 + (f"／払戻表に券種が無く計算できない {q['races_missing']}R" if q.get('races_missing') else ''))
    if s.get('by_moisture_band'):
        L.append('- 水分帯別（R・◎1着・◎3着内・勝ち馬∈W・PFS）: ' + '／'.join(
            f"{b} {d['races']}R・{d['honmei_win']}・{d['honmei_top3']}・{d['winner_in_W']}・{d['pfs']}%"
            for b, d in sorted(s['by_moisture_band'].items())))
    if s.get('by_honmei_pop_band'):
        order = [n for n, _, _ in POP_BANDS] + ['UNKNOWN']
        L.append('- ◎の人気帯別（R・◎1着・◎3着内・PFS）: ' + '／'.join(
            f"{b}番人気 {d['races']}R・{d['honmei_win']}・{d['honmei_top3']}・{d['pfs']}%"
            for b, d in sorted(s['by_honmei_pop_band'].items(), key=lambda kv: order.index(kv[0]))))
    if s.get('by_info_coverage'):
        order = [n for n, _, _ in DCR_BANDS] + ['UNKNOWN']
        L.append('- 情報充足帯別（DCR平均：R・◎1着・◎3着内・勝ち馬∈W・TPI欠け頭数・PFS）: ' + '／'.join(
            f"{b} {d['races']}R・{d['honmei_win']}・{d['honmei_top3']}・{d['winner_in_W']}・{d['tpi_unknown']}・{d['pfs']}%"
            for b, d in sorted(s['by_info_coverage'].items(), key=lambda kv: order.index(kv[0]))))
    if s.get('by_w_count'):
        order = ['0', '1', '2', '3', '4+', 'UNKNOWN']
        L.append('- W の頭数別（R・勝ち馬∈W・2着∈P2・PFS）: ' + '／'.join(
            f"W{b}頭 {d['races']}R・{d['winner_in_W']}・{d['second_in_P2']}・{d['pfs']}%"
            for b, d in sorted(s['by_w_count'].items(), key=lambda kv: order.index(kv[0]) if kv[0] in order else 99)))
    if s.get('by_gap_wcount'):
        g = s['by_gap_wcount']
        nm = {'HIGH': '差が大きい', 'LOW': '差が小さい'}
        L.append(f"- 確信度×W の頭数（上位2頭の得点差 中央値 {g['median']}：R・勝ち馬∈W・PFS）: " + '／'.join(
            f"{nm[k.split(':')[0]]}・{k.split(':')[1]} {d['races']}R・{d['winner_in_W']}・{d['pfs']}%"
            for k, d in sorted(g['cells'].items())))
    if s.get('rank_discrimination'):
        nm = {'win_rank': '勝', 'place_rank': '連', 'hole_rank': '穴'}
        L.append('- 実1〜3着馬の指数順位（着順：指数 平均順位・1位・3位内・5位内／件数）: ' + '／'.join(
            f"{pos}着 " + '・'.join(f"{nm[i]} {d['mean']}・{d['top1']}・{d['top3']}・{d['top5']}/{d['n']}"
                                   for i, d in sorted(by.items(), key=lambda kv: list(nm).index(kv[0])))
            for pos, by in sorted(s['rank_discrimination'].items())))
    if s.get('flat_components'):
        L.append('- レース内で全頭同値だった成分（成分：同値R/判定R・未判定R）: ' + '／'.join(
            f"{k} {d['flat']}/{d['judged']}・{d['unjudged']}" for k, d in s['flat_components'].items()))
    if s.get('odds_completeness'):
        o = s['odds_completeness']
        L.append(f"- 組合せオッズの取得完全性（C(n,3)/P(n,3) と件数照合、INCOMPLETE は投資割れ分析から除外）: {o['races']}R・{o['status']}"
                 f"／欠け 三連複 {o['missing']['sanrenfuku']}組・三連単 {o['missing']['sanrentan']}組")
    if s.get('check10_publish'):
        L.append('- 直前見直し後の公開（CP048 FG5：修正版でオッズ受信が締切以降＝公開も締切越え／直前見直しの未実行は別集計）: '
                 + '／'.join(f"{k} {v}R" for k, v in sorted(s['check10_publish'].items(), key=lambda kv: str(kv[0]))))
    if s.get('axis_dependency'):
        L.append('- 軸への依存（軸の頭数：R・軸を含む券の平均割合・全軸3着内・軸依存の券が全損・その点数・二頭とも3着外）: ' + '／'.join(
            f"{k}頭軸 {d['races']}R・{d['axis_share_mean']:.0%}・{d['all_axis_top3']}・{d['wipeout']}R・{d['wipeout_points']}点・{d['co_failure']}R"
            for k, d in sorted(s['axis_dependency'].items())))
    if s.get('market_drift'):
        m = s['market_drift']
        L.append(f"- 直前2時点のオッズ（見直しのあった {m['races']}R）: 売れた馬 {m['shortened']}頭のうち3着内 {m['shortened_top3']}"
                 f"／売れなかった馬 {m['drifted']}頭のうち3着内 {m['drifted_top3']}／勝ち馬の動き {m['winner_move']}／◎の動き {m['honmei_move']}")
    if s['rev_audit']:
        a = s['rev_audit']
        L.append(f"- 直前見直し（修正版のレース）: Rev1 {a['rev1_return']:,}/{a['rev1_stake']:,}円 → Rev2 {a['rev2_return']:,}/{a['rev2_stake']:,}円")
    if revs:
        L += ['', '| R | 着順 | ◎ | 結果 | PFS | 断線 | 原因 | 一番の問題 | P0/P1 |', '|---|---|---|---|---|---|---|---|---|']
        for x in revs:
            hit = '三連単' if x['exact_hit'] else ('三連複' if x['trio_hit'] else '')
            pp = ' '.join(p['id'] for p in x['proposals'] if p['level'] in ('P0', 'P1'))
            L.append(f"| {int(x['key'])} | {'-'.join(map(str, x['order']))} | {x['honmei']} | {hit} | {x['pfs']} | "
                     f"{x['ffl']} | {x['cause'] or ''} | {x.get('primary') or ''} | {pp} |")
    L += ['', '本番の数値は手で変えない。影の候補式と未知のレースで比べ、事前に固定した条件（registry.PROMOTE：同じ本番で100R以上ほか＋registry.PROMOTE_SPREAD：2開催期間以上かつ水分帯2つ以上、Owner 2026-12-07 決定8）を満たせば自動昇格、悪化すれば自動で戻す。P0のコード欠陥は夜間の自動作業で修正する。']
    return '\n'.join(L) + '\n'


def daily(out, q):
    """Write review/R{key}.review.json for every settled race; when no race is still pending, write the
    daily summary and refresh the period summary under the parent output_ban/ folder."""
    rd = out / 'review'
    rd.mkdir(exist_ok=True)
    revs = []
    hist = history_reviews(out.parent, q.get('day') or out.name)
    held = {}
    for key, r in sorted(q['races'].items()):
        if r.get('state') == 'SETTLED':
            try:
                rv = race_review(out, key, r)
            except ReviewInputHold as exc:
                held[key] = str(exc)
                continue
            if not rv:
                held[key] = 'MISSING_REVIEW_INPUT'
                continue
            if rv:
                (rd / f'R{key}.review.json').write_text(json.dumps(rv, ensure_ascii=False, indent=1))
                (rd / f'R{key}.card.md').write_text(race_card_md(rv, recent_same_condition(hist + revs, rv)))
                revs.append(rv)
    pending = [k for k, r in q['races'].items()       # ABANDONED＝主催者の中止告知（Owner 2026-12-07 決定3）は待たない
               if r.get('state') not in ('SETTLED', 'MISSED_DEADLINE', 'NO_PREDICTION', 'ABANDONED')]
    _write_input_hold(rd, held)
    if held or pending or not revs:
        return False
    missed = sum(1 for r in q['races'].values() if r.get('state') == 'MISSED_DEADLINE')
    s = summarize(revs, missed)
    (rd / 'daily_summary.json').write_text(json.dumps(s, ensure_ascii=False, indent=1))
    (rd / 'daily_summary.md').write_text(_md(f"ばんえい 反省会 {q['day']}", s, revs))
    period(out.parent)
    return True


def backfill_condition(rv, day_dir):
    """旧コードで書いた反省（condition・primary なし）を、累計の集計の時だけ補う（データのファイルは書き換えない）。
    11/30 反省会：11/29 の review.json は #535 より前のコードで書かれ、反省会が card.md だけを作り直したため
    run.review_stale が働かず、個別条件の成績（condition_ledger）から 11/29 の 12R が抜けていた。"""
    if not rv or (rv.get('condition') and rv.get('primary')):
        return rv
    rv = dict(rv)
    if not rv.get('condition'):
        key = rv.get('key')
        rec = _j(Path(day_dir) / f'R{key}.json') or {}
        if rec.get('header') and rv.get('field'):
            rv['condition'] = race_condition(rec.get('header'), rv.get('moisture_band'), rv['field'])
    if not rv.get('primary') and rv.get('proposals') is not None:
        rv['primary'] = primary_issue(rv['proposals'], rv.get('pfs'))
    return rv


def _with_day(rv, day):
    """累計の集計のときだけ開催日を付ける（世代＝生年の集計用、データのファイルは書き換えない）。"""
    if not rv or rv.get('day'):
        return rv
    return {**rv, 'day': day}


def period(root):
    revs, missed, days = [], 0, []
    if any(_held_inputs(p / 'review') for p in Path(root).iterdir() if p.is_dir()):
        return False  # do not overwrite an earlier period with a selected subset
    for d in sorted(p for p in Path(root).iterdir() if (p / 'review' / 'daily_summary.json').exists()):
        days.append(d.name)
        revs += [_with_day(backfill_condition(_j(f), d), d.name) for f in sorted((d / 'review').glob('R*.review.json'))]
        missed += (_j(d / 'review' / 'daily_summary.json') or {}).get('missed', 0)
    revs = [x for x in revs if x]
    if not revs:
        return
    s = summarize(revs, missed)
    n = len(revs)
    stage = max([k for k in DECISION_STAGES if n >= k], default=None)
    s.update(days=days, decision_stage=stage)
    (Path(root) / 'review_period_summary.json').write_text(json.dumps(s, ensure_ascii=False, indent=1))
    head = f"ばんえい 累計反省（{days[0]}〜{days[-1]}・{n}R）"
    note = (f"\n**判断段階 R{stage} に到達**：P1件数・券種別PFS・Rev1/Rev2・仮の基準（derive.CUTS）を Owner に提示する。\n"
            if stage else f"\n次の判断段階まであと {min(k for k in DECISION_STAGES if k > n) - n}R。\n")
    led = condition_ledger(revs)
    (Path(root) / 'condition_ledger.json').write_text(json.dumps(led, ensure_ascii=False, indent=1))
    (Path(root) / 'review_period_summary.md').write_text(_md(head, s) + '\n' + condition_ledger_md(led) + note)
    sh = shadow_table(revs)
    if sh:
        import challengers
        (Path(root) / 'forward_oos_ban.json').write_text(json.dumps({'prereg': challengers.PREREG, 'table': sh,
                                                                    'days': [days[0], days[-1]], 'n': n},
                                                                   ensure_ascii=False, indent=1))
        forward_oos_md(root)


def forward_oos_md(root):
    """forward_oos_ban.json の表を、いまの challenger_registry.json の候補の内容・状態で forward_oos_ban.md に書く。
    period() は registry.step より前に動くので、その夜に登録・昇格・引退した候補の内容・状態が空欄・旧いままになる
    （12/04 反省会：候補の状態の時刻差、B8 n335）。run.py は registry.step の後にもう一度呼ぶ。表の数字は変えない。"""
    import challengers
    fo = _j(Path(root) / 'forward_oos_ban.json')
    if not fo or not fo.get('table'):
        return False
    d0, d1 = (fo.get('days') or ['?', '?'])[:2]
    n = fo.get('n', '?')
    (Path(root) / 'forward_oos_ban.md').write_text(
        f"# ばんえい 影の候補式の比較（未知のレース・発走前に固定）\n\n{d0}〜{d1}・{n}R。"
        f"登録 {challengers.PREREG['registered_at']}。{challengers.PREREG['decision']}\n\n"
        + _shadow_md(fo['table'], (_j(Path(root) / 'challenger_registry.json') or {}).get('candidates'))
        + "\n勝ち馬の評価順位は小さいほど良い。PFSは高配当1本で大きく動くため、R100未満では順位の物差しを主に見る。\n")
    return True
