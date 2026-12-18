"""KSDF-BAN (p) の続き：隣どうしの馬番の組の依存を、配当と券面で調べる（記録のみ。本番・影の候補・昇格判定には使わない）。

1. payout_study：NAR 帯広の払戻で「隣を含む組を全部買う」と「含まない組を全部買う」の回収率を比べる（市場が織り込んでいるか）。
2. adjacent_exacta：券面の案 ADJ_EXACTA。弱い三連複（それが支える三連単ごと）を外し、空いた点を隣どうしの馬単（W→P2）へ回す。
   点数は変わらない。K=6 は探索期間だけで決めた（2026-12-18）。
3. nar_sim：人気順を順位の代わりにした本番の券の型（tickets.compile_race）で、2. の入れ替えの前後を比べる。
4. production_study：本番の凍結済みの券面に 2. を当てる。FORWARD_FROM 以降のレースだけが前向き（それより前は結果既知の参考値）。
"""
import itertools
import json
import pathlib
import sys
import zipfile
import csv
import io
import math

import numpy as np

import ksdf_nar
import tickets

K = 6
DEFINED_AT = '2026-12-18T19:32:00+09:00'
FORWARD_FROM = '2026-12-19'
PAY_COL = {'馬複': '馬複払戻金（円）', '馬単': '馬単払戻金（円）', '３連複': '３連複払戻金（円）', '３連単': '３連単払戻金（円）'}


def _v(r, c):
    return ksdf_nar._int(r.get(c)) or 0


def paybacks(root):
    out = {}
    for z in sorted(pathlib.Path(root).glob('*_race.zip')):
        with zipfile.ZipFile(z) as f:
            for n in f.namelist():
                if 'payback' not in n:
                    continue
                b = f.read(n)
                try:
                    t = b.decode('utf-8-sig')
                except UnicodeDecodeError:
                    t = b.decode('cp932')
                for r in csv.DictReader(io.StringIO(t)):
                    if (r.get('競馬場') or '').startswith('帯広'):
                        out[(r['競走年月日'], _v(r, 'レース番号'))] = r
    return out


def boot90(day_values, seed=1, n=2000):
    """開催日の塊で合計を引き直した 90% 区間。"""
    A = np.array(list(day_values.values()), float)
    s = A[np.random.default_rng(seed).integers(0, len(A), (n, len(A)))].sum(1)
    return float(np.percentile(s, 5)), float(np.percentile(s, 95))


def payout_study(rs, pb, pop_max=99):
    """{券種: (隣ありの回収率%, 隣なしの回収率%)}。馬複・馬単・三連単は1・2着が隣、三連複は3頭の中に隣の2頭があるか。"""
    out = {}
    for kind, col in PAY_COL.items():
        s = np.zeros(4)
        for rc in rs:
            y = _v(pb.get(rc['key']) or {}, col)
            if not y:
                continue
            idx = [i for i, x in enumerate(rc['rows']) if x['pop'] <= pop_max]
            have, n, (i, j, k) = set(idx), len(idx), rc['top']
            ap = sum(1 for q in idx if q + 1 in have)
            if kind in ('馬複', '馬単'):
                m = 2 if kind == '馬単' else 1
                na, nn, hit, inn = ap * m, n * (n - 1) // 2 * m - ap * m, abs(i - j) == 1, {i, j} <= have
            elif kind == '３連複':
                c = list(itertools.combinations(idx, 3))
                na = sum(1 for x in c if x[1] - x[0] == 1 or x[2] - x[1] == 1)
                w = sorted((i, j, k))
                nn, hit, inn = len(c) - na, w[1] - w[0] == 1 or w[2] - w[1] == 1, {i, j, k} <= have
            else:
                na = ap * 2 * (n - 2)
                nn, hit, inn = n * (n - 1) * (n - 2) - na, abs(i - j) == 1, {i, j, k} <= have
            s += (na, y * (hit and inn), nn, y * ((not hit) and inn))
        out[kind] = (s[1] / s[0], s[3] / s[2]) if s[0] and s[2] else None
    return out


def adjacent_exacta(trio, exact, rows, s3h=(), k=K, adjacent=True):
    """券面の入れ替え（点数は同じ）。rows は {馬番: 順位と役割}。穴印の馬が券面から消える三連複は外さない。
    adjacent=False は対照（隣かどうかを見ず順位の順に馬単へ替える）。→ (三連複, 三連単, 馬単)"""
    gate = {n: i for i, n in enumerate(sorted(rows))}
    W, P2 = [n for n in rows if rows[n].get('role_w')], [n for n in rows if rows[n].get('role_p2')]
    want = [(a, b) for _, a, b in sorted((rows[a]['win_rank'] + rows[b]['place_rank'], a, b) for a in W for b in P2
                                         if a != b and (not adjacent or abs(gate[a] - gate[b]) == 1))][:k]
    trio, exact, free = [tuple(sorted(t)) for t in trio], [tuple(e) for e in exact], 0
    for t in sorted(trio, key=lambda c: (-sum(rows[n]['place_rank'] for n in c), c)):
        if free >= len(want):
            break
        back = [e for e in exact if tuple(sorted(e)) == t]
        if free + 1 + len(back) > len(want) or any(h in t and sum(h in x for x in trio) == 1 for h in s3h):
            continue
        trio.remove(t)
        exact = [e for e in exact if e not in back]
        free += 1 + len(back)
    return trio, exact, want[:free]


