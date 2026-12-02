"""LOCAL same-day track trend from races already settled at the same venue (evidence only).

Only races whose official result was settled BEFORE the current race's freeze time are used, so no later
information leaks into an earlier prediction. Few observations keep a wide uncertainty label; nothing is
converted into a numeric correction (no approved rule exists).
"""
import json
from datetime import datetime
from pathlib import Path

PROFILE = 'KM-LOCAL-DAY-TREND-EVIDENCE-v1.0-20261118'
# B3 n287（2026-11-25 登録）：1〜3番人気で決まったレースは能力で決まっただけかもしれないので偏りの根拠にしない。
# 6番人気以下（単勝オッズ順）で3着以内に来た馬だけの前/後・内/外の占有率を、3着以内全体と並べて記録する（証拠のみ）。
LONGSHOT_POP = 6
# B5 n307/n308/n309（2026-12-02 登録）：同じ日の馬場状態の変化で標本を区切る・位置取りと進路を分ける・反証例を数える（証拠のみ）。
TOP_POP = 3


def _corner_rank(result):
    """Last-corner order of an already-settled race -> {horse_no: position index (1-based, ties share)}."""
    cs = (result or {}).get('corners') or []
    if not cs:
        return {}
    s = str(cs[-1][1] if isinstance(cs[-1], (list, tuple)) and len(cs[-1]) > 1 else cs[-1])
    out, pos, depth, group = {}, 1, 0, []
    tok = ''
    for ch in s + ',':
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
        if depth == 0 and group and ch in ',-)':
            for n in group:
                out.setdefault(n, pos)
            pos += len(group)
            group = []
    for n in group:
        out.setdefault(n, pos)
    return out


def _style(prior):
    """Front-runner proxy from the horse's own last 3 starts (first corner position / field size)."""
    rel = [s['content_positions'][0] / s['field_size'] for s in (prior or [])[:3]
           if s.get('content_positions') and s.get('field_size')]
    return None if not rel else ('FRONT' if sum(rel) / len(rel) <= 0.34 else 'CLOSER' if sum(rel) / len(rel) > 0.6 else 'MID')


def build(day_dir, venue_id, freeze_at, current_going=None):
    day_dir = Path(day_dir)
    rows = []
    try:
        q = json.loads((day_dir / 'queue.json').read_text())
    except (OSError, ValueError):
        return {'profile': PROFILE, 'status': 'NO_QUEUE'}
    for key, r in sorted(q['races'].items()):
        st = r.get('settlement') or {}
        if r.get('venue_id') != venue_id or not st.get('order') or not st.get('settled_at'):
            continue
        if datetime.fromisoformat(st['settled_at']) >= freeze_at:
            continue
        try:
            pred = json.loads((day_dir / 'rev' / f"{st['revision']}.json").read_text())['prediction']
        except (OSError, ValueError, KeyError):
            continue
        rk = {x['no']: x for x in pred.get('ranking') or []}
        w = int(st['order'][0])
        odds = {n: x.get('win') for n, x in rk.items() if x.get('win')}
        pop = {n: i for i, n in enumerate(sorted(odds, key=odds.get), 1)}
        prior = pred.get('prior_runs') or {}
        try:
            res = json.loads((day_dir / f'{key}.result.json').read_text())
        except (OSError, ValueError):
            res = {}
        crank = _corner_rank(res)
        field = len(rk) or None
        order3 = [int(x) for x in st['order'][:3]]
        others = [{'no': n, 'pop': pop.get(n), 'style': _style(prior.get(str(n))), 'in3': n in order3}
                  for n in rk]
        top3 = []
        for no in st['order'][:3]:
            no = int(no)
            top3.append({'no': no, 'pop': pop.get(no), 'style': _style(prior.get(str(no))),
                         'frame': (rk.get(no) or {}).get('frame')})
        rows.append({'top3': top3, 'race': key, 'winner_style': _style((pred.get('prior_runs') or {}).get(str(w))),
                     'winner_frame': (rk.get(w) or {}).get('frame'),
                     'winner_was_favorite': bool(odds) and w == min(odds, key=odds.get),
                     'winner_paper_rank': list(rk).index(w) + 1 if w in rk else None,
                     'going': (pred.get('race_cond') or {}).get('going'), 'runners': others,
                     'top3_corner_front': ([crank[n] / field <= 0.34 for n in order3 if n in crank]
                                           if crank and field else None)})
    n = len(rows)
    share = lambda f: round(sum(1 for x in rows if f(x)) / n, 2) if n else None
    allt = [h for x in rows for h in x['top3']]
    lng = [h for h in allt if (h['pop'] or 0) >= LONGSHOT_POP]

    def occ(hs, f):
        known = [h for h in hs if f(h) is not None]
        return round(sum(1 for h in known if f(h)) / len(known), 2) if known else None
    sty = lambda k: (lambda h: None if h['style'] is None else h['style'] == k)
    inner = lambda h: None if h['frame'] is None else h['frame'] <= 4
    longshot = {'pop_threshold': LONGSHOT_POP, 'n_top3': len(allt), 'n_longshot_top3': len(lng),
                'top3_front_share': occ(allt, sty('FRONT')), 'top3_closer_share': occ(allt, sty('CLOSER')),
                'top3_inner_frame_share': occ(allt, inner),
                'longshot_front_share': occ(lng, sty('FRONT')), 'longshot_closer_share': occ(lng, sty('CLOSER')),
                'longshot_inner_frame_share': occ(lng, inner),
                'uncertainty': 'HIGH' if len(lng) < 4 else 'MEDIUM' if len(lng) < 8 else 'LOW',
                'note': '人気薄3着内の通り道（B3 n287、証拠のみ・予測力は未検証）'}
    return {**_base(rows, n, share, longshot, venue_id, freeze_at),
            'going_split': _going_split(rows, current_going),
            'counterexamples': _counterexamples(rows),
            'axes': _axes(rows, allt, sty)}


