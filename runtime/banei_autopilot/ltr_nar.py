"""(f) 独立した順位学習（LTR-BAN）：NAR 公式の過去成績（帯広）だけで、発走前に分かる情報から順位を学ぶ（記録のみ・事後研究）。

開催の無い日の作業 (f)。本番の指数とは別に作る「独立したモデル」で、情報が足りないのか、算式・合成の問題なのかを切り分ける。
- 元データ：非公開リポジトリ nar_official の月次 ZIP（ksdf_nar.read_zips）。このリポジトリには集計の数だけを書く。
- 特徴量（FEATURES）・期間の分割・正則化の候補・評価の指標は、集計の前にここで固定した（DEFINED_AT）。結果を見てから足さない。
  前走などの値は、そのレースの日付より厳密に前の日の結果だけから作る（同じ日の前のレースも使わない）。
  人気・オッズ・結果・発走後の情報（タイム・着差・上がり）はそのレースの分を入れない。人気は MKT（市場を足した版）にだけ入れる。
- 期間：ksdf_nar と同じ 2023-04-01〜2026-11-20 を開催日の境目で時間順に3等分（学習・検証・保留）。正則化は検証で1回だけ選び、
  学習＋検証で推定し直して保留で1回だけ評価する（保留は KSDF の隣の組の検証で一度見ている。順位学習としては初めて）。
  2026-11-21〜11-30 は本番の記録（公開の R*.json）と同じレースで並べる「本番との比較」に使う。
- モデル：
  FUND  発走前の材料だけの Plackett-Luce（1〜3着の段、共通の係数、リッジ）。独立したモデル。
  MKT   FUND＋人気（1〜10番人気のダミー）。市場と足したときに残る情報を見る。
  POP   人気の順（推定なし）。
  NOT3  3着以内に来ないことを当てるロジスティック回帰（FUND の材料＋頭数）。正方向の FUND の順位の反転と誤除外を比べる。
本番の予想・券面・昇格判定には使わない。確率・期待値は表示しない（内部の順位の比較だけ）。
"""
import json
import unicodedata
import math
import sys
from collections import defaultdict, deque
from pathlib import Path

import numpy as np

import ksdf_nar

DEFINED_AT = '2026-12-23T19:55:00+09:00'
START, END = ksdf_nar.START, ksdf_nar.END
OVERLAP = ('20261121', '20261130')          # 本番の記録と重なる期間（NAR の月次 ZIP の最後まで）
RIDGES = (0.3, 3.0, 30.0)                   # 検証で1回だけ選ぶ
STAGES = 3
POP_MAX = ksdf_nar.POP_MAX
EXCLUDE_K = (2, 3)                          # 来ない馬：各レースの下から K 頭を外したときの誤除外
FEATURES = (
    'load_rel10',      # (負担重量−そのレースの最重量)/10
    'load_chg10',      # 前走からの負担重量の増減/10（初出走は0）
    'hw_rel100',       # (馬体重−そのレースの平均)/100（発走前の発表値）
    'hw_chg10',        # 馬体重の増減/10
    'age2',            # 2歳
    'female',
    'gate10',          # 馬番/10
    'log_starts',      # log(1＋出走数)（このデータの中で数えた）
    'first_run',
    'prev_fin_rel',    # 前走の着順/頭数−0.5
    'avg5_fin_rel',    # 直近5走の（着順/頭数−0.5）の縮小平均（÷(走数＋2)）
    'top3_rate10',     # 直近10走の3着内率の縮小値（事前 0.3、重み2）−0.3
    'win_rate',        # 通算勝率の縮小値（事前 0.1、重み3）−0.1
    'prev_behind10',   # 前走の勝ち馬とのタイム差（秒、60で頭打ち）/10
    'avg3_behind10',   # 直近3走の同じ値の平均
    'log_gap',         # log(前走からの日数/14)（初出走は0）
    'rest_long',       # 前走から46日以上
    'jockey_top3',     # 騎手の直近365日の3着内率の縮小値（事前 0.3、重み20）−0.3
    'trainer_top3',    # 調教師の同じ値
    'jockey_change',   # 前走と騎手が違う
    'moist_x_load',    # (水分−1.8)×load_rel10
    'moist_x_hw',      # (水分−1.8)×hw_rel100
)
NF = len(FEATURES)


def _f(s):
    try:
        return float(str(s).replace('+', '').strip())
    except (TypeError, ValueError):
        return None


