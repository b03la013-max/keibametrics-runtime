"""(j) 馬の潜在能力と不確実性（EB-BAN）：NAR 公式の過去成績（帯広）で、馬ごとの能力を出走数で縮小推定する（記録のみ・事後研究）。

開催の無い日の作業 (j)。出走経験の少ない馬（2歳戦・転入馬）の評価の幅を記録し、2歳戦の弱点に効くかを (f) と同じ分割で確かめる。
- 元データ：非公開リポジトリ nar_official の月次 ZIP（ksdf_nar.read_zips）。このリポジトリには集計の数だけを書く。
- 定義は集計の前にここで固定した（DEFINED_AT）。結果を見てから足さない・選び直さない。
  観測 y：各出走の相対着順 0.5−(着順−1)/(頭数−1)（−0.5〜+0.5、大きいほど上位）。同じ日より前の出走だけを使う。
  重み：半減期 HALF_LIFE 日の時間の減衰（調整しない）。有効な出走数 n_eff＝重みの合計。
  事前の平均 μ_g：群 g＝(2歳, このデータでの初出走か) ごとに、学習期間（探索の期間）の「その群の出走の y の平均」。
  分散：学習期間で、馬の中のばらつき σ²（出走数 2 以上の馬の、馬ごとの y の偏差の二乗の合計÷(出走数−1) の合計）と、
  馬の間のばらつき τ²（馬ごとの平均の分散 − σ²×平均(1/出走数)、下限 0.001）を積率法で推定する。
  事後の平均 m＝(n_eff·ȳ/σ² + μ_g/τ²)/(n_eff/σ² + 1/τ²)、事後の標準偏差 s＝1/√(n_eff/σ² + 1/τ²)。
- 比べるもの（保留の期間で1回だけ）：
  RAW   過去の y の単純平均（縮小なし。出走なしは 0）
  EB    事後の平均 m
  FUND  (f) の独立モデル（ltr_nar.FEATURES、リッジは (f) と同じく検証で選ぶ）
  FUNDEB FUND＋(m, log s)
  MKT / MKTEB  それぞれに人気のダミーを足したもの
  POP   人気の順
  2歳戦（出走馬が全て2歳）だけの保留、出走数の区分ごとの「次の出走の y」の予測誤差と、s の較正（s と実際の誤差の比）も出す。
本番の予想・券面・昇格判定には使わない。確率・期待値は表示しない（内部の順位の比較だけ）。
"""
import math
import sys
from collections import defaultdict

import numpy as np

import ksdf_nar
import ltr_nar

DEFINED_AT = '2027-01-01T12:40:00+09:00'
HALF_LIFE = 180.0
TAU2_FLOOR = 0.001
STARTS_BUCKETS = ((0, 0), (1, 2), (3, 5), (6, 10), (11, 10 ** 6))
EB_FEATURES = ('eb_m', 'eb_logsd')


def rel_y(fin, n):
    if not fin or n < 2:
        return None
    return 0.5 - (fin - 1) / (n - 1)


def group(age, n_prev):
    return (int(age == 2), int(n_prev == 0))


def history(hl):
    """(日付, レース番号, 馬番) → {'name','age','prev':[(日付, y)],'y'}。prev は厳密に前の日付だけ。"""
    by = defaultdict(list)
    for h in hl:
        by[(h['競走年月日'], ksdf_nar._int(h['レース番号']))].append(h)
    hist = defaultdict(list)
    out = {}
    for day in sorted({k[0] for k in by}):
        pending = []
        for key in sorted(k for k in by if k[0] == day):
            rows = [h for h in by[key] if ksdf_nar._int(h.get('人気')) and ksdf_nar._int(h.get('負担重量'))]
            n = len(rows)
            for h in rows:
                y = rel_y(ksdf_nar._int(h.get('着順')), n)
                out[key + (ksdf_nar._int(h['馬番']),)] = {'name': h['馬名'], 'age': ksdf_nar._int(h.get('齢')),
                                                          'prev': list(hist[h['馬名']]), 'y': y, 'day': day}
                if y is not None:
                    pending.append((h['馬名'], y))
        for name, y in pending:
            hist[name].append((day, y))
    return out


def fit_prior(entries, start, end):
    """学習期間の出走から μ_g・σ²・τ² を積率法で。"""
    ys = defaultdict(list)
    per_horse = defaultdict(list)
    for e in entries.values():
        if e['y'] is None or not (start <= e['day'] < end):
            continue
        ys[group(e['age'], len(e['prev']))].append(e['y'])
        per_horse[e['name']].append(e['y'])
    mu = {g: float(np.mean(v)) for g, v in ys.items()}
    ss, df = 0.0, 0
    means, inv_n = [], []
    for v in per_horse.values():
        if len(v) >= 2:
            a = np.array(v)
            ss += float(((a - a.mean()) ** 2).sum())
            df += len(v) - 1
        means.append(float(np.mean(v)))
        inv_n.append(1.0 / len(v))
    sigma2 = ss / df
    tau2 = max(float(np.var(means)) - sigma2 * float(np.mean(inv_n)), TAU2_FLOOR)
    return {'mu': {f'{g[0]}{g[1]}': round(v, 5) for g, v in mu.items()}, 'sigma2': sigma2, 'tau2': tau2, '_mu': mu}


