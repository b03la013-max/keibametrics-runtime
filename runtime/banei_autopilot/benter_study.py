"""(h) 市場との統合（Benter 型、2026-12-26 開催の無い日の作業）。

定義は集計の前に固定する（DEFINED_AT）。公開の凍結済み記録（challengers.reference_races、直前見直しが効いたレースは Rev2）の
発走前の単勝オッズと、本番の設定で計算し直した独自の勝ち点数（win_score、人気を混ぜる前）を使う：
  own＝レース内で標準化した win_score、mkt＝log(単勝オッズから出した正規化の勝率)（控除率の補正はレースごとの定数なので順位に効かない）。
  レースの全馬にオッズがあるレースだけ（無いレースは本番どおり＝候補の影響なし）。
モデル（固定）：MKT＝mkt だけ、BENTER＝own＋mkt の条件付きロジット（勝ち馬の段だけ。Benter 1994 の第2段）。
  対照の PL3 版（1〜3着の段、割引 0.85・0.65＝comp_study と同じ）も並べるが、どちらを候補にするかは検証の勝ち馬の対数尤度で1回だけ選ぶ。
分割：開催日の境目で時間順に3等分（comp_study.split_days と同じ。学習・検証・保留）。学習で推定→検証で版を選ぶ→学習＋検証で推定し直し→
  保留で1回だけ評価。保留で選び直さない。
比べるもの：勝ち馬の平均順位（BENTER の効用の順・MKT の順＝人気の順・own の順・本番 MKT50 の win_rank）、勝ち馬の対数尤度。
候補の形：engine.BENTER_CL＝{'own': a, 'mkt': b} で win_rank だけを a·own＋b·mkt の順に付け直す（複勝順位・役割の人数・
  30点上限・毎レース購入・三連複/三連単は本番のまま）。順位にだけ使い、確率・EV は表示しない。
結果既知の参考値なので前向きの比較・昇格には数えない。本番は不変。
"""
import math
import sys

import numpy as np

import challengers
import comp_study

DEFINED_AT = '2026-12-26T19:20:00+09:00'   # PROD 版の定義。RIDGE 版（12/25 の台帳で予定）は PROD の結果を見た後の 19:24 に足した
STAGE_DISCOUNT = (1.0, 0.85, 0.65)
FEATS = ('own', 'mkt')


def race_features(rows):
    """[(no, own, mkt)]。全馬に win_score とオッズが無ければ None。"""
    if not rows or any(not r.get('odds') or r.get('win_score') is None for r in rows):
        return None
    ws = np.array([float(r['win_score']) for r in rows])
    sd = ws.std() or 1.0
    own = (ws - ws.mean()) / sd
    q = np.array([1.0 / float(r['odds']) for r in rows])
    mkt = np.log(q / q.sum())
    return [(r['no'], float(o), float(m)) for r, o, m in zip(rows, own, mkt)]


def load(root, production):
    out = []
    for day, key, rec, res in challengers.reference_races(root):
        ev, _ = challengers.replay(rec, production or {})
        f = race_features(ev['rows'])
        if not f or len(f) < 4:
            continue
        out.append({'day': day, 'key': key, 'rec': rec, 'order': list(res['order'][:3]),
                    'nos': [n for n, _, _ in f], 'X': np.array([[o, m] for _, o, m in f]),
                    'prod_order': [r['no'] for r in sorted(ev['rows'], key=lambda r: r['win_rank'])]})
    return out


def _ll_grad(beta, races, cols, top):
    ll, g = 0.0, np.zeros(len(cols))
    for x in races:
        X = x['X'][:, cols]
        idx = {n: i for i, n in enumerate(x['nos'])}
        alive = np.ones(len(x['nos']), bool)
        for st, w in enumerate(x['order'][:top]):
            if w not in idx:
                break
            d = STAGE_DISCOUNT[st]
            s = d * (X @ beta)
            m = s[alive].max()
            e = np.where(alive, np.exp(s - m), 0.0)
            p = e / e.sum()
            i = idx[w]
            ll += s[i] - m - math.log(e.sum())
            g += d * (X[i] - p @ X)
            alive[i] = False
    return ll, g


def fit(races, cols, top, iters=2000):
    beta = np.zeros(len(cols))
    n = max(1, len(races))
    lr, prev = 0.5, -1e18
    for _ in range(iters):
        ll, g = _ll_grad(beta, races, cols, top)
        if ll / n < prev - 1e-12:
            lr *= 0.5
        prev = ll / n
        beta = beta + lr * g / n
        if np.abs(g / n).max() < 1e-8:
            break
    return beta


def win_ll(beta, races, cols):
    return _ll_grad(beta, races, cols, 1)[0] / max(1, len(races))


def _rank(order, no):
    return order.index(no) + 1 if no in order else len(order)


def ranks(races, beta):
    acc = {'BENTER': 0, 'MKT': 0, 'OWN': 0, 'PROD_MKT50': 0}
    for x in races:
        u = x['X'] @ beta
        b = [x['nos'][i] for i in sorted(range(len(u)), key=lambda i: -u[i])]
        mk = [x['nos'][i] for i in sorted(range(len(u)), key=lambda i: -x['X'][i, 1])]
        ow = [x['nos'][i] for i in sorted(range(len(u)), key=lambda i: -x['X'][i, 0])]
        w = x['order'][0]
        acc['BENTER'] += _rank(b, w)
        acc['MKT'] += _rank(mk, w)
        acc['OWN'] += _rank(ow, w)
        acc['PROD_MKT50'] += _rank(x['prod_order'], w)
    n = max(1, len(races))
    return {k: round(v / n, 3) for k, v in acc.items()}