def parse_time(s):
    """'1583' → 118.3 秒（分・秒・1/10秒）。読めなければ None。"""
    s = ''.join(ch for ch in str(s or '') if ch.isdigit())
    if len(s) < 3:
        return None
    return int(s[:-3] or 0) * 60 + int(s[-3:]) / 10.0


def _shrunk(hits, n, prior, weight):
    return (hits + prior * weight) / (n + weight) - prior


def build(rl, hl, start=START, end=OVERLAP[1]):
    """レースのリスト。各馬の x は FEATURES の順の値。前の値は厳密に前の日付の結果だけから作る。"""
    moist = {}
    for r in rl:
        moist[(r['競走年月日'], ksdf_nar._int(r['レース番号']))] = _f(r.get('馬場'))
    by = defaultdict(list)
    for h in hl:
        by[(h['競走年月日'], ksdf_nar._int(h['レース番号']))].append(h)
    hist = defaultdict(list)                     # 馬名 → [{day, fin_rel, top3, win, behind, load, jockey}]
    jock, trn = defaultdict(deque), defaultdict(deque)   # 名前 → deque[(day, top3)]
    out = []
    jsum, tsum = defaultdict(lambda: [0, 0]), defaultdict(lambda: [0, 0])   # 名前 → [3着内, 騎乗数]（直近365日）
    for day in sorted({k[0] for k in by}):
        for dq, sm in ((jock, jsum), (trn, tsum)):
            for name, q in dq.items():
                while q and ksdf_nar._days(q[0][0], day) > 365:
                    _, t0 = q.popleft()
                    sm[name][0] -= t0
                    sm[name][1] -= 1
        pending = []
        for key in sorted(k for k in by if k[0] == day):
            rows = []
            for h in by[key]:
                pop, load = ksdf_nar._int(h.get('人気')), ksdf_nar._int(h.get('負担重量'))
                if not pop or not load:
                    continue
                rows.append({'no': ksdf_nar._int(h['馬番']), 'pop': pop, 'load': load, 'fin': ksdf_nar._int(h.get('着順')),
                             'name': h['馬名'], 'jockey': h.get('騎手名'), 'trainer': h.get('調教師'),
                             'female': h.get('性') == '牝', 'age': ksdf_nar._int(h.get('齢')),
                             'hw': _f(h.get('馬体重')), 'hwc': _f(h.get('馬体重増減')), 'time': parse_time(h.get('タイム'))})
            rows.sort(key=lambda r: r['no'])
            n = len(rows)
            wt = [r['time'] for r in rows if r['fin'] == 1 and r['time']]
            for r in rows:
                if r['fin']:
                    pending.append((r, n, (r['time'] - wt[0]) if (wt and r['time']) else None))
            top = [[i for i, r in enumerate(rows) if r['fin'] == k] for k in (1, 2, 3)]
            if not (start <= day <= end and n >= 5 and all(len(t) == 1 for t in top)):
                continue
            mx = max(r['load'] for r in rows)
            hws = [r['hw'] for r in rows if r['hw']]
            mhw = sum(hws) / len(hws) if hws else None
            m = moist.get(key)
            mc = (m - 1.8) if m is not None else 0.0
            for r in rows:
                H = hist[r['name']]
                p = H[-1] if H else None
                gap = ksdf_nar._days(p['day'], day) if p else None
                b3 = [x['behind'] for x in H[-3:] if x['behind'] is not None]
                l5, l10 = H[-5:], H[-10:]
                load_rel = (r['load'] - mx) / 10.0
                hw_rel = ((r['hw'] - mhw) / 100.0) if (r['hw'] and mhw) else 0.0
                jq, tq = jsum[r['jockey']], tsum[r['trainer']]
                r['x'] = [load_rel, ((r['load'] - p['load']) / 10.0) if p else 0.0, hw_rel, (r['hwc'] or 0.0) / 10.0,
                          float(r['age'] == 2), float(r['female']), r['no'] / 10.0, math.log1p(len(H)), float(not H),
                          (p['fin_rel'] - 0.5) if p else 0.0,
                          sum(x['fin_rel'] - 0.5 for x in l5) / (len(l5) + 2),
                          _shrunk(sum(x['top3'] for x in l10), len(l10), 0.3, 2),
                          _shrunk(sum(x['win'] for x in H), len(H), 0.1, 3),
                          (min(p['behind'], 60.0) / 10.0) if (p and p['behind'] is not None) else 0.0,
                          (sum(min(b, 60.0) for b in b3) / len(b3) / 10.0) if b3 else 0.0,
                          math.log(max(gap, 1) / 14.0) if p else 0.0, float(bool(gap and gap > 45)),
                          _shrunk(jq[0], jq[1], 0.3, 20), _shrunk(tq[0], tq[1], 0.3, 20),
                          float(bool(p and p['jockey'] != r['jockey'])), mc * load_rel, mc * hw_rel]
            out.append({'key': key, 'rows': rows, 'top': [t[0] for t in top], 'moist': m})
        for r, n, behind in pending:
            hist[r['name']].append({'day': day, 'fin_rel': r['fin'] / n, 'top3': r['fin'] <= 3, 'win': r['fin'] == 1,
                                    'behind': behind, 'load': r['load'], 'jockey': r['jockey']})
            for dq, sm, name in ((jock, jsum, r['jockey']), (trn, tsum, r['trainer'])):
                dq[name].append((day, int(r['fin'] <= 3)))
                sm[name][0] += int(r['fin'] <= 3)
                sm[name][1] += 1
    return out


