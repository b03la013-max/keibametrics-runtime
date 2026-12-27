"""(i) 条件付き着順の三連単・馬単（2026-12-27 開催の無い日の作業）。

定義は集計の前に固定する（DEFINED_AT）。今の三連単は「1着の列（勝ち順位の W）× 2着の列 × 3着の列」の格子で、2着・3着の列は
1着が誰でも同じ並び（複勝順位）。(k) で 2着だけに効く自前の材料は無く、2着の順位は人気が一番効く（AUC 0.679）と分かった。
ここでは、1着を決めた後に残りの馬で2着、1・2着を決めた後に残りの馬で3着を選ぶ条件付きの着順（Plackett-Luce＝Harville の一般形）
で三連単の組の強さを付け、同じ点数（本番の三連単の点数）を役割の組（W×P2×P3）の中から強い順に選ぶ。
  効用：段 k（1着・2着・3着）ごとに s_k(馬) = a_k·own + b_k·mkt。own＝レース内で標準化した win_score（人気を混ぜる前）、
  mkt＝log(単勝オッズから出した正規化の勝率)。組 (x, y, z) の強さ＝段ごとの対数の選ばれやすさの和（logit の和）。
  確率・EV は表示せず、組の並びにだけ使う。
版（固定、どちらを候補にするかは検証の1〜3着の対数尤度で1回だけ選ぶ。保留で選び直さない）：
  SHARED＝12/26 に登録した BENTER_CL の係数（own 0.2・mkt 0.69）を段の割引 1・0.85・0.65 で使う（新しい推定なし）。
  STAGE＝1着の段と 2・3着の段で別の係数（4つ）を学習期間で推定（(k) の「2着は人気が効く」を条件付きの段で表す）。
分割：開催日の境目で時間順に3等分（comp_study.split_days と同じ）。
比べるもの：同じ点数 K（本番の三連単の点数、0 のレースは対象外）での三連単の的中レース数と払戻、
  馬単は同じ6点（本番の勝ち順位の上位2頭×2着の列の上位3頭の格子 対 条件付きの上位6組）での1・2着の捕捉。
候補の形：tickets.EXACT_COND＝{'s1': [a, b], 's2': [a, b], 's3': [a, b]}（本番 None）。三連単を出す型のときだけ、圧縮の後に
  三連単の点数・三連複はそのまま、三連単の組を「買う三連複の中の役割の組＋本番の三連単」から強い順に選び直す
  （閉包 G-CONNECT・30点上限・毎レース購入は本番のまま＝同じ30点の比較）。19:55 に、圧縮の前に選ぶ最初の形では
  閉包で三連複が減り投資が 506,400→427,300円に下がって同じ30点にならないと分かり、この形に直した（記録）。
結果既知の参考値なので前向きの比較・昇格には数えない。本番は不変。
"""
import math
import sys
from itertools import permutations

import numpy as np

import benter_study
import challengers
import comp_study

DEFINED_AT = '2026-12-27T19:45:00+09:00'
SHARED_BASE = (0.2, 0.69)          # BENTER_CL（2026-12-26 登録、benter_study の PL3 推定）
STAGE_DISCOUNT = (1.0, 0.85, 0.65)
EXACTA_POINTS = 6


def shared_config(base=SHARED_BASE, disc=STAGE_DISCOUNT):
    return {f's{k + 1}': [round(base[0] * d, 4), round(base[1] * d, 4)] for k, d in enumerate(disc)}


def combo_scores(X, nos, cfg):
    """{(x, y, z): 強さ}（全ての順列）。X は [[own, mkt]]（nos の順）。"""
    S = [X @ np.array(cfg[f's{k + 1}'], float) for k in range(3)]
    idx = {n: i for i, n in enumerate(nos)}
    out = {}
    lse = lambda v, alive: math.log(sum(math.exp(v[i]) for i in alive))
    allset = set(range(len(nos)))
    for x, y, z in permutations(nos, 3):
        i, j, k = idx[x], idx[y], idx[z]
        out[(x, y, z)] = (S[0][i] - lse(S[0], allset) + S[1][j] - lse(S[1], allset - {i})
                          + S[2][k] - lse(S[2], allset - {i, j}))
    return out


