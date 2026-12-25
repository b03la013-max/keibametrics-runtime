"""(g) 成分の多重共線性と正則化（2026-12-25 開催の無い日の作業）。

定義は集計の前に固定する（DEFINED_AT）。公開の凍結済み記録（challengers.reference_races、直前見直しが効いたレースは Rev2）の
行に凍結された TPI の各項を使う：
  成分 COMPONENTS＝TPI の和の項（engine.evaluate：bta・mpa・brs・wda・front_bonus・jbr・adf・bwl・cci・cpu）＋
  BSI 部分（tpi − 項の和。公開記録に bsi は無いので差で出す。生の値は出力しない）。参考に lis・isv（複勝の点だけの項）。
  None は engine と同じく 0、TPI の無い馬（BSI なし）はそのレースの平均（engine._neutral と同じ中立）。
(1) 相関行列と VIF：レース内で平均を引いた値（レースの水準の違いを除く）をプールして出す。
(2) 正則化した推定：1〜3着の段の Plackett-Luce（2・3着の段は ltr_nar と同じ割引 λ2=0.85・λ3=0.65）をリッジで、
    開催日の境目で時間順に3等分（学習・検証・保留）。リッジの強さは検証の対数尤度で1回だけ選び、学習＋検証で推定し直して
    保留で1回だけ評価する。比べるのは (a) 本番の TPI（全成分 1.0）＝内部の勝ち点数の順位 (b) 推定した係数の順位
    (c) 本番 MKT50 の勝ち順位（人気を 50% 混ぜた後）。
(3) 係数を COMP_W の物差しに直す：β_k / β_BSI（BSI の重みは TPI の中で 1 に固定されているので、その比が COMP_W に当たる）。
    これを固定した影の設定 COMP_W_RIDGE は challengers.reference（本番 MKT50 の上、同じ30点）で参考値を出す。
結果既知の参考値なので前向きの比較・昇格には数えない。確率・EV は出さない。本番は不変。
"""
import math
import sys

import numpy as np

import challengers
import engine

DEFINED_AT = '2026-12-25T19:20:00+09:00'   # B5 追補：初版の 19:40 は書き誤り（定義・初回の集計は 19:20 台）
COMP_KEYS = ('bta', 'mpa', 'brs', 'wda', 'front', 'jbr', 'adf', 'bwl', 'cci', 'cpu')   # engine.COMP_W と同じ並び
FEATURES = ('bsi_part',) + COMP_KEYS                                                   # TPI＝bsi_part＋Σ項
EXTRA = ('lis', 'isv')                                                                 # 相関・VIF だけ（複勝の点の項）
STAGE_DISCOUNT = (1.0, 0.85, 0.65)
LAMBDAS = (0.1, 1.0, 10.0, 100.0)


def _horse_values(r):
    v = {k: float(r.get(challengers.COMP_ROW_KEY[k]) or 0.0) for k in COMP_KEYS}
    v['bsi_part'] = None if r.get('tpi') is None else float(r['tpi']) - sum(v.values())
    v['lis'] = float(r.get('lis') or 0.0)
    v['isv'] = float(engine.SCORE['isv'].get(r.get('isv_label'), 0))
    return v


def race_matrix(rows):
    """[(no, {feature: value})]。BSI 部分の無い馬はレース平均（中立）。"""
    vals = [(r['no'], _horse_values(r)) for r in rows]
    known = [v['bsi_part'] for _, v in vals if v['bsi_part'] is not None]
    m = sum(known) / len(known) if known else 0.0
    for _, v in vals:
        if v['bsi_part'] is None:
            v['bsi_part'] = m
    return vals


def load(root):
    out = []
    for day, key, rec, res in challengers.reference_races(root):
        rows = rec['evaluation']['rows']
        vals = race_matrix(rows)
        if len(vals) < 4:
            continue
        out.append({'day': day, 'key': key, 'rec': rec, 'order': list(res['order'][:3]),
                    'nos': [n for n, _ in vals], 'X': np.array([[v[f] for f in FEATURES + EXTRA] for _, v in vals]),
                    'tpi_order': [r['no'] for r in sorted(rows, key=lambda r: -(r.get('win_score') or -1e9))]})
    return out


def collinearity(races, names=FEATURES + EXTRA):
    Z = np.vstack([x['X'] - x['X'].mean(axis=0) for x in races])
    sd = Z.std(axis=0)
    keep = [i for i in range(len(names)) if sd[i] > 1e-9]
    C = np.corrcoef(Z[:, keep].T)
    try:
        vif = np.diag(np.linalg.inv(C))
    except np.linalg.LinAlgError:
        vif = np.full(len(keep), float('inf'))
    kn = [names[i] for i in keep]
    pairs = sorted(((kn[i], kn[j], round(float(C[i, j]), 3)) for i in range(len(kn)) for j in range(i + 1, len(kn))),
                   key=lambda t: -abs(t[2]))
    return {'horses': int(Z.shape[0]), 'constant': [names[i] for i in range(len(names)) if i not in keep],
            'vif': {kn[i]: round(float(vif[i]), 2) for i in range(len(kn))}, 'top_pairs': pairs[:8]}


