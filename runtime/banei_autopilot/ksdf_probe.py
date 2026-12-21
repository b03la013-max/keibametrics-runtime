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
    # #815: 第2版を指したのにファイルが無いときは初版へ振り替えない（版の異なる代用を 0 にする）。
    f = day_dir / (f'R{key}.rev2.json' if revision == 2 else f'R{key}.json')
    return json.loads(f.read_text())


def _input_ok(rows):
    """結果を見る前の入力判定（#815）：馬番が一意で、全馬の単勝が有限かつ 1.0 以上。
    1頭でも欠けたら競走ごと保留（欠測馬を消してから上位3頭を確かめると、欠測馬の着順で標本が変わる）。"""
    nos = [r.get('no') for r in rows]
    if None in nos or len(set(nos)) != len(nos):
        return 'DUPLICATE_OR_MISSING_NO'
    for r in rows:
        o = r.get('odds')
        if isinstance(o, bool) or not isinstance(o, (int, float)) or not math.isfinite(o) or o < 1.0:
            return 'MISSING_OR_INVALID_WIN_ODDS'
    return None


def _revision_kind(rev):
    """CP009 検収（#816 追試）：版は整数の 1・2 だけを明示とみなす。None は旧形式の版なし。
    文字列 "2"・小数・真偽値など型の違う版は初版へ黙って振り替えず、別の保留理由にする。"""
    if rev is None:
        return 'IMPLICIT'
    if type(rev) is int and rev in (1, 2):
        return 'EXPLICIT'
    return 'TYPE_UNKNOWN'


def _order_ok(order, nos):
    """CP009 検収：上位3頭が整数（真偽値は除く）・相異なる・出走集合に属することを結合前に確かめる。
    [1,1,3] を集合化して2頭で結合しない。"""
    top = order[:3]
    if any(type(x) is not int for x in top):
        return 'ORDER_NOT_INT'
    if len(set(top)) != 3:
        return 'ORDER_DUPLICATE'
    if not set(top) <= nos:
        return 'ORDER_NOT_IN_FIELD'
    return None


def races(root, audit=None):
    """記録専用の KSDF 標本。audit に dict を渡すと、レビューの件数・結果条件の通過数・入力適格数・保留の理由・
    結果未結合数を数える（#815、CP009 検収）。
    - review_files：review の件数（予定台帳ではない。予定数は出走予定台帳から別に数える）
    - result_held：着順なし・返還あり・着順3頭未満（結果側の理由で KSDF に入らない）
    - reviewed：結果条件を通過したレビュー数（旧 CLI の「予定」はこの限定数だった）"""
    root = pathlib.Path(root)
    out = []
    a = audit if audit is not None else {}
    for k_, v_ in (('review_files', 0), ('result_held', {}), ('reviewed', 0), ('input_ok', 0),
                   ('held', {}), ('result_unmatched', 0), ('implicit_revision', 0)):
        a.setdefault(k_, v_)

    def _hold(bucket, why):
        a[bucket][why] = a[bucket].get(why, 0) + 1

    for rvf in sorted(root.glob('20*/review/R*.review.json')):
        a['review_files'] += 1
        rv = json.loads(rvf.read_text())
        if not rv.get('order'):
            _hold('result_held', 'NO_ORDER')
            continue
        if rv.get('refund'):
            _hold('result_held', 'REFUND')
            continue
        if len(rv['order']) < 3:
            _hold('result_held', 'ORDER_LT3')
            continue
        a['reviewed'] += 1
        day, key = rvf.parent.parent.name, rvf.name[1:3]
        kind = _revision_kind(rv.get('revision'))
        if kind == 'TYPE_UNKNOWN':
            _hold('held', 'REVISION_TYPE_UNKNOWN')
            continue
        try:
            rows = _record(rvf.parent.parent, key, rv.get('revision'))['evaluation']['rows']
        except (OSError, ValueError, KeyError, TypeError):
            _hold('held', 'REV2_MISSING' if rv.get('revision') == 2 else 'RECORD_UNREADABLE')
            continue
        why = _input_ok(rows)          # 結果（order）はここまで見ない
        if why or len(rows) < 5:
            _hold('held', why or 'FEWER_THAN_5')
            continue
        a['input_ok'] += 1
        bad = _order_ok(rv['order'], {r['no'] for r in rows})
        if bad == 'ORDER_NOT_IN_FIELD':
            a['result_unmatched'] += 1
            continue
        if bad:
            _hold('held', bad)
            continue
        explicit = kind == 'EXPLICIT'
        if not explicit:
            a['implicit_revision'] += 1
        out.append({'day': day, 'key': key, 'rows': rows, 'top3': set(rv['order'][:3]),
                    'revision_explicit': explicit})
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
    aud = {}
    rs = races(sys.argv[1] if len(sys.argv) > 1 else 'output_ban', aud)
    print(f"入力：レビュー {aud['review_files']}件・結果側の除外 {aud['result_held']}・結果条件の通過 {aud['reviewed']}R（予定数ではない）・適格 {aud['input_ok']}R・保留 {aud['held']}・結果未結合 {aud['result_unmatched']}R・版の明示なし {aud['implicit_revision']}R\n")
    print(f'{len(rs)}R（前半 {len(rs) // 2}R で探索・後半で確認、定義は {DEFINED_AT} に固定、結果既知の事後研究）\n')
    print(table(study(rs)))