def pair_scores(X, nos, cfg):
    S = [X @ np.array(cfg[f's{k + 1}'], float) for k in range(2)]
    idx = {n: i for i, n in enumerate(nos)}
    allset = set(range(len(nos)))
    lse = lambda v, alive: math.log(sum(math.exp(v[i]) for i in alive))
    return {(x, y): S[0][idx[x]] - lse(S[0], allset) + S[1][idx[y]] - lse(S[1], allset - {idx[x]})
            for x, y in permutations(nos, 2)}


def order_ll(cfg, races):
    """1〜3着の対数尤度（レース平均）。"""
    tot = 0.0
    for x in races:
        sc = combo_scores(x['X'], x['nos'], cfg)
        t = tuple(x['order'][:3])
        tot += sc.get(t, -50.0)
    return tot / max(1, len(races))


def _ll_grad(theta, races):
    """STAGE 版：theta＝[a1, b1, a2, b2]（2・3着の段は同じ係数）。"""
    ll, g = 0.0, np.zeros(4)
    for x in races:
        X = x['X']
        idx = {n: i for i, n in enumerate(x['nos'])}
        alive = np.ones(len(x['nos']), bool)
        for st, w in enumerate(x['order'][:3]):
            if w not in idx:
                break
            b = theta[:2] if st == 0 else theta[2:]
            s = X @ b
            m = s[alive].max()
            e = np.where(alive, np.exp(s - m), 0.0)
            p = e / e.sum()
            i = idx[w]
            ll += s[i] - m - math.log(e.sum())
            gi = X[i] - p @ X
            if st == 0:
                g[:2] += gi
            else:
                g[2:] += gi
            alive[i] = False
    return ll, g


def fit_stage(races, iters=3000):
    theta = np.zeros(4)
    n = max(1, len(races))
    lr, prev = 0.5, -1e18
    for _ in range(iters):
        ll, g = _ll_grad(theta, races)
        if ll / n < prev - 1e-12:
            lr *= 0.5
        prev = ll / n
        theta = theta + lr * g / n
        if np.abs(g / n).max() < 1e-8:
            break
    return theta


def stage_config(theta):
    a1, b1, a2, b2 = (round(float(v), 2) for v in theta)
    return {'s1': [a1, b1], 's2': [a2, b2], 's3': [a2, b2]}


def load(root, production):
    """benter_study.load に本番の券面（三連単の点数・役割の組・馬単の格子）を足す。"""
    out = []
    for x in benter_study.load(root, production):
        ev, tk = challengers.replay(x['rec'], production or {})
        rows = {r['no']: r for r in ev['rows']}
        win = [r['no'] for r in sorted(ev['rows'], key=lambda r: r['win_rank'])]
        sec = [r['no'] for r in sorted(ev['rows'], key=lambda r: r.get('second_rank') or r['place_rank'])]
        W = [n for n in win if rows[n]['role_w']]
        P2 = [n for n in sec if rows[n]['role_p2']]
        P3 = [n for n in rows if rows[n]['role_p3']] or list(rows)
        univ = [(a, b, c) for a in W for b in P2 for c in P3 if len({a, b, c}) == 3]
        grid_pair = [(a, b) for a in win[:2] for b in [n for n in sec if n != a][:3]][:EXACTA_POINTS]
        us = set(univ)
        pool = sorted({p for t in tk['trio'] for p in permutations(t) if p in us} | {tuple(e) for e in tk['exact']})
        x.update({'exact': [tuple(e) for e in tk['exact']], 'universe': univ, 'pool': pool, 'grid_pair': grid_pair})
        out.append(x)
    return out


def _payouts(root):
    return {(d, k): (res.get('payouts') or {}).get('TRIFECTA', {}) for d, k, _, res in challengers.reference_races(root)}


def pick(sc, universe, k):
    """同じ点数 k を候補の組（買う三連複の中の役割の組と本番の三連単）から強い順に（同点は組の番号順）。"""
    return sorted(universe, key=lambda c: (-sc[c], c))[:k]


