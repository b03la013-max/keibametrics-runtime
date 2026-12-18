"""KSDF-BAN (p)：NAR 公式の過去成績（帯広 2023-04〜2026-11-20）で組の依存を調べる（記録のみ・探索仮説）。

ksdf_probe.py と同じ問い（1〜3着の組に、各馬の強さだけでは説明できない依存があるか）を数千Rで見る。
ここの定義（属性・方向つき属性・期間の分割・判定の規則）は集計の前に固定した（DEFINED_AT）。結果を見てから足さない。
- 元データ：Owner が置いた NAR 公式の月次 ZIP（非公開リポジトリ nar_official）。このリポジトリには属性ごとの件数と比だけを書く。
- オッズは無いので強さは人気から出す。基準は2つ。
  B0：人気だけ（勝ち馬から推定）の Plackett-Luce。
  B1：人気＋その馬だけの属性（SOLO）＋2着・3着の段の割引（λ2・λ3）。係数は探索期間だけで推定する。
  B0 で外れて B1 で消えるものは「組の依存」ではなく、その馬ひとりの属性か2・3着の割引の効果。判定は B1 で行う。
- 期待数と分散は順序つき3頭の全列挙で正確に出す（同じレースの中の組どうしの相関も分散に入る）。
本番の予想・券面・昇格判定には使わない。
"""
import csv
import io
import itertools
import math
import pathlib
import re
import sys
import zipfile

import numpy as np

DEFINED_AT = '2026-12-18T19:24:00+09:00'
START, END = '20230401', '20261120'   # 最初の3か月は前走を作るための助走。11/21 以降は 141R の探索（ksdf_probe）で使ったので入れない
ALPHA = 0.05
POP_MAX = 10
SOLO = ('light', 'load_rel10', 'jockey_change', 'female', 'lane10', 'prev_top3', 'prev_fin_rel', 'first_run', 'rest_long')
# 対称な組の属性（11）：2頭とも3着以内の実数/期待数
PAIR = ('load_gap_ge20', 'same_load', 'both_light', 'same_trainer', 'same_owner', 'same_sire', 'both_jockey_change',
        'adjacent_gate', 'same_last_race', 'fav_with_longshot', 'both_top3_pop')
# 方向つきの属性（4）：A が勝ったときの B の2・3着と、B が勝ったときの A の2・3着の、実数/期待数の差
DIRECTED = ('heavier_lighter20', 'fav_longshot', 'inner_outer_adjacent', 'kept_changed_jockey')
N_TESTS = len(PAIR) + len(DIRECTED)


def _int(s):
    s = re.sub(r'[^\d]', '', s or '')
    return int(s) if s else None


def read_zips(root):
    """帯広の行だけ。(レース行, 馬行) の dict のリスト。"""
    rl, hl = [], []
    for z in sorted(pathlib.Path(root).glob('*_race.zip')):
        with zipfile.ZipFile(z) as f:
            for n in f.namelist():
                if 'payback' in n:
                    continue
                b = f.read(n)
                try:
                    t = b.decode('utf-8-sig')
                except UnicodeDecodeError:
                    t = b.decode('cp932')
                (rl if 'racelist' in n else hl).extend(
                    r for r in csv.DictReader(io.StringIO(t)) if (r.get('競馬場') or '').startswith('帯広'))
    return rl, hl


def build(hl, start=START, end=END):
    """馬行 → レースのリスト。前走の値は厳密に前の日付だけから作る。1〜3着が1頭ずつ決まらない（同着など）レースは除く。"""
    by = {}
    for h in hl:
        by.setdefault((h['競走年月日'], _int(h['レース番号'])), []).append(h)
    last, out = {}, []
    for day, grp in itertools.groupby(sorted(by), key=lambda k: k[0]):
        pending = []
        for key in grp:
            rows = []
            for h in by[key]:
                pop, load = _int(h.get('人気')), _int(h.get('負担重量'))
                if not pop or not load:      # 取消・除外
                    continue
                rows.append({'no': _int(h['馬番']), 'pop': pop, 'load': load, 'fin': _int(h.get('着順')),
                             'jockey': h.get('騎手名'), 'trainer': h.get('調教師'), 'owner': h.get('馬主氏名'),
                             'sire': h.get('父馬名'), 'female': h.get('性') == '牝', 'name': h['馬名'],
                             'prev': last.get(h['馬名'])})
            rows.sort(key=lambda r: r['no'])
            n = len(rows)
            for r in rows:
                if r['fin']:
                    pending.append((r['name'], {'key': key, 'fin': r['fin'], 'n': n, 'jockey': r['jockey']}))
            top = [[i for i, r in enumerate(rows) if r['fin'] == k] for k in (1, 2, 3)]
            if start <= day <= end and n >= 5 and all(len(t) == 1 for t in top):
                mx = max(r['load'] for r in rows)
                for r in rows:
                    p = r['prev']
                    r['light'] = r['load'] <= mx - 10
                    r['changed'] = bool(p and p['jockey'] != r['jockey'])
                    gap = _days(p['key'][0], day) if p else 0
                    r['x'] = [float(r['light']), (r['load'] - mx) / 10.0, float(r['changed']), float(r['female']), r['no'] / 10.0,
                              float(bool(p and p['fin'] <= 3)), (p['fin'] / p['n'] - 0.5) if p else 0.0, float(not p), float(gap > 45)]
                out.append({'key': key, 'rows': rows, 'top': [t[0] for t in top]})
        for name, v in pending:
            last[name] = v
    return out