def _pop_eval(rc, asi, aki):
    rows = [{'no': x['no'], 'win_rank': i, 'place_rank': i, 'hole_rank': i, 'pop': i, 'role_w': 'STRONG' if i <= 4 else None,
             'role_p2': 'BUY' if i <= 6 else None, 'role_p3': 'BUY' if i <= 7 else None, 'phv': False}
            for i, x in enumerate(sorted(rc['rows'], key=lambda r: r['pop']), 1)]
    return {'rows': rows, 'honmei': rows[0]['no'], 'asi': asi, 'aki': aki, 's3h': []}


def nar_sim(rs, pb, asi, aki, k=K, adjacent=True):
    """入れ替えの前後の回収率（%）・馬単だけの回収率・純収支の差と90%区間。"""
    s, days = np.zeros(5), {}
    for rc in rs:
        r = pb.get(rc['key'])
        if not r:
            continue
        ev = _pop_eval(rc, asi, aki)
        tk = tickets.compile_race(ev)
        trio, exact, ea = adjacent_exacta(tk['trio'], tk['exact'], {x['no']: x for x in ev['rows']}, (), k, adjacent)
        wt, we = tuple(sorted(_v(r, f'３連複組番馬番{i}') for i in (1, 2, 3))), tuple(_v(r, f'３連単組番馬番{i}') for i in (1, 2, 3))
        pt, pe = _v(r, PAY_COL['３連複']), _v(r, PAY_COL['３連単'])
        py = _v(r, PAY_COL['馬単']) * ((_v(r, '馬単組番1'), _v(r, '馬単組番2')) in ea)
        old = pt * (wt in {tuple(t) for t in tk['trio']}) + pe * (we in {tuple(e) for e in tk['exact']})
        new = pt * (wt in trio) + pe * (we in exact) + py
        s += (tk['points'], old, new, len(ea), py)
        days[rc['key'][0]] = days.get(rc['key'][0], 0) + new - old
    return {'before': s[1] / s[0], 'after': s[2] / s[0], 'exacta_points': int(s[3]), 'exacta_pfs': s[4] / max(s[3], 1),
            'diff': int(s[2] - s[1]), 'ci90': boot90(days)}


def adjacent_ratio(rows, top3):
    """単勝オッズの Plackett-Luce での「隣どうしの2頭とも3着以内」の (実数, 期待数, 分散)。"""
    rows = sorted(rows, key=lambda r: r['no'])
    T = ksdf_nar.triple_probs_from(np.log([1 / r['odds'] for r in rows]), (1.0, 1.0, 1.0))
    n = len(rows)
    M = (np.abs(np.subtract.outer(np.arange(n), np.arange(n))) == 1).astype(float)
    S = M[:, :, None] + M[:, None, :] + M[None, :, :]
    i, j, k = [x for x, r in enumerate(rows) if r['no'] in top3]
    m = (T * S).sum()
    return S[i, j, k], m, (T * S * S).sum() - m * m


def production_study(root, since=None, until=None):
    """本番の凍結済みの券面（Rev2 が効いたレースは Rev2）に入れ替えを当てる。since=FORWARD_FROM が前向きの記録。"""
    import challengers
    s, a, days, big = np.zeros(6), np.zeros(3), {}, []
    for day, key, rec, res in challengers.reference_races(root):
        if (since and day < since) or (until and day > until):
            continue
        ev, tk, pay = rec['evaluation'], rec['tickets'], res.get('payouts') or {}
        rows = {r['no']: r for r in ev['rows']}
        trio, exact, ea = adjacent_exacta(tk['trio'], tk['exact'], rows, ev.get('s3h') or ())
        old = sum(challengers._pay(tk, pay))
        got = challengers._pay({'trio': trio, 'exact': exact, 'exacta': ea}, pay)
        s += (1, len(tk['trio']) + len(tk['exact']), old, sum(got), len(ea), got[2])
        days[day] = days.get(day, 0) + sum(got) - old
        big.append((sum(got) - old, day, key))
        live = [r for r in ev['rows'] if r.get('odds')]
        if set(res['order'][:3]) <= {r['no'] for r in live}:
            a += adjacent_ratio(live, set(res['order'][:3]))
    if not s[0]:
        return {'races': 0}
    return {'races': int(s[0]), 'points': int(s[1]), 'return_before': int(s[2]), 'return_after': int(s[3]),
            'exacta_points': int(s[4]), 'exacta_return': int(s[5]), 'days': len(days), 'worst2': sorted(big)[:2], 'best2': sorted(big)[-2:],
            'adjacent_obs_exp_z': (int(a[0]), round(float(a[1]), 1), round(float((a[0] - a[1]) / math.sqrt(a[2])), 2)) if a[2] else None}


if __name__ == '__main__':
    if len(sys.argv) > 2:                                             # output_ban と NAR の月次 ZIP
        parts, pb = ksdf_nar.split3(ksdf_nar.build(ksdf_nar.read_zips(sys.argv[2])[1])), paybacks(sys.argv[2])
        for h, rs in list(parts.items()) + [('all', [r for v in parts.values() for r in v])]:
            for p in (99, 6):
                print(h, len(rs), f'人気{p}以内', {k: tuple(round(x, 1) for x in v) for k, v in payout_study(rs, pb, p).items()})
        for nm, asi, aki in (('STANDARD', 70, 50), ('UPSET-GUARD', 55, 50)):
            for h, rs in parts.items():
                for adj in (True, False):
                    print(nm, h, '隣' if adj else '対照', json.dumps(nar_sim(rs, pb, asi, aki, adjacent=adj)))
    print('結果既知の参考値', production_study(sys.argv[1], until='2026-12-18'))
    print('前向き', FORWARD_FROM, '以降', production_study(sys.argv[1], since=FORWARD_FROM))
