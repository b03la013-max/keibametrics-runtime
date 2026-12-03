"""B5 n59 / n277 (Drive 精読, due 2026-12-05): pre-race position band + KMS 第11条 Static 位置・展開 (evidence only).

n59  ケイバメトリクス精度スコアリング規格 v1.2-KMS 第11条（Static 位置・展開精度 40点）は、事前の PZR（初期位置帯）・
     主導権候補・残存方向・進出方向を実際の通過順と突き合わせる。runtime には事前の位置帯の保存が無く採点不能（HOLD）だった。
     ここでは凍結された予想（<KEY>.json の prediction.prior_runs、凍結時点の過去走だけ）から位置帯を作って日次で保存し、
     楽天の確定結果（backfill/results の header.corners、無ければ <KEY>.result.json の corners）で 11.1〜11.4 を採点する。
       11.1 PZR 包含 8点      : 直近3走の1角位置帯（前/中/後ろ）の集合に今回の1角位置帯が入った割合 ×8（全馬）
       11.2 主導権取得 8点    : 今回1角先頭（同順位含む）の馬が primary leader（直近3走の1角相対位置の平均が最小、同値は同格）なら8、
                                前方候補（平均 <= FRONT）なら4、それ以外0
       11.3 前方残存 8点      : 前方候補について、過去走の1角→最終角の変化から予測した MAINTAIN/FADE と今回の向きの一致率 ×8
       11.4 進出方向 8点      : 全馬について、過去走の3角→4角（最後の2つの角）の変化から予測した ADVANCE/KEEP/RETREAT と今回の一致率 ×8
       11.5 GCI 役割ゾーン 8点: runtime に GCI の W/P2/P3 位置役割ゾーンが無いので HOLD（第7条：取得不能は0点ではなく HOLD）
     事前の位置帯は runtime 自身の PZR ではなく過去走からの代理（PROXY_PZR_FROM_PRIOR_RUNS）。閾値は計測前に固定（2026-12-03）。
n277 砂かぶり疑いを検証できる記録：ダートの過去走（最大5走）で1角先頭（位置1）の走と、1角3番手以下で前に馬がいた走の着順
     （着順÷頭数）を個体内で比べ、先頭時の平均より SAND_GAP 以上悪かった非先頭走が2回以上ある馬だけに KICKBACK_SUSPECT を付ける
     （1回だけは付けない、先頭走が無い・非先頭走が2未満は INSUFFICIENT、不明は不明のまま）。今回の1角位置（先頭か否か）別に
     その馬の3着内を数える。既存の RFIg-L kickback_traffic_tolerance（1角4番手以下の平均成績）は馬の水準で、個体内の差ではない。

Nothing here is read by the indices, KRS, Role, MEC, the 60-point cap, tickets, settlement or auto_promote.
Rollback: delete this file, its run.py hook and tests/test_local_b5_position_band.py.
"""
from __future__ import annotations

import json
import re
from datetime import date, timedelta
from pathlib import Path

PROFILE = 'KM-LOCAL-POSITION-BAND-KMS11-v1.0-20261203'
KEY_RE = re.compile(r'^[A-Z]{3}_\d{2}$')
FRONT, BACK = 0.34, 0.6          # same cut as day_trend._style (first-corner position / field size)
LAST_N = 3
DIR_EPS = 0.10                   # relative-position change treated as "no change"
SAND_RUNS, SAND_GAP, SAND_MIN = 5, 0.30, 2
HOLD_115 = 'HOLD: GCI の W/P2/P3 位置役割ゾーンが runtime に無い（取得不能＝0点ではない）'