def design(rc, kind):
    rows = rc['rows']
    X = np.array([r['x'] for r in rows], dtype=float)
    if kind == 'POPPL':                      # 事後の診断：人気だけの Plackett-Luce（MKT の対照）
        X = np.zeros((len(rows), 0))
    if kind in ('MKT', 'POPPL'):
        P = np.zeros((len(rows), POP_MAX - 1))
        for i, r in enumerate(rows):
            if min(r['pop'], POP_MAX) > 1:
                P[i, min(r['pop'], POP_MAX) - 2] = 1.0
        X = np.hstack([X, P])
    return X


def standardize(races):
    X = np.vstack([np.array([r['x'] for r in rc['rows']]) for rc in races])
    mu, sd = X.mean(0), X.std(0)
    sd[sd < 1e-9] = 1.0
    return mu, sd


def _apply(races, mu, sd):
    for rc in races:
        for r in rc['rows']:
            r['x'] = list((np.array(r['x']) - mu) / sd)


def fit_pl(races, kind, ridge, iters=30):
    """1〜3着の段の Plackett-Luce（共通の係数）をニュートン法で。"""
    Xs = [design(rc, kind) for rc in races]
    d = Xs[0].shape[1]
    b = np.zeros(d)
    for _ in range(iters):
        g, H = -ridge * b, -ridge * np.eye(d)
        for X, rc in zip(Xs, races):
            alive = np.ones(len(X), bool)
            u = X @ b
            for s in range(STAGES):
                idx = np.where(alive)[0]
                e = np.exp(u[idx] - u[idx].max())
                p = e / e.sum()
                Xa = X[idx]
                mean = p @ Xa
                g += X[rc['top'][s]] - mean
                H -= (Xa * p[:, None]).T @ Xa - np.outer(mean, mean)
                alive[rc['top'][s]] = False
        step = np.linalg.solve(H, g)
        b -= step
        if np.abs(step).max() < 1e-7:
            break
    return b


def fit_not3(races, ridge, iters=30):
    """3着以内に来ない（1）を当てるロジスティック回帰。材料＋切片＋log(頭数)。"""
    X = np.vstack([np.hstack([design(rc, 'FUND'), np.ones((len(rc['rows']), 1)),
                              np.full((len(rc['rows']), 1), math.log(len(rc['rows'])))]) for rc in races])
    y = np.concatenate([[0.0 if i in rc['top'] else 1.0 for i in range(len(rc['rows']))] for rc in races])
    b = np.zeros(X.shape[1])
    for _ in range(iters):
        p = 1 / (1 + np.exp(-(X @ b)))
        g = X.T @ (y - p) - ridge * b
        H = -(X * (p * (1 - p))[:, None]).T @ X - ridge * np.eye(X.shape[1])
        step = np.linalg.solve(H, g)
        b -= step
        if np.abs(step).max() < 1e-7:
            break
    return b


def scores(rc, kind, b):
    if kind == 'POP':
        return -np.array([r['pop'] for r in rc['rows']], dtype=float)
    if kind == 'NOT3':
        X = np.hstack([design(rc, 'FUND'), np.ones((len(rc['rows']), 1)), np.full((len(rc['rows']), 1), math.log(len(rc['rows'])))])
        return -(X @ b)          # 大きいほど来る
    return design(rc, kind) @ b