def config_from_beta(beta):
    """BENTER_CL の設定（順位にだけ使うので比だけが効く。0.01 刻み）。"""
    return {'own': round(float(beta[0]), 2), 'mkt': round(float(beta[1]), 2)}


def _ridge_comp_w():
    import json
    from pathlib import Path
    q = json.loads((Path(__file__).with_name('candidates_queue.json')).read_text())
    return q['candidates']['COMP_W_RIDGE']['config']['patch']['COMP_W']


def variant(root, production, own_patch=None):
    """own_patch：独自の点数の側の設定（None＝本番の win_score、{'COMP_W': …}＝COMP_W_RIDGE の重みの win_score）。"""
    prod = {'patch': dict((production or {}).get('patch') or {}, **(own_patch or {}))}
    races = load(root, prod)
    out = {'races': len(races)}
    parts, _ = comp_study.split_days(races)
    out['split'] = {k: [len(v), sorted({x['day'] for x in v})[:1] + sorted({x['day'] for x in v})[-1:]] for k, v in parts.items()}
    if not all(parts.values()):
        return out
    both, mo = [0, 1], [1]
    val = {}
    for top, name in ((1, 'CL1'), (3, 'PL3')):
        b = fit(parts['train'], both, top)
        val[name] = round(win_ll(b, parts['val'], both), 4)
    pick = max(val, key=val.get)
    top = 1 if pick == 'CL1' else 3
    tv = parts['train'] + parts['val']
    beta = fit(tv, both, top)
    bm = fit(tv, mo, top)
    out['val_win_ll'] = val
    out['picked'] = pick
    out['coef'] = {'own': round(float(beta[0]), 3), 'mkt': round(float(beta[1]), 3)}
    out['coef_se'] = [round(float(x), 3) for x in coef_se(beta, tv, both, top)]
    out['coef_mkt_only'] = round(float(bm[0]), 3)
    out['hold_win_ll'] = {'BENTER': round(win_ll(beta, parts['hold'], both), 4),
                          'MKT': round(win_ll(bm, parts['hold'], mo), 4),
                          'UNIFORM': round(win_ll(np.zeros(2), parts['hold'], both), 4)}
    out['hold_winner_rank'] = ranks(parts['hold'], beta)
    out['all_winner_rank'] = ranks(races, beta)
    out['config'] = config_from_beta(beta)
    hold_days = {x['day'] for x in parts['hold']}
    cand = {'patch': dict(own_patch or {}, BENTER_CL=out['config'])}
    for label, base in (('vs_production', None), ('vs_own_base', prod if own_patch else None)):
        if label == 'vs_own_base' and not own_patch:
            continue
        ref = challengers.reference(root, cand, base_cfg=base, production=production, keep_rows=True)
        if not ref:
            continue
        rows = ref.pop('rows')
        hold = [x for x in rows if x['day'] in hold_days]
        d = sorted(x['return_cand'] - x['return_base'] for x in rows)
        dh = sorted(x['return_cand'] - x['return_base'] for x in hold)
        out[label] = {'all': ref['all'], 'net_change': sum(d), 'net_change_minus_max1': sum(d[:-1]) if d else 0,
                      'hold': {'races': len(hold), 'net_change': sum(dh), 'net_change_minus_max1': sum(dh[:-1]) if dh else 0,
                               'stake_base': sum(x['stake_base'] for x in hold), 'stake_cand': sum(x['stake_cand'] for x in hold)}}
    return out


def coef_se(beta, races, cols, top, h=1e-4):
    k = len(beta)
    H = np.zeros((k, k))
    f = lambda b: _ll_grad(b, races, cols, top)[0]
    E = np.eye(k)
    for i in range(k):
        for j in range(k):
            H[i, j] = (f(beta + h * E[i] + h * E[j]) - f(beta + h * E[i] - h * E[j])
                       - f(beta - h * E[i] + h * E[j]) + f(beta - h * E[i] - h * E[j])) / (4 * h * h)
    return np.sqrt(np.diag(np.linalg.inv(-H)))


def study(root, production):
    """2つの版を定義どおりに並べる（どちらを候補にするかを保留で選ばない＝両方を影の候補として登録する）：
    PROD＝本番の win_score と log オッズ、RIDGE＝COMP_W_RIDGE（12/25 登録）の重みの win_score と log オッズ
    （12/25 の作業台帳の「次にやること」で予定していた比較）。"""
    return {'defined_at': DEFINED_AT,
            'note': '結果既知の参考値（公開の凍結済み記録）。前向きの比較・昇格には数えない。確率・EV は出さない',
            'PROD': variant(root, production),
            'RIDGE': variant(root, production, {'COMP_W': _ridge_comp_w()})}


if __name__ == '__main__':
    import json
    print(json.dumps(study(sys.argv[1], {'patch': {'MARKET_W': 0.5}}), ensure_ascii=False, indent=1, default=str))