def split_days(races):
    days = sorted({x['day'] for x in races})
    n = len(days)
    a, b = days[:n // 3], days[n // 3:2 * n // 3]
    tag = {d: 'train' if d in a else 'val' if d in b else 'hold' for d in days}
    return {k: [x for x in races if tag[x['day']] == k] for k in ('train', 'val', 'hold')}, tag


def _std(races, nf):
    Z = np.vstack([x['X'][:, :nf] - x['X'][:, :nf].mean(axis=0) for x in races])
    sd = Z.std(axis=0)
    sd[sd < 1e-9] = 1.0
    return sd


def _pl_ll_grad(beta, races, sd, nf):
    ll, g = 0.0, np.zeros(nf)
    for x in races:
        Xs = (x['X'][:, :nf] - x['X'][:, :nf].mean(axis=0)) / sd
        idx = {n: i for i, n in enumerate(x['nos'])}
        alive = np.ones(len(x['nos']), bool)
        for st, w in enumerate(x['order']):
            if w not in idx:
                break
            d = STAGE_DISCOUNT[st]
            s = d * (Xs @ beta)
            s = np.where(alive, s, -np.inf)
            m = s[alive].max()
            p = np.exp(s - m)
            p /= p.sum()
            i = idx[w]
            ll += s[i] - m
            ll -= math.log(np.exp(s[alive] - m).sum())
            g += d * (Xs[i] - p @ Xs)
            alive[i] = False
    return ll, g


def fit(races, lam, sd, nf, iters=400):
    beta = np.zeros(nf)
    n = max(1, len(races))
    lr = 0.5
    prev = -1e18
    for _ in range(iters):
        ll, g = _pl_ll_grad(beta, races, sd, nf)
        obj = ll / n - lam * beta @ beta / n
        grad = g / n - 2 * lam * beta / n
        if obj < prev - 1e-12:
            lr *= 0.5
        prev = obj
        beta = beta + lr * grad
        if np.abs(grad).max() < 1e-7:
            break
    return beta


def loglik(beta, races, sd, nf):
    return _pl_ll_grad(beta, races, sd, nf)[0] / max(1, len(races))


def _rank_of(order, no):
    return order.index(no) + 1 if no in order else len(order)


def evaluate(beta, races, sd, nf, production):
    out = {'races': len(races), 'winner_rank': {}, 'top3_in_top5': {}}
    acc = {k: [0, 0] for k in ('TPI', 'RIDGE', 'MKT50')}
    for x in races:
        Xs = (x['X'][:, :nf] - x['X'][:, :nf].mean(axis=0)) / sd
        s = Xs @ beta
        ridge = [x['nos'][i] for i in sorted(range(len(s)), key=lambda i: -s[i])]
        ev, _ = challengers.replay(x['rec'], production or {})
        mkt = [r['no'] for r in sorted(ev['rows'], key=lambda r: r['win_rank'])]
        for k, o in (('TPI', x['tpi_order']), ('RIDGE', ridge), ('MKT50', mkt)):
            acc[k][0] += _rank_of(o, x['order'][0])
            acc[k][1] += sum(1 for n in x['order'] if n in o[:5])
    n = max(1, len(races))
    for k, (a, b) in acc.items():
        out['winner_rank'][k] = round(a / n, 3)
        out['top3_in_top5'][k] = round(b / n, 3)
    return out


def comp_w_from_beta(beta, sd):
    """標準化の係数 → 生の単位の係数 → BSI 部分を 1 とした比（COMP_W の物差し）。0.05 刻みに丸める。"""
    raw = beta / sd
    if raw[0] <= 0:
        return None
    return {k: round(round(raw[i + 1] / raw[0] / 0.05) * 0.05, 2) for i, k in enumerate(COMP_KEYS)}


def study(root, production):
    races = load(root)
    nf = len(FEATURES)
    out = {'defined_at': DEFINED_AT, 'note': '結果既知の参考値（公開の凍結済み記録）。前向きの比較・昇格には数えない。確率・EV は出さない',
           'races': len(races), 'collinearity': collinearity(races) if races else None}
    parts, tag = split_days(races)
    out['split'] = {k: [len(v), sorted({x['day'] for x in v})[:1] + sorted({x['day'] for x in v})[-1:]] for k, v in parts.items()}
    if not all(parts.values()):
        return out
    sd = _std(parts['train'], nf)
    val = {lam: round(loglik(fit(parts['train'], lam, sd, nf), parts['val'], sd, nf), 4) for lam in LAMBDAS}
    lam = max(val, key=val.get)
    tv = parts['train'] + parts['val']
    sd2 = _std(tv, nf)
    beta = fit(tv, lam, sd2, nf)
    zero = np.zeros(nf)
    tpi_beta = sd2.copy()                 # 本番の TPI（全成分 1.0）を同じ物差しで：生の係数 1 → 標準化の係数 sd
    s = 1.0 / max(1e-9, np.linalg.norm(tpi_beta))
    best_scale = max((loglik(tpi_beta * c * s, tv, sd2, nf), c) for c in (0.25, 0.5, 1.0, 2.0, 4.0))[1]
    tpi_beta = tpi_beta * best_scale * s  # 尺度だけ学習＋検証で合わせる（順位は不変）
    out['lambda_val_ll'] = val
    out['lambda'] = lam
    out['hold_ll'] = {'RIDGE': round(loglik(beta, parts['hold'], sd2, nf), 4),
                      'TPI': round(loglik(tpi_beta, parts['hold'], sd2, nf), 4),
                      'UNIFORM': round(loglik(zero, parts['hold'], sd2, nf), 4)}
    out['coef_std'] = {f: round(float(b), 3) for f, b in zip(FEATURES, beta)}
    out['comp_w_ridge'] = comp_w_from_beta(beta, sd2)
    out['hold'] = evaluate(beta, parts['hold'], sd2, nf, production)
    out['all'] = evaluate(beta, races, sd2, nf, production)
    if out['comp_w_ridge']:
        ref = challengers.reference(root, {'patch': {'COMP_W': out['comp_w_ridge']}}, production=production)
        out['reference'] = ref['all'] if ref else None
    return out


if __name__ == '__main__':
    import json
    print(json.dumps(study(sys.argv[1], {'patch': {'MARKET_W': 0.5}}), ensure_ascii=False, indent=1, default=str))
