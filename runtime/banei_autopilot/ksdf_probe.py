"""KSDF-BAN の最初の探索（ChatGPT 司令部 2026-12-16 の KSDF 指令、記録のみ・探索仮説）。

問い：1〜3着の組合せに、各馬の強さ（単勝オッズ）だけでは説明できない依存関係があるか。
- 基準：各レースで単勝オッズから強さを出し、Plackett-Luce（Harville）で1〜3着を何度も引く＝「個体の強さの積だけ」の世界。
- 発走前の組の属性（同じ脚質・積載重量の差・障害の評価 BTA の差・同じ騎手の乗り替わり有無 など）ごとに、
  実際に2頭とも3着以内に来た組の数と、基準のもとでの期待数を比べる（比＝1 なら依存なし）。
- 時間順に前半（探索）と後半（確認）に分け、前半で目立った属性が後半でも同じ向きかを見る。多重比較のため、
  ここで出た属性は「探索仮説」で、採用・候補登録には使わない（真正 Forward で確かめるまで）。
本番の予想・券面・昇格判定には使わない。会員向けの生データは出力しない（属性の比と件数だけ）。
"""
import json
import math
import pathlib
import random
import sys

DEFINED_AT = '2026-12-16T10:30:00+09:00'
SIMS = 2000


def _record(day_dir, key, revision):
    f = day_dir / (f'R{key}.rev2.json' if revision == 2 else f'R{key}.json')
    return json.loads((f if f.exists() else day_dir / f'R{key}.json').read_text())


def races(root):
    root = pathlib.Path(root)
    out = []
    for rvf in sorted(root.glob('20*/review/R*.review.json')):
        rv = json.loads(rvf.read_text())
        if not rv.get('order') or rv.get('refund') or len(rv['order']) < 3:
            continue
        day, key = rvf.parent.parent.name, rvf.name[1:3]
        try:
            rows = _record(rvf.parent.parent, key, rv.get('revision'))['evaluation']['rows']
        except (OSError, ValueError, KeyError):
            continue
        rows = [r for r in rows if r.get('odds')]
        if len(rows) < 5 or not set(rv['order'][:3]) <= {r['no'] for r in rows}:
            continue
        out.append({'day': day, 'key': key, 'rows': rows, 'top3': set(rv['order'][:3])})
    return out


def pair_features(a, b):
    """発走前の値だけから作る組の属性（会員向けの生の値は出さない、区分だけ）。"""
    f = {}
    # #810: derive.py は front_type を bool で持つ。False 同士・True と False の組も比べる
    # （測っているのは「先行フラグの一致」で、同じ脚質とは限らない）。欠測（None・空文字）は比べない。
    x, y = a.get('front_type'), b.get('front_type')
    if type(x) is bool and type(y) is bool:
        f['same_front_type'] = (x == y)
    elif isinstance(x, str) and isinstance(y, str) and x.strip() and y.strip():
        f['same_front_type'] = (x == y)  # 旧形式（文字列の区分）
    if a.get('load') is not None and b.get('load') is not None:
        f['load_gap_ge20'] = abs(a['load'] - b['load']) >= 20
    if a.get('bta') is not None and b.get('bta') is not None:
        f['bta_both_pos'] = a['bta'] > 0 and b['bta'] > 0
        f['bta_opposite'] = (a['bta'] > 0 > b['bta']) or (b['bta'] > 0 > a['bta'])
    if a.get('win_rank') and b.get('win_rank'):
        f['both_top3_rank'] = a['win_rank'] <= 3 and b['win_rank'] <= 3
    if a.get('pop') and b.get('pop'):
        f['fav_with_longshot'] = min(a['pop'], b['pop']) == 1 and max(a['pop'], b['pop']) >= 7
    return f


def expected_pairs(rows, rng):
    """Plackett-Luce（単勝オッズの逆数を強さ）で1〜3着を SIMS 回引き、各組が2頭とも3着以内に入る確率を返す。"""
    w = {r['no']: 1.0 / r['odds'] for r in rows}
    cnt = {}
    for _ in range(SIMS):
        left = dict(w)
        top = []
        for _ in range(3):
            t = sum(left.values())
            x = rng.random() * t
            for no, v in left.items():
                x -= v
                if x <= 0:
                    break
            top.append(no)
            left.pop(no)
        top.sort()
        for i in range(3):
            for j in range(i + 1, 3):
                cnt[(top[i], top[j])] = cnt.get((top[i], top[j]), 0) + 1
    return {k: v / SIMS for k, v in cnt.items()}


def study(rs, seed=1):
    rng = random.Random(seed)
    acc = {}
    for i, rc in enumerate(rs):
        half = 'explore' if i < len(rs) // 2 else 'confirm'
        ep = expected_pairs(rc['rows'], rng)
        rows = sorted(rc['rows'], key=lambda r: r['no'])
        for x in range(len(rows)):
            for y in range(x + 1, len(rows)):
                a, b = rows[x], rows[y]
                obs = a['no'] in rc['top3'] and b['no'] in rc['top3']
                exp = ep.get((a['no'], b['no']), 0.0)
                for k, v in pair_features(a, b).items():
                    d = acc.setdefault((half, k, v), [0, 0.0, 0])
                    d[0] += obs
                    d[1] += exp
                    d[2] += 1
    return acc


def table(acc):
    keys = sorted({(k, v) for _, k, v in acc})
    lines = ['| 組の属性 | 値 | 探索：実際/期待（比） | 確認：実際/期待（比） | 同じ向き |', '|---|---|---|---|---|']
    for k, v in keys:
        cells, ratios = [], []
        for h in ('explore', 'confirm'):
            d = acc.get((h, k, v))
            if not d or d[1] == 0:
                cells.append('－')
                ratios.append(None)
                continue
            r = d[0] / d[1]
            # 期待のまわりのポアソンの z（目安）
            z = (d[0] - d[1]) / math.sqrt(d[1])
            cells.append(f'{d[0]}/{d[1]:.1f}（{r:.2f}, z={z:+.1f}）')
            ratios.append(r)
        same = '－' if None in ratios else ('○' if (ratios[0] - 1) * (ratios[1] - 1) > 0 else '×')
        lines.append(f'| {k} | {v} | {cells[0]} | {cells[1]} | {same} |')
    return '\n'.join(lines)


if __name__ == '__main__':
    rs = races(sys.argv[1] if len(sys.argv) > 1 else 'output_ban')
    print(f'{len(rs)}R（前半 {len(rs) // 2}R で探索・後半で確認、定義は {DEFINED_AT} に固定、結果既知の事後研究）\n')
    print(table(study(rs)))