def evaluate(races, cfg, pays):
    acc = {'races': 0, 'exact_hit_base': 0, 'exact_hit_cand': 0, 'exact_pay_base': 0, 'exact_pay_cand': 0,
           'exacta_hit_grid': 0, 'exacta_hit_cond': 0, 'true_in_universe': 0, 'true_in_pool': 0,
           'exacta_races': 0, 'exact_zero_point_races': 0}
    # 分母は票種ごと（HQ3 BAN035）：馬単は三連単0点の競走も数える（exacta_races）、三連単は races。
    # 同着は先頭の表示順1通りだけで数える（全順の集計は研究側。ここは記録のみ）。
    for x in races:
        k = len(x['exact'])
        t = tuple(x['order'][:3])
        pr = pays.get((x['day'], x['key']), {})
        sc = combo_scores(x['X'], x['nos'], cfg)
        ps = pair_scores(x['X'], x['nos'], cfg)
        top_pair = sorted(ps, key=lambda c: (-ps[c], c))[:EXACTA_POINTS]
        acc['exacta_hit_grid'] += t[:2] in x['grid_pair']
        acc['exacta_hit_cond'] += t[:2] in top_pair
        acc['exacta_races'] += 1
        if not k:
            acc['exact_zero_point_races'] += 1
            continue
        acc['races'] += 1
        cand = pick(sc, x['pool'], k)
        key = '-'.join(map(str, t))
        acc['true_in_universe'] += t in x['universe']
        acc['true_in_pool'] += t in x['pool']
        if t in x['exact']:
            acc['exact_hit_base'] += 1
            acc['exact_pay_base'] += pr.get(key, 0)
        if t in cand:
            acc['exact_hit_cand'] += 1
            acc['exact_pay_cand'] += pr.get(key, 0)
    return acc


def study(root, production):
    races = load(root, production)
    pays = _payouts(root)
    parts, _ = comp_study.split_days(races)
    out = {'defined_at': DEFINED_AT, 'races': len(races),
           'note': '結果既知の参考値（公開の凍結済み記録）。前向きの比較・昇格には数えない。確率・EV は出さない',
           'split': {k: [len(v), sorted({x['day'] for x in v})[:1] + sorted({x['day'] for x in v})[-1:]] for k, v in parts.items()}}
    if not all(parts.values()):
        return out
    shared = shared_config()
    th_tr = fit_stage(parts['train'])
    val = {'SHARED': round(order_ll(shared, parts['val']), 4), 'STAGE': round(order_ll(stage_config(th_tr), parts['val']), 4)}
    pick_name = max(val, key=val.get)
    th = fit_stage(parts['train'] + parts['val'])
    configs = {'SHARED': shared, 'STAGE': stage_config(th)}
    out.update({'val_order_ll': val, 'picked': pick_name, 'stage_coef_train': [round(float(v), 3) for v in th_tr],
                'stage_coef_train_val': [round(float(v), 3) for v in th], 'configs': configs,
                'hold_order_ll': {k: round(order_ll(c, parts['hold']), 4) for k, c in configs.items()},
                'hold': {k: evaluate(parts['hold'], c, pays) for k, c in configs.items()},
                'all': {k: evaluate(races, c, pays) for k, c in configs.items()},
                'config': configs[pick_name]})
    hold_days = {x['day'] for x in parts['hold']}
    ref = challengers.reference(root, {'tpatch': {'EXACT_COND': configs[pick_name]}}, production=production, keep_rows=True)
    if ref:
        rows = ref.pop('rows')
        d = sorted(x['return_cand'] - x['return_base'] for x in rows)
        hold = [x for x in rows if x['day'] in hold_days]
        dh = sorted(x['return_cand'] - x['return_base'] for x in hold)
        out['reference'] = {'all': ref['all'], 'net_change': sum(d), 'net_change_minus_max1': sum(d[:-1]) if d else 0,
                            'hold': {'races': len(hold), 'net_change': sum(dh), 'net_change_minus_max1': sum(dh[:-1]) if dh else 0}}
    return out


if __name__ == '__main__':
    import json
    print(json.dumps(study(sys.argv[1], {'patch': {'MARKET_W': 0.5}}), ensure_ascii=False, indent=1, default=str))
