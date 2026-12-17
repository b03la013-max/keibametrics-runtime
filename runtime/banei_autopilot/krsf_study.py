"""KRSF-BAN（ばんえい版のレース構造の認識）の研究・記録のみ（ChatGPT 司令部 2026-12-16 朝の指令）。

本番の予想・券面・昇格の判定には使わない。発走前に凍結した評価（R*.json / R*.rev2.json の evaluation.rows）だけから
レースの形を記述し、結果（review.json）と突き合わせる結果既知の事後研究（Forward OOS ではない）。

- 既存の KDP 4分類（intel.race_structure：win_score の上位差で ONE/TWO/THREE/MIXED）をそのまま使う。
- 8構造は「排他の分類」として強制せず、発走前の値から判定できるものだけを独立のフラグにする（重なってよい）。
  判定できないもの（ネットワーク型＝条件付き関係のモデルが無い）は UNKNOWN とし、作らない。
  シナリオ分岐型は、上位馬の第2障害の評価（BTA）が割れているかの代理指標で、障害の停止を観測したものではない
  （当該レースの障害通過順は発走前に存在しないので作らない）。
- 測るもの：構造の識別（型ごとに勝ち馬の勝ち順位・上位3頭の位置）、役割の識別（W/P2/P3 の捕捉）、
  組合せの保持（正解の組が役割の全組合せにあったのに券にならなかった＝NOT_FORMED）を分けて数える。
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import intel  # noqa: E402

DEFINED_AT = '2026-12-16T10:00:00+09:00'   # この定義は結果を見る前に固定（閾値は既存の STRUCTURE の 4.0 を流用）
GAP = intel.STRUCTURE['one_strong_gap']
FLAT = 2.0
BTA_SPLIT = 6.0

# 司令部の回帰対象（失敗・成功・CHECK10 悪化の対照）
CONTROLS = {
    'FAIL': [('2026-11-30', '06'), ('2026-12-06', '06'), ('2026-12-12', '09'), ('2026-12-13', '05'),
             ('2026-12-14', '06'), ('2026-12-14', '09')],
    'SUCCESS': [('2026-11-30', '01'), ('2026-12-06', '10'), ('2026-12-13', '07'), ('2026-12-13', '10'),
                ('2026-12-14', '03'), ('2026-12-14', '05'), ('2026-12-14', '08')],
    'CHECK10_WORSE': [('2026-12-14', '11')],
}


def shape_flags(rows):
    """発走前の評価の行から、重なりを許す構造のフラグを返す（判定できないものは None）。"""
    sc = sorted((r['win_score'] for r in rows if r.get('win_score') is not None), reverse=True)
    if len(sc) < 5:
        return None
    g = [sc[i] - sc[i + 1] for i in range(4)]
    top = sorted((r for r in rows if r.get('win_score') is not None), key=lambda r: -r['win_score'])[:4]
    bta = [r.get('bta') for r in top if r.get('bta') is not None]
    roles = {k: sum(1 for r in rows if r.get(f'role_{k}')) for k in ('w', 'p2', 'p3')}
    return {
        'kdp': intel.race_structure(rows),
        'gaps': [round(x, 2) for x in g],
        'PYRAMID': sum(x >= GAP for x in g[:3]) >= 2,                  # 段差が2段以上
        'TWO_PILLARS': g[0] < GAP and g[1] >= GAP,                     # = KDP の TWO
        'THREE_OLIGOPOLY': g[0] < GAP and g[1] < GAP and g[2] >= GAP,  # = KDP の THREE
        'PLATEAU': sc[0] - sc[4] < GAP,                                 # 上位5頭が段差1つ分に収まる
        'RADIAL': g[0] >= GAP and g[1] < FLAT and g[2] < FLAT,          # 1頭が抜け、相手が平ら
        'DIAMOND': roles['w'] <= 2 and roles['p2'] >= 5,                # 勝ちは狭く連対は広い（役割の数で代理）
        'SCENARIO': (max(bta) - min(bta) >= BTA_SPLIT) if len(bta) >= 3 else None,   # 上位の障害の評価が割れる（代理）
        'NETWORK': None,                                                 # 条件付き関係のモデルが無い → UNKNOWN
        'roles': roles,
    }


def _record(day_dir, key, revision):
    f = day_dir / (f'R{key}.rev2.json' if revision == 2 else f'R{key}.json')
    if not f.exists():
        f = day_dir / f'R{key}.json'
    return json.loads(f.read_text())


def collect(root):
    root = pathlib.Path(root)
    out = []
    for rvf in sorted(root.glob('20*/review/R*.review.json')):
        rv = json.loads(rvf.read_text())
        if not rv.get('order') or rv.get('refund'):
            continue
        day, key = rvf.parent.parent.name, rvf.name[1:3]
        try:
            rec = _record(rvf.parent.parent, key, rv.get('revision'))
        except (OSError, ValueError):
            continue
        fl = shape_flags(rec['evaluation']['rows'])
        if not fl:
            continue
        fin = rv.get('finishers') or {}
        fu = rv.get('funnel') or {}
        out.append(dict(fl, day=day, key=key,
                        winner_win_rank=(fin.get('1') or {}).get('win_rank'),
                        top3_win_ranks=[(fin.get(str(i)) or {}).get('win_rank') for i in (1, 2, 3)],
                        top3_pops=[(fin.get(str(i)) or {}).get('pop') for i in (1, 2, 3)],
                        all_in_role=all((fin.get(str(i)) or {}).get('in_role') for i in (1, 2, 3)),
                        in_universe=bool(fu.get('in_universe')),
                        trio_not_formed=fu.get('in_universe') and fu.get('path_trio') == 'NOT_FORMED',
                        trio_hit=bool(rv.get('trio_hit')), exact_hit=bool(rv.get('exact_hit')),
                        stake=rv.get('stake') or 0, ret=rv.get('return') or 0,
                        primary=rv.get('primary')))
    return out


def table(rows, keys=('ALL', 'kdp:ONE', 'kdp:TWO', 'kdp:THREE', 'kdp:MIXED', 'PYRAMID', 'RADIAL', 'TWO_PILLARS',
                      'THREE_OLIGOPOLY', 'PLATEAU', 'DIAMOND', 'SCENARIO')):
    def sel(k):
        if k == 'ALL':
            return rows
        if k.startswith('kdp:'):
            return [r for r in rows if r['kdp'] == k[4:]]
        return [r for r in rows if r.get(k)]
    lines = ['| 形 | R | 勝ち馬が勝ち順位1位 | 勝ち馬の平均勝ち順位 | 1〜3着が全員役割内 | 役割内なのに三連複を作らず | 三連複的中 | 回収率 |',
             '|---|---|---|---|---|---|---|---|']
    for k in keys:
        s = sel(k)
        if not s:
            continue
        n = len(s)
        wr = [r['winner_win_rank'] for r in s if r['winner_win_rank']]
        st = sum(r['stake'] for r in s)
        lines.append(f"| {k} | {n} | {sum(1 for x in wr if x == 1)} | {sum(wr) / len(wr):.2f} | "
                     f"{sum(r['all_in_role'] for r in s)} | {sum(bool(r['trio_not_formed']) for r in s)} | "
                     f"{sum(r['trio_hit'] for r in s)} | {100 * sum(r['ret'] for r in s) / st:.1f}% |")
    return '\n'.join(lines)


def overlap(rows):
    """KDP 4分類と各フラグの重なり（識別できるか＝KDP の言い換えでないか）。"""
    flags = ('PYRAMID', 'RADIAL', 'TWO_PILLARS', 'THREE_OLIGOPOLY', 'PLATEAU', 'DIAMOND', 'SCENARIO')
    lines = ['| フラグ | ' + ' | '.join(['ONE', 'TWO', 'THREE', 'MIXED']) + ' | 判定不能 |', '|---|---|---|---|---|---|']
    for f in flags:
        c = [sum(1 for r in rows if r.get(f) and r['kdp'] == k) for k in ('ONE', 'TWO', 'THREE', 'MIXED')]
        lines.append(f"| {f} | " + ' | '.join(map(str, c)) + f" | {sum(1 for r in rows if r.get(f) is None)} |")
    return '\n'.join(lines)


def controls_md(rows):
    idx = {(r['day'], r['key']): r for r in rows}
    lines = ['| 対照 | 日 | R | KDP | 上位差 | 立ったフラグ | 1〜3着の勝ち順位 | 役割内 | 三連複 | 一番の問題 |',
             '|---|---|---|---|---|---|---|---|---|---|']
    for grp, keys in CONTROLS.items():
        for k in keys:
            r = idx.get(k)
            if not r:
                lines.append(f'| {grp} | {k[0]} | {k[1]} | 記録なし |  |  |  |  |  |  |')
                continue
            fl = ','.join(f for f in ('PYRAMID', 'RADIAL', 'TWO_PILLARS', 'THREE_OLIGOPOLY', 'PLATEAU', 'DIAMOND', 'SCENARIO')
                          if r.get(f)) or '－'
            trio = '的中' if r['trio_hit'] else ('作らず' if r['trio_not_formed'] else '外')
            lines.append(f"| {grp} | {r['day']} | {r['key']} | {r['kdp']} | {r['gaps']} | {fl} | {r['top3_win_ranks']} | "
                         f"{'○' if r['all_in_role'] else '×'} | {trio} | {r['primary']} |")
    return '\n'.join(lines)


# ---- (o)(1) win_score の上位差の較正（2026-12-17、開催の無い日。定義は結果を見る前に固定、記録のみ） ----
CALIB_DEFINED_AT = '2026-12-17T19:40:00+09:00'
GAP_BINS = ((0.0, 2.0), (2.0, GAP), (GAP, 2 * GAP), (2 * GAP, float('inf')))   # 4.0（KDP の閾値）を境にする


def _calib_stat(sub):
    n = len(sub)
    if not n:
        return None
    return {
        'n': n,
        'top1_wins': sum(r['winner_win_rank'] == 1 for r in sub),
        'top1_in3': sum(1 in r['top3_win_ranks'] for r in sub),
        'top2_both_in3': sum(1 in r['top3_win_ranks'] and 2 in r['top3_win_ranks'] for r in sub),
        'top3_exact_set': sum(sorted(x for x in r['top3_win_ranks'] if x) == [1, 2, 3] for r in sub),
        'fav_wins': sum((r.get('top3_pops') or [None])[0] == 1 for r in sub),   # 同じレースの1番人気の勝率（市場の基準）
    }


def gap_calibration(rows):
    """上位差（1位−2位・2位−3位・3位−4位）の大きさごとに、勝ち順位1位の勝率・上位2頭/3頭の3着内の占有を数える。"""
    out = {}
    for gi, name in enumerate(('g12', 'g23', 'g34')):
        out[name] = [dict(lo=lo, hi=hi, **(_calib_stat([r for r in rows if lo <= r['gaps'][gi] < hi]) or {'n': 0}))
                     for lo, hi in GAP_BINS]
    return out


def gap_win_test(rows, n_perm=2000, seed=7):
    """勝ち順位1位が勝ったレースと負けたレースの 1位−2位 の差の平均の差と、並べ替え検定の片側 p（差が大きいほど勝つ向き）。"""
    import random
    g = [r['gaps'][0] for r in rows]
    y = [r['winner_win_rank'] == 1 for r in rows]
    if not any(y) or all(y):
        return None

    def diff(lab):
        a = [x for x, t in zip(g, lab) if t]
        b = [x for x, t in zip(g, lab) if not t]
        return sum(a) / len(a) - sum(b) / len(b)
    obs = diff(y)
    rnd = random.Random(seed)
    lab = list(y)
    ge = 0
    for _ in range(n_perm):
        rnd.shuffle(lab)
        ge += diff(lab) >= obs
    return {'diff': round(obs, 3), 'p_one_sided': round((ge + 1) / (n_perm + 1), 4), 'n': len(rows)}


def calibration_md(rows):
    cal = gap_calibration(rows)
    ja = {'g12': '1位−2位', 'g23': '2位−3位', 'g34': '3位−4位'}
    lines = ['| 上位差 | 幅 | R | 勝ち順位1位が勝つ | 1位が3着内 | 上位2頭とも3着内 | 上位3頭＝1〜3着 | 同じレースの1番人気が勝つ |',
             '|---|---|---|---|---|---|---|---|']
    for name, bins in cal.items():
        for b in bins:
            if not b['n']:
                continue
            n = b['n']
            hi = '' if b['hi'] == float('inf') else f"{b['hi']:g}"
            lines.append(f"| {ja[name]} | {b['lo']:g}〜{hi} | {n} | {b['top1_wins']}（{b['top1_wins'] / n:.0%}） | "
                         f"{b['top1_in3'] / n:.0%} | {b['top2_both_in3']}（{b['top2_both_in3'] / n:.0%}） | "
                         f"{b['top3_exact_set']} | {b['fav_wins'] / n:.0%} |")
    t = gap_win_test(rows)
    if t:
        lines.append(f"\n1位−2位の差（勝った − 負けた）の平均の差 {t['diff']}、並べ替え検定の片側 p＝{t['p_one_sided']}（{t['n']}R）")
    return '\n'.join(lines)


# ---- (o)(2) シナリオ分岐の代理指標ごとの、既存候補の前向きの成績（登録後のレースだけ、registry.counts_forward） ----
SCENARIO_CANDIDATES = ('AXIS2_CLOSE', 'EXACT_2HEAD', 'EXACT_UNIV_FILL')


def forward_by_scenario(root, cids=SCENARIO_CANDIDATES):
    import registry
    reg = registry.load(root)
    revs = registry._all_reviews(root)
    since = reg['production'].get('since') or ''
    base = reg['production'].get('config') or {}
    flags = {(r['day'], r['key']): r for r in collect(root)}
    out = {}
    for cid in cids:
        c = reg['candidates'].get(cid)
        if not c or c.get('status') != 'SHADOW':
            out[cid] = None
            continue
        agg = {}
        for b, cc, x in registry._pairs(revs, cid, max(since, (c.get('registered') or '')[:10]), cand=c,
                                        base_cfg=base, with_rev=True):
            fl = flags.get((x['day'], str(x.get('key')).zfill(2)))
            g = 'UNKNOWN' if not fl or fl.get('SCENARIO') is None else ('SPLIT' if fl['SCENARIO'] else 'NOSPLIT')
            a = agg.setdefault(g, {'n': 0, 'differs': 0, 'base_stake': 0, 'base_return': 0, 'cand_stake': 0,
                                   'cand_return': 0, 'base_trio': 0, 'cand_trio': 0})
            a['n'] += 1
            a['differs'] += bool(cc.get('differs'))
            a['base_stake'] += b.get('stake') or 0
            a['base_return'] += b.get('return') or 0
            a['cand_stake'] += cc.get('stake') or 0
            a['cand_return'] += cc.get('return') or 0
            a['base_trio'] += bool(b.get('trio_hit'))
            a['cand_trio'] += bool(cc.get('trio_hit'))
        out[cid] = {'registered': c.get('registered'), 'strata': agg}
    return out


def forward_md(fw):
    lines = ['| 候補（登録） | 上位4頭の BTA | R | 券が本番と違う | 本番 純収支 | 候補 純収支 | 三連複的中 本番→候補 |',
             '|---|---|---|---|---|---|---|']
    for cid, v in fw.items():
        if not v:
            lines.append(f'| {cid} | 比較中でない |  |  |  |  |  |')
            continue
        for g in ('SPLIT', 'NOSPLIT', 'UNKNOWN'):
            a = v['strata'].get(g)
            if not a:
                continue
            lines.append(f"| {cid}（{(v['registered'] or '')[:16]}） | {'割れる' if g == 'SPLIT' else ('割れない' if g == 'NOSPLIT' else 'UNKNOWN')} | "
                         f"{a['n']} | {a['differs']} | {a['base_return'] - a['base_stake']:+,}円 | "
                         f"{a['cand_return'] - a['cand_stake']:+,}円 | {a['base_trio']}→{a['cand_trio']} |")
    return '\n'.join(lines)


if __name__ == '__main__':
    rs = collect(sys.argv[1] if len(sys.argv) > 1 else 'output_ban')
    print(f'{len(rs)}R（結果既知の事後研究。定義は {DEFINED_AT} に固定）\n')
    print(table(rs), '\n')
    print(overlap(rs), '\n')
    print(controls_md(rs), '\n')
    print(calibration_md(rs), '\n')
    print(forward_md(forward_by_scenario(sys.argv[1] if len(sys.argv) > 1 else 'output_ban')))