def posterior(e, prior):
    g = group(e['age'], len(e['prev']))
    mu = prior['_mu'].get(g, 0.0)
    w = [0.5 ** (ksdf_nar._days(d, e['day']) / HALF_LIFE) for d, _ in e['prev']]
    neff = sum(w)
    ybar = (sum(wi * y for wi, (_, y) in zip(w, e['prev'])) / neff) if neff > 0 else 0.0
    prec = neff / prior['sigma2'] + 1.0 / prior['tau2']
    m = (neff * ybar / prior['sigma2'] + mu / prior['tau2']) / prec
    raw = (sum(y for _, y in e['prev']) / len(e['prev'])) if e['prev'] else 0.0
    return m, 1.0 / math.sqrt(prec), raw


def attach(races, entries, prior):
    """各馬に eb_m・eb_s・raw を付け、x の末尾に EB_FEATURES を足した xe を作る。"""
    for rc in races:
        for r in rc['rows']:
            e = entries[rc['key'] + (r['no'],)]
            m, s, raw = posterior(e, prior)
            r['eb_m'], r['eb_s'], r['raw'], r['n_prev'] = m, s, raw, len(e['prev'])
            r['xf'] = list(r['x'])
            r['xe'] = list(r['x']) + [m, math.log(s)]


def _use(races, which):
    for rc in races:
        for r in rc['rows']:
            r['x'] = r[which]


def score_simple(rc, kind):
    if kind == 'EB':
        return np.array([r['eb_m'] for r in rc['rows']])
    if kind == 'RAW':
        return np.array([r['raw'] for r in rc['rows']])
    return ltr_nar.scores(rc, 'POP', None)


def summarize_simple(races, kind):
    ms = [ltr_nar.race_metrics(rc, score_simple(rc, kind)) for rc in races]
    n = len(ms)
    return {'races': n, 'winner_rank': round(sum(m['winner_rank'] for m in ms) / n, 3),
            'winner_top1': round(sum(m['winner_top1'] for m in ms) / n, 4),
            'top3_in_top5': round(sum(m['top3_in_top5'] for m in ms) / n, 3),
            'second_given_winner_top4': round(sum(m['second_given_winner_top4'] for m in ms) / n, 4)}


def next_run_errors(races, entries, prior):
    """次の出走の y を 事前の平均だけ・RAW・EB で当てたときの二乗誤差と、s の較正（出走数の区分ごと）。"""
    acc = {b: defaultdict(float) for b in STARTS_BUCKETS}
    for rc in races:
        for r in rc['rows']:
            e = entries[rc['key'] + (r['no'],)]
            if e['y'] is None:
                continue
            b = next(b for b in STARTS_BUCKETS if b[0] <= r['n_prev'] <= b[1])
            mu = prior['_mu'].get(group(e['age'], r['n_prev']), 0.0)
            raw = r['raw'] if r['n_prev'] else mu
            a = acc[b]
            a['n'] += 1
            a['se_prior'] += (e['y'] - mu) ** 2
            a['se_raw'] += (e['y'] - raw) ** 2
            a['se_eb'] += (e['y'] - r['eb_m']) ** 2
            a['s'] += r['eb_s']
    out = {}
    for b, a in acc.items():
        if not a['n']:
            continue
        n = a['n']
        # 予測の幅の較正：能力の幅 s に観測の雑音 σ² を足した予測の標準偏差と、実際の誤差の RMSE を並べる
        pred_sd = math.sqrt((a['s'] / n) ** 2 + prior['sigma2'])
        out[f'{b[0]}-{b[1] if b[1] < 10 ** 6 else ""}'] = {
            'n': int(n), 'rmse_prior': round(math.sqrt(a['se_prior'] / n), 4), 'rmse_raw': round(math.sqrt(a['se_raw'] / n), 4),
            'rmse_eb': round(math.sqrt(a['se_eb'] / n), 4), 'mean_s': round(a['s'] / n, 4), 'pred_sd': round(pred_sd, 4)}
    return out


def is_2yo(rc):
    return all(r['age'] == 2 for r in rc['rows'])


def _boot(da, db, n_boot=2000, seed=7):
    diff = np.array(da, dtype=float) - np.array(db, dtype=float)
    rng = np.random.default_rng(seed)
    bs = [diff[rng.integers(0, len(diff), len(diff))].mean() for _ in range(n_boot)]
    return round(float(diff.mean()), 3), round(float(np.percentile(bs, 5)), 3), round(float(np.percentile(bs, 95)), 3)


