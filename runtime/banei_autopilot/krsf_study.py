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


if __name__ == '__main__':
    rs = collect(sys.argv[1] if len(sys.argv) > 1 else 'output_ban')
    print(f'{len(rs)}R（結果既知の事後研究。定義は {DEFINED_AT} に固定）\n')
    print(table(rs), '\n')
    print(overlap(rs), '\n')
    print(controls_md(rs))