def _j(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def _int(v):
    s = str(v if v is not None else '').strip()
    return int(s) if s.isdigit() else None


def band(rel):
    if rel is None:
        return None
    return 'FRONT' if rel <= FRONT else 'BACK' if rel > BACK else 'MID'


def parse_corner(s):
    """'(4,3)-7-(8,5)' -> {horse_no: position (1-based, ties share the better position)}."""
    out, pos, depth, group, tok = {}, 1, 0, [], ''
    for ch in str(s or '') + ',':
        if ch.isdigit():
            tok += ch
            continue
        if tok:
            group.append(int(tok))
            tok = ''
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth = max(0, depth - 1)
        if depth == 0 and group and ch in ',-)=':
            for n in group:
                out.setdefault(n, pos)
            pos += len(group)
            group = []
    for n in group:
        out.setdefault(n, pos)
    return out


def corners_of(corners):
    """[['1コーナー','...'], ...] -> list of {no: pos} in corner order (empty strings skipped)."""
    out = []
    for c in corners or []:
        s = c[1] if isinstance(c, (list, tuple)) and len(c) > 1 else c
        m = parse_corner(s)
        if m:
            out.append(m)
    return out


def _dir(delta, kinds):
    if delta is None:
        return None
    if delta < -DIR_EPS:
        return kinds[0]
    if delta > DIR_EPS:
        return kinds[2]
    return kinds[1]


def pre_band(runs):
    """Frozen prior runs (newest first) -> pre-race position band of one horse (no result of today is read)."""
    use = [r for r in (runs or []) if isinstance(r, dict) and r.get('content_positions') and r.get('field_size')][:LAST_N]
    rel1 = [r['content_positions'][0] / r['field_size'] for r in use]
    keep = [(r['content_positions'][-1] - r['content_positions'][0]) / r['field_size']
            for r in use if len(r['content_positions']) >= 2]
    prog = [(r['content_positions'][-1] - r['content_positions'][-2]) / r['field_size']
            for r in use if len(r['content_positions']) >= 2]
    if not rel1:
        return {'status': 'NO_HISTORY', 'n_runs': 0}
    mean = sum(rel1) / len(rel1)
    return {'status': 'OK', 'n_runs': len(rel1), 'rel1_mean': round(mean, 4), 'band': band(mean),
            'pzr': sorted({band(x) for x in rel1}),
            'survival_pred': _dir(sum(keep) / len(keep), ('MAINTAIN', 'MAINTAIN', 'FADE')) if keep else None,
            'progression_pred': _dir(sum(prog) / len(prog), ('ADVANCE', 'KEEP', 'RETREAT')) if prog else None}


def sand_flag(runs):
    """n277: within-horse finish gap, dirt runs led at the first corner vs run inside the pack (first corner >= 3)."""
    front, pack = [], []
    for r in [x for x in (runs or []) if isinstance(x, dict)][:SAND_RUNS]:
        if str(r.get('surface') or '').upper() != 'DIRT':
            continue
        cp, fs, fin = r.get('content_positions') or [], r.get('field_size'), r.get('finish')
        if not cp or not fs or not isinstance(fin, (int, float)) or fin <= 0:
            continue
        if cp[0] == 1:
            front.append(fin / fs)
        elif cp[0] >= 3:
            pack.append(fin / fs)
    if not front or len(pack) < SAND_MIN:
        return {'label': 'INSUFFICIENT', 'n_front': len(front), 'n_pack': len(pack)}
    base = sum(front) / len(front)
    worse = sum(1 for x in pack if x - base >= SAND_GAP)
    return {'label': 'KICKBACK_SUSPECT' if worse >= SAND_MIN else 'NO_SIGN', 'n_front': len(front), 'n_pack': len(pack),
            'front_finish_rel': round(base, 4), 'pack_finish_rel': round(sum(pack) / len(pack), 4), 'worse_runs': worse}


def race_score(pred, actual_corners, order):
    """-> dict (no I/O). pred = the frozen <KEY>.json, actual_corners = official corner strings, order = finish order."""
    p = (pred or {}).get('prediction') or {}
    ranking = [r for r in (p.get('ranking') or []) if isinstance(r, dict) and _int(r.get('no')) is not None]
    prior = p.get('prior_runs') or {}
    if not ranking:
        return {'status': 'UNKNOWN', 'reason': 'NO_RANKING'}
    nos = [_int(r['no']) for r in ranking]
    pre = {n: pre_band(prior.get(str(n))) for n in nos}
    sand = {n: sand_flag(prior.get(str(n))) for n in nos}
    out = {'status': 'PRE_ONLY', 'field': len(nos),
           'pre': {str(n): pre[n] for n in nos}, 'sand': {str(n): sand[n] for n in nos if sand[n]['label'] != 'INSUFFICIENT'}}
    ok = {n: v for n, v in pre.items() if v['status'] == 'OK'}
    if ok:
        best = min(v['rel1_mean'] for v in ok.values())
        out['primary_leader'] = sorted(n for n, v in ok.items() if v['rel1_mean'] == best)
        out['front_candidates'] = sorted(n for n, v in ok.items() if v['band'] == 'FRONT')
    cs = corners_of(actual_corners)
    if not cs:
        out['kms11'] = {'status': 'HOLD', 'reason': 'NO_OFFICIAL_CORNERS'}
        return out
    field = len(nos)
    first, last = cs[0], cs[-1]
    third = cs[-2] if len(cs) >= 2 else None
    fin = {int(h): i + 1 for i, h in enumerate(order or []) if str(h).isdigit()}
    k = {}
    inc = [(band(first[n] / field) in v['pzr']) for n, v in ok.items() if n in first]
    one = [(band(first[n] / field) == v['band']) for n, v in ok.items() if n in first]
    k['11_1'] = {'n': len(inc), 'hit': sum(inc), 'score': round(8 * sum(inc) / len(inc), 3) if inc else None,
                 'single_band_hit': sum(one),
                 'pzr_width_mean': round(sum(len(v['pzr']) for v in ok.values()) / len(ok), 3) if ok else None}
    leaders = sorted(n for n, pos in first.items() if pos == 1)
    pl, fc = set(out.get('primary_leader') or []), set(out.get('front_candidates') or [])
    s2 = None
    if ok and leaders:
        s2 = 8 if pl & set(leaders) else 4 if fc & set(leaders) else 0
    k['11_2'] = {'actual_leaders': leaders, 'score': s2}
    surv = []
    for n in out.get('front_candidates') or []:
        if n in first and n in last and ok[n].get('survival_pred'):
            act = _dir((last[n] - first[n]) / field, ('MAINTAIN', 'MAINTAIN', 'FADE'))
            surv.append(act == ok[n]['survival_pred'])
    k['11_3'] = {'n': len(surv), 'hit': sum(surv), 'score': round(8 * sum(surv) / len(surv), 3) if surv else None}
    prog = []
    if third is not None:
        for n, v in ok.items():
            if n in third and n in last and v.get('progression_pred'):
                act = _dir((last[n] - third[n]) / field, ('ADVANCE', 'KEEP', 'RETREAT'))
                prog.append(act == v['progression_pred'])
    k['11_4'] = {'n': len(prog), 'hit': sum(prog), 'score': round(8 * sum(prog) / len(prog), 3) if prog else None}
    k['11_5'] = {'score': None, 'status': HOLD_115}
    got = [k[x]['score'] for x in ('11_1', '11_2', '11_3', '11_4') if k[x]['score'] is not None]
    k['scored_points'] = round(sum(got), 3) if got else None
    k['available_points'] = 8 * len(got)
    k['status'] = 'PARTIAL_HOLD_11_5'
    out['kms11'] = k
    out['sand_outcome'] = [{'no': n, 'first_corner_front': first.get(n) == 1 if n in first else None,
                            'in3': (fin.get(n) or 99) <= 3 if fin else None}
                           for n, v in sand.items() if v['label'] == 'KICKBACK_SUSPECT']
    suspects = {h['no'] for h in out['sand_outcome']}
    out['base_outcome'] = [{'first_corner_front': first.get(n) == 1, 'in3': (fin.get(n) or 99) <= 3}
                           for n in nos if n in first and n not in suspects and fin]
    out['status'] = 'OK'
    return out


def _bf_corners(bf):
    if not isinstance(bf, dict):
        return None
    return ((bf.get('result') or {}).get('corners') or (bf.get('header') or {}).get('corners')) or None


def day(day_dir, backfill_root=None):
    dd = Path(day_dir)
    bdir = (Path(backfill_root) if backfill_root else dd.parent / 'backfill' / 'results') / dd.name
    races = []
    for f in sorted(dd.glob('*.json')):
        key = f.name[:-5]
        if not KEY_RE.match(key):
            continue
        pred = _j(f)
        res = _j(dd / f'{key}.result.json') or {}
        bf = _j(bdir / f'{key}.json')
        corners = _bf_corners(bf) or res.get('corners')
        order = res.get('order') or ((bf or {}).get('result') or {}).get('order')
        e = race_score(pred, corners if order else None, order)
        e['race'] = key
        e['corner_source'] = 'backfill' if _bf_corners(bf) else 'result' if res.get('corners') else None
        races.append(e)
    return dict({'profile': PROFILE, 'day': dd.name, 'production_effect': 'NONE (evidence only)'},
                **summarize(races), detail=races)


def _m(xs):
    xs = [x for x in xs if x is not None]
    return round(sum(xs) / len(xs), 3) if xs else None


def summarize(races):
    sc = [r['kms11'] for r in races if r.get('status') == 'OK']
    hs = [h for r in races if r.get('status') == 'OK' for h in r.get('sand_outcome') or []]
    pre = [v for r in races for v in (r.get('pre') or {}).values()]
    sand = [v for r in races for v in (r.get('sand') or {}).values()]

    bs = [h for r in races if r.get('status') == 'OK' for h in r.get('base_outcome') or []]

    def grp(cond, src=None):
        g = [h for h in (hs if src is None else src) if cond(h)]
        return {'n': len(g), 'in3': sum(1 for h in g if h['in3'])}
    n11 = sum(s['11_1']['n'] for s in sc)
    rate = lambda key: (round(sum(s[key]['hit'] for s in sc) / sum(s[key]['n'] for s in sc), 4)
                        if sum(s[key]['n'] for s in sc) else None)
    return {'races': len(races), 'scored': len(sc), 'pre_only': sum(1 for r in races if r.get('status') == 'PRE_ONLY'),
            'pre_bands': {'horses': len(pre), 'ok': sum(1 for v in pre if v['status'] == 'OK'),
                          'no_history': sum(1 for v in pre if v['status'] != 'OK')},
            'kms11': {'11_1_mean': _m([s['11_1']['score'] for s in sc]), '11_1_rate': rate('11_1'),
                      '11_1_single_band_rate': round(sum(s['11_1']['single_band_hit'] for s in sc) / n11, 4) if n11 else None,
                      '11_2_mean': _m([s['11_2']['score'] for s in sc]),
                      '11_2_dist': {str(v): sum(1 for s in sc if s['11_2']['score'] == v) for v in (8, 4, 0)},
                      '11_3_mean': _m([s['11_3']['score'] for s in sc]), '11_3_rate': rate('11_3'),
                      '11_4_mean': _m([s['11_4']['score'] for s in sc]), '11_4_rate': rate('11_4'),
                      '11_5': HOLD_115,
                      'scored_points_mean': _m([s['scored_points'] for s in sc]),
                      'pzr_width_mean': _m([s['11_1']['pzr_width_mean'] for s in sc])},
            'sand': {'labelled': len(sand), 'suspect': sum(1 for v in sand if v['label'] == 'KICKBACK_SUSPECT'),
                     'no_sign': sum(1 for v in sand if v['label'] == 'NO_SIGN'),
                     'suspect_today_front': grp(lambda h: h['first_corner_front'] is True),
                     'suspect_today_not_front': grp(lambda h: h['first_corner_front'] is False),
                     'others_today_front': grp(lambda h: h['first_corner_front'] is True, bs),
                     'others_today_not_front': grp(lambda h: h['first_corner_front'] is False, bs)}}


def md(o):
    f = lambda v: '—' if v is None else v
    k, s = o['kms11'], o['sand']
    L = [f"# {o['day']} 事前位置帯と KMS 第11条 Static 位置・展開（証拠のみ）", '',
         f"- 対象 {o['races']}R：採点 {o['scored']}R、位置帯のみ（通過順・結果待ち）{o['pre_only']}R。位置帯 {o['pre_bands']['ok']}頭"
         f"（過去走の通過順なし {o['pre_bands']['no_history']}頭）。位置帯は凍結時の過去走からの代理（runtime 自身の PZR ではない）。",
         f"- 11.1 PZR 包含 平均 {f(k['11_1_mean'])}/8（包含率 {f(k['11_1_rate'])}、平均の帯1つだけなら {f(k['11_1_single_band_rate'])}、帯の幅 平均 {f(k['pzr_width_mean'])}/3）",
         f"- 11.2 主導権取得 平均 {f(k['11_2_mean'])}/8（8点 {k['11_2_dist']['8']}R・4点 {k['11_2_dist']['4']}R・0点 {k['11_2_dist']['0']}R）",
         f"- 11.3 前方残存 平均 {f(k['11_3_mean'])}/8（一致率 {f(k['11_3_rate'])}）／11.4 進出方向 平均 {f(k['11_4_mean'])}/8（一致率 {f(k['11_4_rate'])}）",
         f"- 11.5 GCI 役割ゾーン：{k['11_5']}。11.1〜11.4 の合計 平均 {f(k['scored_points_mean'])}/32。",
         f"- 砂かぶり疑い（n277、個体内差・2回以上の再現）：判定できた {s['labelled']}頭のうち KICKBACK_SUSPECT {s['suspect']}頭。"
         f"今回1角先頭 {s['suspect_today_front']['n']}頭（3着内 {s['suspect_today_front']['in3']}）、"
         f"先頭以外 {s['suspect_today_not_front']['n']}頭（3着内 {s['suspect_today_not_front']['in3']}）。"
         f"比較：疑いなしの馬は1角先頭 {s['others_today_front']['n']}頭（3着内 {s['others_today_front']['in3']}）、"
         f"先頭以外 {s['others_today_not_front']['n']}頭（3着内 {s['others_today_not_front']['in3']}）。先頭の馬は元々好走しやすいので、差の差で読む。",
         '- 指数・KRS・Role・券面・MEC・60点上限・精算・昇格判定は変えない。']
    return '\n'.join(L) + '\n'


def write_one(day_dir, backfill_root=None):
    o = day(day_dir, backfill_root)
    rv = Path(day_dir) / 'review'
    rv.mkdir(parents=True, exist_ok=True)
    (rv / 'position_band.json').write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
    (rv / 'position_band.md').write_text(md(o))
    return o


def write_daily(day_dir, backfill_root=None):
    """Today (pre-race bands; corners arrive with the backfill after midnight) and the previous day (scored)."""
    dd = Path(day_dir)
    out = [write_one(dd, backfill_root)]
    try:
        prev = dd.parent / (date.fromisoformat(dd.name) - timedelta(days=1)).isoformat()
    except ValueError:
        prev = None
    if prev is not None and prev.is_dir():
        out.append(write_one(prev, backfill_root))
    return out


def period(root, backfill_root=None):
    root = Path(root)
    races = []
    for d in sorted(p for p in root.iterdir() if re.match(r'^\d{4}-\d{2}-\d{2}$', p.name)):
        races += day(d, backfill_root)['detail']
    return dict({'profile': PROFILE, 'production_effect': 'NONE (evidence only)'}, **summarize(races))


if __name__ == '__main__':
    import sys
    print(json.dumps(period(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None), ensure_ascii=False, indent=1))