def winner_loglik(rc, kind, b):
    if kind == 'POP':
        return None
    u = scores(rc, kind, b)
    return float(u[rc['top'][0]] - u.max() - math.log(np.exp(u - u.max()).sum()))


def race_metrics(rc, u):
    order = list(np.argsort(-u, kind='stable'))
    w, s, t = rc['top']
    rest = [i for i in order if i != w]
    m = {'winner_rank': order.index(w) + 1, 'winner_top1': order[0] == w, 'winner_top3': order.index(w) < 3,
         'top3_in_top3': sum(1 for i in (w, s, t) if i in order[:3]),
         'top3_in_top5': sum(1 for i in (w, s, t) if i in order[:5]),
         'second_given_winner_top4': rest.index(s) < 4}   # 1着を知ったうえで2着が残りの上位4頭に入るか（P2 の代わり）
    for k in EXCLUDE_K:
        ex = order[-k:]
        bad = sum(1 for i in ex if i in (w, s, t))
        m[f'ex{k}_bad'] = bad
        m[f'ex{k}_clean'] = bad == 0
    return m


def summarize(races, kind, b):
    ms = [race_metrics(rc, scores(rc, kind, b)) for rc in races]
    n = len(ms)
    out = {'races': n, 'winner_rank': round(sum(m['winner_rank'] for m in ms) / n, 3),
           'winner_top1': round(sum(m['winner_top1'] for m in ms) / n, 4),
           'winner_top3': round(sum(m['winner_top3'] for m in ms) / n, 4),
           'top3_in_top3': round(sum(m['top3_in_top3'] for m in ms) / n, 3),
           'top3_in_top5': round(sum(m['top3_in_top5'] for m in ms) / n, 3),
           'second_given_winner_top4': round(sum(m['second_given_winner_top4'] for m in ms) / n, 4)}
    for k in EXCLUDE_K:
        out[f'ex{k}_false_rate'] = round(sum(m[f'ex{k}_bad'] for m in ms) / (k * n), 4)   # 外した馬のうち3着以内だった割合
        out[f'ex{k}_q'] = round(sum(m[f'ex{k}_clean'] for m in ms) / n, 4)              # 外した馬が全頭4着以下だったレースの割合
    if kind != 'POP' and kind != 'NOT3':
        out['winner_loglik'] = round(sum(winner_loglik(rc, kind, b) for rc in races) / n, 4)
    return out


def paired_boot(races, ka, ba, kb, bb, metric='winner_rank', n_boot=2000, seed=7):
    """レース単位のブートストラップで a−b の差の 90% 区間。"""
    da = np.array([race_metrics(rc, scores(rc, ka, ba))[metric] for rc in races], dtype=float)
    db = np.array([race_metrics(rc, scores(rc, kb, bb))[metric] for rc in races], dtype=float)
    diff = da - db
    rng = np.random.default_rng(seed)
    bs = [diff[rng.integers(0, len(diff), len(diff))].mean() for _ in range(n_boot)]
    return round(float(diff.mean()), 3), round(float(np.percentile(bs, 5)), 3), round(float(np.percentile(bs, 95)), 3)