def _wfs(rs):
    return round(sum(1 for x in rs if x['winner_style'] == 'FRONT') / len(rs), 2) if rs else None


def _going_split(rows, current_going):
    """n307: the going can change within a day; do not carry the morning trend across a change."""
    seen = []
    for x in rows:
        if x.get('going') and (not seen or seen[-1] != x['going']):
            seen.append(x['going'])
    last = [x for x in rows if x.get('going') == seen[-1]] if seen else []
    tail = []
    for x in (reversed(rows) if seen else []):
        if x.get('going') != seen[-1]:
            break
        tail.append(x)
    tail.reverse()
    w = list(range(1, len(rows) + 1))
    rw = (round(sum(wi for wi, x in zip(w, rows) if x['winner_style'] == 'FRONT') / sum(w), 2) if rows else None)
    same = [x for x in rows if current_going and x.get('going') == current_going]
    return {'goings_seen': seen, 'changed': len(seen) > 1, 'current_going': current_going,
            'current_differs_from_last': bool(current_going and seen and current_going != seen[-1]),
            'since_last_change': {'n': len(tail), 'races': [x['race'] for x in tail], 'winner_front_share': _wfs(tail)},
            'same_going_as_current': ({'n': len(same), 'winner_front_share': _wfs(same)} if current_going else None),
            'n_same_as_latest_going': len(last),
            'recency_weighted_winner_front_share': rw,
            'note': '同じ日でも馬場状態が変わる（n307）。変化後の標本を分けて記録し、直近ほど重い比率を並べる（証拠のみ、数値補正なし）'}


def _counterexamples(rows):
    """n309: count cases that contradict the day trend, not only those that fit it."""
    s = _wfs(rows)
    direction = None if s is None or len(rows) < 3 else 'FRONT' if s >= 0.6 else 'BACK' if s <= 0.15 else None
    if direction is None:
        return {'direction': None, 'status': 'NO_DIRECTION', 'note': '傾向の向きが決まらないので反証は数えない'}
    fav = 'FRONT' if direction == 'FRONT' else 'CLOSER'
    unfav = 'CLOSER' if direction == 'FRONT' else 'FRONT'
    hs = [h for x in rows for h in x['runners']]
    fav_top = [h for h in hs if h['style'] == fav and h['pop'] is not None and h['pop'] <= TOP_POP]
    unfav_all = [h for h in hs if h['style'] == unfav]
    fit_top3 = sum(1 for h in hs if h['in3'] and h['style'] == fav)
    against = sum(1 for h in fav_top if not h['in3']) + sum(1 for h in unfav_all if h['in3'])
    return {'direction': direction, 'status': 'OK', 'favored_style': fav, 'top_pop': TOP_POP,
            'favored_style_top_pop_n': len(fav_top),
            'favored_style_top_pop_out_of_3': sum(1 for h in fav_top if not h['in3']),
            'unfavored_style_n': len(unfav_all),
            'unfavored_style_in_3': sum(1 for h in unfav_all if h['in3']),
            'favored_style_in_3': fit_top3,
            'support_share': round(fit_top3 / (fit_top3 + against), 2) if fit_top3 + against else None,
            'note': '有利と見た脚質の上位人気の凡走と、不利と見た脚質の3着内を並べる（n309）。6番人気以下の区切りは観察の目安で証明の基準ではない'}


def _axes(rows, allt, sty):
    """n308: position (front/back) and path (inside/outside) are different axes; a frame is not a path."""
    cf = [v for x in rows for v in (x.get('top3_corner_front') or [])]
    return {'position_prior_style_top3_front_share': (round(sum(1 for h in allt if h['style'] == 'FRONT') /
                                                            len([h for h in allt if h['style']]), 2)
                                                      if any(h['style'] for h in allt) else None),
            'position_this_race_corner': {'n_races': sum(1 for x in rows if x.get('top3_corner_front') is not None),
                                          'top3_front_third_share': round(sum(cf) / len(cf), 2) if cf else None},
            'path': 'UNAVAILABLE', 'frame_is_path': False,
            'note': '前/後（位置取り）と内/外（進路）は別。枠は進路の代わりにならない（内枠から外へ出す・外枠から内へ入れる馬がいる）。'
                    '前残りの連続は馬場でなく遅いペースが原因のこともある（n308、編集者の補足・未検証）'}


def _base(rows, n, share, longshot, venue_id, freeze_at):
    return {'profile': PROFILE, 'status': 'OK' if n else 'NO_PRIOR_RACE', 'venue_id': venue_id,
            'freeze_at': freeze_at.isoformat(), 'races_used': [x['race'] for x in rows], 'n': n,
            'uncertainty': 'HIGH' if n < 4 else 'MEDIUM' if n < 8 else 'LOW',
            'winner_front_share': share(lambda x: x['winner_style'] == 'FRONT'),
            'winner_closer_share': share(lambda x: x['winner_style'] == 'CLOSER'),
            'winner_inner_frame_share': share(lambda x: (x['winner_frame'] or 9) <= 4),
            'favorite_win_share': share(lambda x: x['winner_was_favorite']),
            'longshot_top3': longshot,
            'production_effect': 'NONE (no approved numeric rule; research evidence)'}