def _days(a, b):
    from datetime import date
    f = lambda s: date(int(s[:4]), int(s[4:6]), int(s[6:]))  # noqa: E731
    return (f(b) - f(a)).days


def split3(rs):
    """開催日の境目で時間順に3等分（探索・確認・保留）。"""
    days = [r['key'][0] for r in rs]
    c1, c2 = days[len(rs) // 3], days[2 * len(rs) // 3]
    return {'explore': [r for r in rs if r['key'][0] < c1], 'confirm': [r for r in rs if c1 <= r['key'][0] < c2],
            'hold': [r for r in rs if r['key'][0] >= c2]}


def _design(rc, solo):
    X = np.zeros((len(rc['rows']), POP_MAX - 1 + (len(SOLO) if solo else 0)))
    for i, r in enumerate(rc['rows']):
        p = min(r['pop'], POP_MAX)
        if p > 1:
            X[i, p - 2] = 1.0
        if solo:
            X[i, POP_MAX - 1:] = r['x']
    return X


def _newton(rs, solo, lam, stages, beta=None, ridge=1.0):
    D = [(_design(rc, solo), rc['top']) for rc in rs]
    beta = np.zeros(D[0][0].shape[1]) if beta is None else beta
    for _ in range(30):
        g, H, ll = -ridge * beta, ridge * np.eye(len(beta)), -0.5 * ridge * beta @ beta
        for X, top in D:
            left = np.ones(len(X), bool)
            for s in range(stages):
                Z = lam[s] * X[left]
                u = Z @ beta
                p = np.exp(u - u.max())
                p /= p.sum()
                w = lam[s] * X[top[s]]
                m = p @ Z
                g = g + w - m
                H = H + (Z * p[:, None]).T @ Z - np.outer(m, m)
                ll += math.log(p[np.flatnonzero(left).tolist().index(top[s])])
                left[top[s]] = False
        step = np.linalg.solve(H, g)
        beta = beta + step
        if np.abs(step).max() < 1e-6:
            break
    return beta, ll


def fit(rs, solo):
    """B0（solo=False：勝ち馬だけ、λ=1）／B1（solo=True：1〜3着、λ2・λ3 は格子から最大尤度）。"""
    if not solo:
        return {'beta': _newton(rs, False, (1, 1, 1), 1)[0], 'lam': (1.0, 1.0, 1.0), 'solo': False}
    lam, beta = [1.0, 1.0, 1.0], None
    for _ in range(3):
        beta, _ = _newton(rs, True, lam, 3, beta)
        for s in (1, 2):
            def ll(v):
                t = 0.0
                for rc in rs:
                    u = v * (_design(rc, True) @ beta)
                    for q in range(s):
                        u[rc['top'][q]] = -np.inf
                    m = u.max()
                    t += u[rc['top'][s]] - m - math.log(np.exp(u - m).sum())
                return t
            lam[s] = max(np.arange(0.4, 1.21, 0.05), key=ll)
    return {'beta': beta, 'lam': tuple(float(v) for v in lam), 'solo': True}


def triple_probs(rc, model):
    """順序つき3頭の確率（n×n×n）。"""
    return triple_probs_from(_design(rc, model['solo']) @ model['beta'], model['lam'])


def triple_probs_from(u, lam):
    n = len(u)
    e = [np.exp(v * (u - u.max())) for v in lam]
    off = 1 - np.eye(n)
    p1 = e[0] / e[0].sum()
    p2 = e[1][None, :] * off / (e[1].sum() - e[1])[:, None]
    d3 = e[2].sum() - e[2][:, None] - e[2][None, :]
    m = off[:, :, None] * off[:, None, :] * off[None, :, :]
    return p1[:, None, None] * p2[:, :, None] * e[2][None, None, :] / np.where(off > 0, d3, 1)[:, :, None] * m


def pair_matrix(rows, name):
    """PAIR は対称の 0/1 行列、DIRECTED は [A, B]=1（A→B の向き）の行列。発走前の値だけ。"""
    n = len(rows)
    M = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            a, b = rows[i], rows[j]
            lp = a['prev'] and b['prev']
            M[i, j] = {
                'load_gap_ge20': lambda: abs(a['load'] - b['load']) >= 20,
                'same_load': lambda: a['load'] == b['load'],
                'both_light': lambda: a['light'] and b['light'],
                'same_trainer': lambda: a['trainer'] == b['trainer'],
                'same_owner': lambda: a['owner'] == b['owner'],
                'same_sire': lambda: a['sire'] == b['sire'],
                'both_jockey_change': lambda: a['changed'] and b['changed'],
                'adjacent_gate': lambda: abs(i - j) == 1,
                'same_last_race': lambda: bool(lp) and a['prev']['key'] == b['prev']['key'],
                'fav_with_longshot': lambda: min(a['pop'], b['pop']) == 1 and max(a['pop'], b['pop']) >= 7,
                'both_top3_pop': lambda: a['pop'] <= 3 and b['pop'] <= 3,
                'heavier_lighter20': lambda: a['load'] - b['load'] >= 20,
                'fav_longshot': lambda: a['pop'] == 1 and b['pop'] >= 7,
                'inner_outer_adjacent': lambda: j - i == 1,
                'kept_changed_jockey': lambda: bool(lp) and not a['changed'] and b['changed'],
            }[name]()
    return M


def tally(rs, model):
    """属性ごとに [実数, 期待数, 分散]。方向つきは [A勝ち・B勝ち の実数/期待, 差の共分散込みの分散]。"""
    P = {k: np.zeros(3) for k in PAIR}
    Q = {k: np.zeros(7) for k in DIRECTED}
    for rc in rs:
        T = triple_probs(rc, model)
        i, j, k = rc['top']
        for name in PAIR:
            M = pair_matrix(rc['rows'], name)
            if not M.any():
                continue
            S = M[:, :, None] + M[:, None, :] + M[None, :, :]
            m = (T * S).sum()
            P[name] += (S[i, j, k], m, (T * S * S).sum() - m * m)
        for name in DIRECTED:
            M = pair_matrix(rc['rows'], name)
            if not M.any():
                continue
            A = np.broadcast_to(M[:, :, None] + M[:, None, :], T.shape)          # 1着が A 側で B が2・3着
            B = np.broadcast_to(M.T[:, :, None] + M.T[:, None, :], T.shape)      # 1着が B 側で A が2・3着
            ea, eb = (T * A).sum(), (T * B).sum()
            Q[name] += (A[i, j, k], ea, (T * A * A).sum() - ea ** 2, B[i, j, k], eb, (T * B * B).sum() - eb ** 2,
                        (T * A * B).sum() - ea * eb)
    out = {}
    for name, (o, e, v) in P.items():
        out[name] = {'obs': int(o), 'exp': e, 'ratio': o / e if e else None, 'z': (o - e) / math.sqrt(v) if v > 0 else 0.0}
    for name, (oa, ea, va, ob, eb, vb, cab) in Q.items():
        if not ea or not eb:
            out[name] = {'obs': 0, 'exp': 0.0, 'ratio': None, 'z': 0.0}
            continue
        var = va / ea ** 2 + vb / eb ** 2 - 2 * cab / (ea * eb)
        out[name] = {'obs': (int(oa), int(ob)), 'exp': (ea, eb), 'ratio': (oa / ea) / (ob / eb) if ob else None,
                     'z': (oa / ea - ob / eb) / math.sqrt(var)}
    return out


def p_one(z):
    return 0.5 * math.erfc(z / math.sqrt(2))


def judge(tallies):
    """固定した判定：向きは探索期間で決める → 確認期間で片側 p を BH（15検定、FDR 5%）→ 通ったものだけ保留期間で片側 5%÷本数。"""
    sign = {k: (1 if v['z'] >= 0 else -1) for k, v in tallies['explore'].items()}
    pc = sorted((p_one(sign[k] * tallies['confirm'][k]['z']), k) for k in sign)
    cut = max([i for i, (p, _) in enumerate(pc, 1) if p <= ALPHA * i / len(pc)], default=0)
    confirmed = [k for _, k in pc[:cut]]
    held = [k for k in confirmed if p_one(sign[k] * tallies['hold'][k]['z']) <= ALPHA / len(confirmed)]
    return {'confirmed': confirmed, 'reproduced': held}


def table(res):
    lines = ['| 組の属性 | 基準 | 探索 比（z） | 確認 比（z） | 保留 比（z） | 実数（3期間） |', '|---|---|---|---|---|---|']
    for k in PAIR + DIRECTED:
        for b in ('B0', 'B1'):
            t = [res[b][h][k] for h in ('explore', 'confirm', 'hold')]
            f = lambda d: '－' if d['ratio'] is None else f"{d['ratio']:.3f}（{d['z']:+.1f}）"  # noqa: E731
            lines.append(f"| {k} | {b} | " + ' | '.join(f(d) for d in t) + ' | ' + '・'.join(str(d['obs']) for d in t) + ' |')
    return '\n'.join(lines)


def run(root):
    parts = split3(build(read_zips(root)[1]))
    res, models = {}, {}
    for b, solo in (('B0', False), ('B1', True)):
        models[b] = fit(parts['explore'], solo)
        res[b] = {h: tally(rs, models[b]) for h, rs in parts.items()}
    return parts, models, res


if __name__ == '__main__':
    parts, models, res = run(sys.argv[1])
    print('定義', DEFINED_AT, {h: (len(v), v[0]['key'][0], v[-1]['key'][0]) for h, v in parts.items()})
    print('B1 λ', models['B1']['lam'], dict(zip(SOLO, models['B1']['beta'][POP_MAX - 1:].round(3).tolist())))
    print(table(res))
    for b in ('B0', 'B1'):
        print(b, judge(res[b]))