def run(root):
    rl, hl = ksdf_nar.read_zips(root)
    allr = build(rl, hl)
    main = [rc for rc in allr if rc['key'][0] <= END]
    over = [rc for rc in allr if OVERLAP[0] <= rc['key'][0] <= OVERLAP[1]]
    sp = ksdf_nar.split3(main)
    mu, sd = standardize(sp['explore'])
    _apply(allr, mu, sd)
    res = {'defined_at': DEFINED_AT, 'n': {k: len(v) for k, v in sp.items()} | {'overlap': len(over)}, 'select': {}}
    chosen = {}
    for kind in ('FUND', 'MKT'):
        ll = {}
        for lam in RIDGES:
            b = fit_pl(sp['explore'], kind, lam)
            ll[lam] = sum(winner_loglik(rc, kind, b) for rc in sp['confirm']) / len(sp['confirm'])
        chosen[kind] = max(ll, key=ll.get)
        res['select'][kind] = {str(k): round(v, 4) for k, v in ll.items()}
    nl = {}
    for lam in RIDGES:
        b = fit_not3(sp['explore'], lam)
        nl[lam] = summarize(sp['confirm'], 'NOT3', b)['ex2_false_rate']
    chosen['NOT3'] = min(nl, key=nl.get)
    res['select']['NOT3'] = {str(k): v for k, v in nl.items()}
    res['ridge'] = {k: v for k, v in chosen.items()}
    train = sp['explore'] + sp['confirm']
    B = {'FUND': fit_pl(train, 'FUND', chosen['FUND']), 'MKT': fit_pl(train, 'MKT', chosen['MKT']),
         'NOT3': fit_not3(train, chosen['NOT3']), 'POP': None}
    res['coef_fund'] = {f: round(float(v), 3) for f, v in zip(FEATURES, B['FUND'])}
    res['fingerprint'] = {'features': FEATURES, 'train': [train[0]['key'][0], train[-1]['key'][0]], 'mu': [round(float(v), 6) for v in mu],
                          'sd': [round(float(v), 6) for v in sd], 'b_fund': [round(float(v), 6) for v in B['FUND']],
                          'b_mkt': [round(float(v), 6) for v in B['MKT']]}
    # 事後の診断（12/23、定義の固定の後に足した対照）：人気だけの PL と MKT の勝ち馬の対数尤度の差＝市場に足して残る情報
    b_pp = fit_pl(train, 'POPPL', chosen['MKT'])
    res['diag_hold_winner_loglik'] = {'POPPL': round(sum(winner_loglik(rc, 'POPPL', b_pp) for rc in sp['hold']) / len(sp['hold']), 4),
                                      'MKT': round(sum(winner_loglik(rc, 'MKT', B['MKT']) for rc in sp['hold']) / len(sp['hold']), 4),
                                      'FUND': round(sum(winner_loglik(rc, 'FUND', B['FUND']) for rc in sp['hold']) / len(sp['hold']), 4)}
    res['hold'] = {k: summarize(sp['hold'], k, B[k]) for k in ('POP', 'FUND', 'MKT', 'NOT3')}
    res['overlap'] = {k: summarize(over, k, B[k]) for k in ('POP', 'FUND', 'MKT', 'NOT3')} if over else {}
    res['hold_diff'] = {'FUND-POP winner_rank': paired_boot(sp['hold'], 'FUND', B['FUND'], 'POP', None),
                        'MKT-POP winner_rank': paired_boot(sp['hold'], 'MKT', B['MKT'], 'POP', None),
                        'MKT-POP top3_in_top5': paired_boot(sp['hold'], 'MKT', B['MKT'], 'POP', None, 'top3_in_top5'),
                        'NOT3-FUND ex2_bad': paired_boot(sp['hold'], 'NOT3', B['NOT3'], 'FUND', B['FUND'], 'ex2_bad')}
    return res, over, B


def production_compare(over, B, output_ban, *, read_audit=None):
    """2026-11-21〜30 の本番の記録（公開の R*.json の win_rank・place_rank）と同じレースで並べる。"""
    import challengers
    recs = {}
    options = {} if read_audit is None else {'read_audit': read_audit}
    for day, k, rec, res in challengers.reference_races(output_ban, **options):
        recs[(day.replace('-', ''), int(k))] = rec
    out = defaultdict(list)
    audit = defaultdict(int)
    for rc in over:
        if rc['key'] not in recs:
            audit['no_production_record'] += 1
            continue
        rec = recs[rc['key']]
        # Inspect before indexing. Do not turn a failed audit into an empty comparison.
        reasons = pair_audit_reasons(rc, rec)
        for why in reasons:
            audit[why] += 1
        if any(why in ('malformed_nar', 'malformed_prediction', 'invalid_no') for why in reasons):
            audit['held_malformed'] += 1
            continue
        erows = rec['evaluation']['rows']
        bad = _bad_rank_fields(erows)
        if bad:
            for field in bad:
                audit['invalid_' + field] += 1
            audit['held_malformed'] += 1
            continue
        ev = {r['no']: r for r in erows}
        if any(r['no'] not in ev for r in rc['rows']):
            continue
        audit['compared'] += 1
        if reasons:
            audit['compared_with_flags'] += 1
        prod_w = np.array([-ev[r['no']]['win_rank'] for r in rc['rows']], dtype=float)
        prod_p = np.array([-ev[r['no']]['place_rank'] for r in rc['rows']], dtype=float)
        for name, u in (('PROD_WIN', prod_w), ('PROD_PLACE', prod_p), ('POP', scores(rc, 'POP', None)),
                        ('FUND', scores(rc, 'FUND', B['FUND'])), ('MKT', scores(rc, 'MKT', B['MKT'])),
                        ('NOT3', scores(rc, 'NOT3', B['NOT3']))):
            out[name].append(race_metrics(rc, u))
    tab = {}
    for name, ms in out.items():
        n = len(ms)
        tab[name] = {'races': n, 'winner_rank': round(sum(m['winner_rank'] for m in ms) / n, 3),
                     'winner_top1': sum(m['winner_top1'] for m in ms), 'top3_in_top5': round(sum(m['top3_in_top5'] for m in ms) / n, 3),
                     'second_given_winner_top4': sum(m['second_given_winner_top4'] for m in ms),
                     'ex2_false_rate': round(sum(m['ex2_bad'] for m in ms) / (2 * n), 4), 'ex2_q': round(sum(m['ex2_clean'] for m in ms) / n, 4)}
    # 記録のみ（BAN023 P0、2026-12-27）：比較は従来どおり片方向の包含で行い、両方向の不一致を理由別に数える。
    tab['_pair_audit'] = dict(sorted(audit.items()))
    return tab