def run(root):
    rl, hl = ksdf_nar.read_zips(root)
    entries = history(hl)
    allr = ltr_nar.build(rl, hl)
    main = [rc for rc in allr if rc['key'][0] <= ltr_nar.END]
    sp = ksdf_nar.split3(main)
    c1 = sp['confirm'][0]['key'][0]
    prior = fit_prior(entries, ltr_nar.START, c1)
    attach(allr, entries, prior)
    # FUND の材料は (f) と同じ標準化（探索の期間）。EB の2列も探索の期間で標準化する。
    for which in ('xf', 'xe'):
        _use(allr, which)
        mu, sd = ltr_nar.standardize(sp['explore'])
        for rc in allr:
            for r in rc['rows']:
                r[which + '_std'] = list((np.array(r[which]) - mu) / sd)
    res = {'defined_at': DEFINED_AT, 'half_life': HALF_LIFE, 'n': {k: len(v) for k, v in sp.items()},
           'prior': {k: (round(v, 5) if isinstance(v, float) else v) for k, v in prior.items() if not k.startswith('_')},
           'select': {}, 'ridge': {}}
    B = {}
    train = sp['explore'] + sp['confirm']
    for kind, which in (('FUND', 'xf_std'), ('FUNDEB', 'xe_std'), ('MKT', 'xf_std'), ('MKTEB', 'xe_std')):
        _use(allr, which)
        base = 'MKT' if kind.startswith('MKT') else 'FUND'
        ll = {}
        for lam in ltr_nar.RIDGES:
            b = ltr_nar.fit_pl(sp['explore'], base, lam)
            ll[lam] = sum(ltr_nar.winner_loglik(rc, base, b) for rc in sp['confirm']) / len(sp['confirm'])
        lam = max(ll, key=ll.get)
        res['select'][kind] = {str(k): round(v, 4) for k, v in ll.items()}
        res['ridge'][kind] = lam
        B[kind] = (base, which, ltr_nar.fit_pl(train, base, lam))
    if True:
        _use(allr, 'xe_std')
        res['coef_eb_in_fundeb'] = {f: round(float(v), 3) for f, v in zip(EB_FEATURES, B['FUNDEB'][2][-2:])}

    def metrics(races, kind):
        if kind in B:
            base, which, b = B[kind]
            _use(races, which)
            return [ltr_nar.race_metrics(rc, ltr_nar.scores(rc, base, b)) for rc in races]
        return [ltr_nar.race_metrics(rc, score_simple(rc, kind)) for rc in races]

    def loglik(races, kind):
        base, which, b = B[kind]
        _use(races, which)
        return [ltr_nar.winner_loglik(rc, base, b) for rc in races]

    def table(races):
        out = {}
        for kind in ('POP', 'RAW', 'EB', 'FUND', 'FUNDEB', 'MKT', 'MKTEB'):
            ms = metrics(races, kind)
            n = len(ms)
            row = {'races': n, 'winner_rank': round(sum(m['winner_rank'] for m in ms) / n, 3),
                   'winner_top1': round(sum(m['winner_top1'] for m in ms) / n, 4),
                   'top3_in_top5': round(sum(m['top3_in_top5'] for m in ms) / n, 3),
                   'second_given_winner_top4': round(sum(m['second_given_winner_top4'] for m in ms) / n, 4),
                   'ex2_false_rate': round(sum(m['ex2_bad'] for m in ms) / (2 * n), 4)}
            if kind in B:
                row['winner_loglik'] = round(sum(loglik(races, kind)) / n, 4)
            out[kind] = row
        return out

    hold = sp['hold']
    hold2 = [rc for rc in hold if is_2yo(rc)]
    res['hold'] = table(hold)
    res['hold_2yo'] = table(hold2) if hold2 else {}
    res['diff'] = {}
    for name, races in (('hold', hold), ('hold_2yo', hold2)):
        if not races:
            continue
        for a, b in (('FUNDEB', 'FUND'), ('MKTEB', 'MKT'), ('EB', 'RAW')):
            ra = [m['winner_rank'] for m in metrics(races, a)]
            rb = [m['winner_rank'] for m in metrics(races, b)]
            res['diff'][f'{name} {a}-{b} winner_rank'] = _boot(ra, rb)
            if a in B and b in B:
                res['diff'][f'{name} {a}-{b} winner_loglik'] = _boot(loglik(races, a), loglik(races, b))
    res['next_run_hold'] = next_run_errors(hold, entries, prior)
    res['next_run_hold_2yo'] = next_run_errors(hold2, entries, prior)
    res['fingerprint'] = {'prior_train': [ltr_nar.START, c1], 'sigma2': round(prior['sigma2'], 6), 'tau2': round(prior['tau2'], 6),
                          'mu': prior['mu'], 'half_life': HALF_LIFE}
    return res


if __name__ == '__main__':
    import json
    print(json.dumps(run(sys.argv[1]), ensure_ascii=False, indent=1))