def _audit_load(value):
    """Compare integer kg including the exact decimal form. No rounding or truncation."""
    import re
    if type(value) is int:
        return value if value > 0 else None
    if type(value) is float:
        return int(value) if value.is_integer() and value > 0 else None
    if type(value) is str:
        # A malformed or arbitrarily long string must not stop a record-only report.
        m = re.fullmatch(r'([0-9]{1,12})(?:\.0+)?', value.strip())
        if m and int(m[1]) > 0:
            return int(m[1])
    return None


def _audit_name(row):
    s = row.get('name')
    return unicodedata.normalize('NFC', s.strip()) if type(s) is str else ''


def _field_rows(source):
    rows = source.get('rows') if isinstance(source, dict) else None
    if not isinstance(rows, list) or not rows or not all(isinstance(r, dict) for r in rows):
        return None
    return rows


def _bad_rank_fields(rows):
    # engine assigns one distinct positive integer per place, including observations outside the NAR side.
    invalid = []
    for field in ('win_rank', 'place_rank'):
        ranks = [r.get(field) for r in rows]
        if (any(type(rank) is not int or not 1 <= rank <= len(rows) for rank in ranks)
                or len(set(ranks)) != len(rows)):
            invalid.append(field)
    return invalid


def pair_audit_reasons(rc, rec):
    """NAR 側の rows と保存予想（rec['evaluation']['rows']）の対応の不一致理由（記録のみ。比較・推論・昇格には使わない）。
    BAN023 P0：従来の比較は NAR 側の馬番が予想側に含まれるかだけを見るため、予想側だけの馬・重複・別馬が通り得る。"""
    nrows = _field_rows(rc)
    erows = _field_rows(rec.get('evaluation') if isinstance(rec, dict) else None)
    why = []
    if nrows is None:
        why.append('malformed_nar')
    if erows is None:
        why.append('malformed_prediction')
    if why:
        return why
    nn = [r.get('no') for r in nrows]
    en = [r.get('no') for r in erows]
    if any(type(n) is not int or not 1 <= n <= POP_MAX for n in nn + en):
        return ['invalid_no']
    if len(set(nn)) != len(nn):
        why.append('dup_no_nar')
    if len(set(en)) != len(en):
        why.append('dup_no_prediction')
    ev = {r.get('no'): r for r in erows}
    if any(n not in ev for n in nn):
        why.append('missing_in_prediction')
    if set(en) - set(nn):
        why.append('extra_in_prediction')
    for rows in (rc['rows'], erows):
        names = {}
        for r in rows:
            key = _audit_name(r)
            if not key:
                if 'missing_name' not in why:
                    why.append('missing_name')
            elif names.setdefault(key, r['no']) != r['no'] and 'ambiguous_name' not in why:
                why.append('ambiguous_name')
            if _audit_load(r.get('load')) is None and 'invalid_load' not in why:
                why.append('invalid_load')
    for r in rc['rows']:
        e = ev.get(r['no'])
        if e is None:
            continue
        a, b = _audit_name(r), _audit_name(e)
        if a and b and a != b and 'name_mismatch' not in why:
            why.append('name_mismatch')
        a, b = _audit_load(r.get('load')), _audit_load(e.get('load'))
        if a is not None and b is not None and a != b and 'load_mismatch' not in why:
            why.append('load_mismatch')
    return why


if __name__ == '__main__':
    res, over, B = run(sys.argv[1])
    if len(sys.argv) > 2:
        res['production'] = production_compare(over, B, sys.argv[2])
    print(json.dumps(res, ensure_ascii=False, indent=1, default=lambda o: o.item()))
