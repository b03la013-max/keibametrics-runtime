"""昇格制度の反証 (n)：毎晩の繰り返し判定による偽陽性（誤合格）と、目的別の「合格の強さ」の公平性の合成データ実験。

ChatGPT 司令部3 2026-12-16（PR #739 の検収）を受けた開催の無い日の研究 (n)(1)(2)。本番・候補の実データは使わない
（合成データだけ。結果既知の参考値でも前向きの成績でもない）。

registry の判定（compare の WINNER_RANK、objective_eval の TICKET・PLACE、money_guard）と同じ規則を numpy で写す：
- WINNER_RANK：勝ち順位の差（候補−本番）のレース単位ブートストラップの上側（1−alpha/候補数）< 0、3着内捕捉差 ≥ −0.05、
  最高1本除き回収率 候補 ≥ 本番 − 5。
- TICKET：開催日ごとの純収支の差の開催日ブロック・ブートストラップ（日数ぶん引いた和）の下側（alpha/候補数）> 0、
  勝ち順位差 ≤ +0.10、3着内捕捉差 ≥ −0.05、最高1本除き回収率 候補 ≥ 本番。
- PLACE：place_capture_excess の差のレース単位ブートストラップの下側（alpha/候補数）> 0、勝ち順位差 ≤ +0.10、
  3着内捕捉差 ≥ −0.05、最高1本除き回収率 候補 ≥ 本番 − 5。
- MONEY_GUARD（PREV を戻す資金の安全弁）：純収支の開催日ブロック・ブートストラップの下側（alpha＝0.05、候補数で割らない）> 0、
  最高1本除き回収率 候補 > 本番。
すべて 100R 以上・2開催期間以上・水分帯2つ以上。step は開催日ごとに1回（その夜までの累積で）判定し、300R に達した夜の判定の
後に引退する。registry の関数そのものとの一致は tests/test_banei_v4_seqtest.py で確かめる。
"""
from __future__ import annotations

import math

import numpy as np

import registry

RACES_PER_DAY = 12
DAYS_PER_MEETING = 6          # 開催回（例 0417＝11/21〜23・11/28〜30）
BANDS = ('DRY', 'MID', 'WET')
BOOT = 2000
MIN_RACES = registry.PROMOTE['min_races']
RETIRE = registry.RETIRE_AT


def gen_stream(rng, n_days, *, stake_c=3000, share=0.6, rank_effect=0.0, place_effect=0.0, money_effect=0.0,
               outlier=0, objective='TICKET'):
    """合成の比較の列（本番 BASE と候補の対）。effect＝0 で「本当の差が無い」。
    stake_c：候補の投資（本番 3000）。差が0のとき、候補の払戻を k 倍して純収支の期待値を本番にそろえる。
    outlier：候補だけに偶然の高配当（その額）を1本混ぜる（最初の 150R のどこか）。
    money_effect：候補の純収支の期待値の差（円/レース）。"""
    n = n_days * RACES_PER_DAY
    day = np.repeat(np.arange(n_days), RACES_PER_DAY)
    meeting = day // DAYS_PER_MEETING
    band_by_day = rng.choice(len(BANDS), size=n_days, p=[0.3, 0.3, 0.4])
    band = band_by_day[day]
    # 払戻：的中 30%、配当は対数正規（中央値 約4,000円、裾が重い）
    def draw(size):
        hit = rng.random(size) < 0.30
        return np.where(hit, np.exp(rng.normal(8.3, 1.2, size)), 0.0)
    mean_r = 0.30 * math.exp(8.3 + 1.2 ** 2 / 2)
    rb = draw(n)
    k = (mean_r + (stake_c - 3000) + money_effect) / mean_r
    same = rng.random(n) < share
    rc = np.where(same, rb, draw(n)) * k
    if outlier:
        rc[rng.integers(0, min(n, 150))] += outlier
    sb = np.full(n, 3000.0)
    sc = np.full(n, float(stake_c))
    # 勝ち順位の差：券面・2・3着だけの候補は 0。WINNER_RANK は 75% が同じ、残りは ±1・±2（対称）＋効果
    if objective == 'WINNER_RANK':
        d_rank = np.where(rng.random(n) < 0.75, 0.0, rng.choice([-2, -1, 1, 2], size=n).astype(float)) + rank_effect
        d_t3 = np.where(rng.random(n) < 0.85, 0.0, rng.choice([-1, 1], size=n) / 3.0)
    else:
        d_rank = np.zeros(n)
        d_t3 = np.zeros(n)
    # place_capture_excess（2着∈P2 − 6/10）+（3着∈P3 − 6.3/10）
    def pce(size):
        return (rng.random(size) < 0.70) - 0.60 + (rng.random(size) < 0.78) - 0.63
    pb = pce(n)
    pc = np.where(rng.random(n) < share, pb, pce(n)) + place_effect
    return dict(day=day, meeting=meeting, band=band, d_rank=d_rank, d_t3=d_t3, sb=sb, sc=sc, rb=rb, rc=rc, pb=pb, pc=pc)


def _pfs_ex(stake, ret):
    """registry の pfs_ex と同じ：最高の払戻1本（同額なら最初のレース）とその投資を除いた回収率。"""
    if len(ret) == 0:
        return None
    i = int(np.argmax(ret))
    st = stake.sum() - stake[i]
    return 100 * (ret.sum() - ret[i]) / st if st > 0 else None


def _spread_ok(s, n):
    return len(set(s['meeting'][:n].tolist())) >= 2 and len(set(s['band'][:n].tolist())) >= 2


def _boot_mean(rng, x):
    idx = rng.integers(0, len(x), size=(BOOT, len(x)))
    return np.sort(x[idx].mean(axis=1))


def _boot_day_sum(rng, s, n, diff):
    days = s['day'][:n]
    by = np.bincount(days, weights=diff[:n])
    by = by[np.unique(days)]
    if len(by) < 2:
        return None
    idx = rng.integers(0, len(by), size=(BOOT, len(by)))
    return np.sort(by[idx].sum(axis=1))


def _strength(margin, boots):
    if margin is None or boots is None or len(boots) < 2:
        return None
    sd = float(np.std(boots, ddof=1))
    if sd == 0:
        return 99.0 if margin > 0 else 0.0
    return min(99.0, margin / sd)


def judge(rng, s, n, kind, n_active, alpha=None, seq=None):
    """累積 n レースでの (合否, 合格の強さ, 主要評価の境界)。alpha は1回の判定の有意水準（None で registry と同じ）。
    seq：開催日ブロックの判定（TICKET・MONEY_GUARD）の補正案。{'looks_div': K} で alpha を判定の回数 K で割る、
    {'ex_top': True} で最高1本（本番・候補の払戻の大きい方が最大のレース）を除いた純収支でもブートストラップの下側 > 0 を要る、
    {'equal_stake': True} で同額換算の差（候補の払戻×本番の投資÷候補の投資 − 本番の払戻）でも下側 > 0 を要る。"""
    seq = seq or {}
    if n < MIN_RACES or not _spread_ok(s, n):
        return False, None, None
    if kind == 'MONEY_GUARD':
        a = registry.ROLLBACK_MONEY['alpha'] if alpha is None else alpha
    else:
        a = (registry.PROMOTE['alpha'] if alpha is None else alpha) / max(1, n_active)
    pb, pc = _pfs_ex(s['sb'][:n], s['rb'][:n]), _pfs_ex(s['sc'][:n], s['rc'][:n])
    if pb is None or pc is None:
        return False, None, None
    t3 = s['d_t3'][:n].mean()
    rank = s['d_rank'][:n].mean()
    if kind == 'WINNER_RANK':
        boots = _boot_mean(rng, s['d_rank'][:n])
        upper = boots[min(BOOT - 1, int((1 - a) * BOOT))]
        ok = upper < 0 and t3 >= -registry.PROMOTE['top3_tol'] and pc >= pb - registry.PROMOTE['pfs_ex_top1_tol']
        return bool(ok), _strength(-upper, boots), float(upper)
    if kind == 'PLACE':
        rule = registry.OBJECTIVE_CLASS['PLACE']
        boots = _boot_mean(rng, s['pc'][:n] - s['pb'][:n])
        lower = boots[int(a * BOOT)]
        ok = lower > 0 and rank <= rule['rank_tol'] and t3 >= -rule['top3_tol'] and pc >= pb - rule['pfs_ex_top1_tol']
        return bool(ok), _strength(lower, boots), float(lower)
    a = a / seq.get('looks_div', 1)
    net = (s['rc'] - s['sc']) - (s['rb'] - s['sb'])
    boots = _boot_day_sum(rng, s, n, net)
    if boots is None:
        return False, None, None
    lower = boots[int(a * BOOT)]
    if seq.get('ex_top') and lower > 0:
        net2 = net[:n].copy()
        net2[int(np.argmax(np.maximum(s['rc'][:n], s['rb'][:n])))] = 0.0
        b2 = _boot_day_sum(rng, s, n, net2)
        if b2 is None or b2[int(a * BOOT)] <= 0:
            return False, _strength(lower, boots), float(lower)
    if seq.get('equal_stake') and lower > 0:
        eq = np.where(s['sc'] > 0, s['rc'] * s['sb'] / np.where(s['sc'] > 0, s['sc'], 1), 0.0) - s['rb']
        b3 = _boot_day_sum(rng, s, n, eq)
        if b3 is None or b3[int(a * BOOT)] <= 0:
            return False, _strength(lower, boots), float(lower)
    if kind == 'TICKET':
        rule = registry.OBJECTIVE_CLASS['TICKET']
        ok = lower > 0 and rank <= rule['rank_tol'] and t3 >= -rule['top3_tol'] and pc >= pb - rule['pfs_ex_top1_tol']
    else:   # MONEY_GUARD
        ok = lower > 0 and pc > pb
    return bool(ok), _strength(lower, boots), float(lower)


def looks():
    """step が判定する夜の累積レース数（100R 以上の最初の夜から、300R に達した夜まで）。"""
    out, n = [], 0
    while True:
        n += RACES_PER_DAY
        if n >= MIN_RACES:
            out.append(n)
        if n >= RETIRE:
            return out


def false_pass_rate(kind, n_sims=400, seed=0, n_active=34, alpha=None, seq=None, **kw):
    """本当の差が0の合成データで、300R までのどこかの夜に誤って合格する割合と、1回目の判定（100R 付近）だけの割合。"""
    rng = np.random.default_rng(seed)
    L = looks()
    n_days = L[-1] // RACES_PER_DAY
    obj = 'WINNER_RANK' if kind == 'WINNER_RANK' else 'TICKET'
    any_pass = first_pass = 0
    for _ in range(n_sims):
        s = gen_stream(rng, n_days, objective=obj, **kw)
        hit = False
        for j, n in enumerate(L):
            ok, _, _ = judge(rng, s, n, kind, n_active, alpha, seq)
            if ok:
                hit = True
                first_pass += j == 0
                break
        any_pass += hit
    return {'kind': kind, 'n_sims': n_sims, 'looks': len(L), 'n_active': n_active,
            'any_look': any_pass / n_sims, 'first_look': first_pass / n_sims}


def fairness(n_sims=300, seed=1, z=3.0, n_active=34, seq_ticket=None):
    """(2) 目的の違う候補が、同じ程度の本当の改善（300R での主要評価の z 値がそろう効果）のときに、同じくらい合格し、
    同じくらいの強さになるか。各目的の候補を独立に作り、最初に合格した夜の強さを記録する。"""
    rng = np.random.default_rng(seed)
    L = looks()
    n_days = L[-1] // RACES_PER_DAY
    N = L[-1]
    # 1レースあたりの差の標準偏差を合成データから見積もって、300R で z になる効果を決める
    s0 = gen_stream(np.random.default_rng(99), 400, objective='WINNER_RANK')
    sd_rank = float(np.std(s0['d_rank']))
    sd_place = float(np.std(s0['pc'] - s0['pb']))
    s1 = gen_stream(np.random.default_rng(98), 400)
    sd_net = float(np.std((s1['rc'] - s1['sc']) - (s1['rb'] - s1['sb'])))
    eff = {'WINNER_RANK': dict(rank_effect=-z * sd_rank / math.sqrt(N)),
           'PLACE': dict(place_effect=z * sd_place / math.sqrt(N)),
           'TICKET': dict(money_effect=z * sd_net / math.sqrt(N))}
    out = {}
    for kind, kw in eff.items():
        passes, strengths, first_n = 0, [], []
        for _ in range(n_sims):
            s = gen_stream(rng, n_days, objective='WINNER_RANK' if kind == 'WINNER_RANK' else 'TICKET', **kw)
            for n in L:
                ok, st, _ = judge(rng, s, n, kind, n_active, None, seq_ticket if kind == 'TICKET' else None)
                if ok:
                    passes += 1
                    strengths.append(st)
                    first_n.append(n)
                    break
        out[kind] = {'effect': {k: round(v, 4) for k, v in kw.items()}, 'pass_rate': passes / n_sims,
                     'strength_median': None if not strengths else round(float(np.median(strengths)), 3),
                     'first_pass_median_n': None if not first_n else int(np.median(first_n))}
    return out


def family_wise(p, k):
    """候補 k 本が独立なら、どれか1本が誤って合格する確率（上限の目安）。"""
    return 1 - (1 - p) ** k


def to_p3(s, n, start='2026-12-19'):
    """合成の列を registry の比較の形 (BASE 行, 候補行, レース) にする（registry の関数との一致を確かめるため）。"""
    from datetime import date, timedelta
    d0 = date.fromisoformat(start)
    out = []
    for i in range(n):
        dd = d0 + timedelta(days=int(s['day'][i]))
        x = {'day': dd.isoformat(), 'post': f"{dd.isoformat()}T{13 + i % RACES_PER_DAY:02d}:00:00+09:00",
             'meeting': f"{dd:%Y%m%d}0304{20 + int(s['meeting'][i]):02d}01", 'moisture_band': BANDS[int(s['band'][i])]}
        b = {'winner_win_rank': 3.0, 'top3_in_place5': 2.0, 'stake': float(s['sb'][i]), 'return': float(s['rb'][i]),
             'place_capture_excess': float(s['pb'][i])}
        c = {'winner_win_rank': 3.0 + float(s['d_rank'][i]), 'top3_in_place5': 2.0 + float(s['d_t3'][i]),
             'stake': float(s['sc'][i]), 'return': float(s['rc'][i]), 'place_capture_excess': float(s['pc'][i])}
        out.append((b, c, x))
    return out


# ---- (n)(3)(4) 前向きの記録（実データ。判定には使わない、記録のみ）-------------------------------------------------

def _record_instant(v):
    """B5 n456（2026-12-22 Drive 精読 HQ3_BAN_CP018 B18_RECORD・B18_RECORD.diff）：記録の登録境界は文字列でなく
    オフセット付きの時刻として比べる。文字列比較では同じ瞬間のミリ秒表示（'…:00.000+09:00'）が登録後に数えられ、
    オフセットの違う表記（UTC の 'Z' 等）で前後が逆転した（架空例）。時刻なし・オフセットなし・'-00:00'（オフセット不明）は None。"""
    if not isinstance(v, str) or v.endswith('-00:00'):
        return None
    return registry._ts_strict(v.replace('Z', '+00:00') if v.endswith('Z') else v)


def money_guard_by_day(P3, skipped=None, formality=None):
    """資金の安全弁の前向きの記録 (n)(3)：安全弁の登録（ROLLBACK_MONEY['registered_at']）より後に発走したレースだけで、
    開催日ごとに PREV−本番の純収支差・同額換算差・最高1本（本番・PREV の払戻の大きい方が最大のレース）を除いた差を返す。
    判定（registry.money_guard）とは別の記録用。P3 は registry._pairs(..., with_rev=True) の (本番行, PREV 行, レース)。
    formality：None は全レース、'FORMAL' は正式のレースだけ、'REFERENCE' は正式でないレース（FEED_MISSING など）だけ
    （2027-01-01 追加、記録のみ。判定 registry.money_guard は全レースのまま変えない）。"""
    reg_at = _record_instant(registry.ROLLBACK_MONEY['registered_at'])
    days = {}
    for b, c, x in P3:
        t = _record_instant((x or {}).get('post'))
        if t is None:                                            # 時刻が読めない行は開催日の記録に入れず、別に数える
            if skipped is not None:
                skipped['post_time_invalid'] = skipped.get('post_time_invalid', 0) + 1
            continue
        if t <= reg_at:
            continue
        if formality is not None and _formality_class(x) != formality:
            continue
        d = days.setdefault((x or {}).get('day') or '', {'races': 0, 'net_diff': 0, 'equal_stake_diff': 0.0,
                                                          'base_stake': 0, 'cand_stake': 0, '_top': None})
        nd = (c['return'] - c['stake']) - (b['return'] - b['stake'])
        d['races'] += 1
        d['net_diff'] += nd
        d['equal_stake_diff'] += (c['return'] * b['stake'] / c['stake'] if c['stake'] else 0) - b['return']
        d['base_stake'] += b['stake']
        d['cand_stake'] += c['stake']
        top = max(c['return'], b['return'])
        if d['_top'] is None or top > d['_top'][0]:
            d['_top'] = (top, nd, (x or {}).get('key'))
    out = []
    for day in sorted(days):
        d = days[day]
        top = d.pop('_top')
        out.append(dict(d, day=day, equal_stake_diff=round(d['equal_stake_diff']), top_race=top[2], top_return=top[0],
                        net_diff_ex_top=d['net_diff'] - top[1]))
    return out


def _formality_class(x):
    """レースの区分を FORMAL か REFERENCE（FORMAL 以外・欠測）の2つに分ける（欠測を FORMAL にしない）。"""
    return 'FORMAL' if (x or {}).get('formality') == 'FORMAL' else 'REFERENCE'


SPLIT_TICKET_KEYS = ('roles', 'second_order', 'third_order')
SPLIT_REVIEW_KEYS = ('second_in_p2', 'third_in_p3', 'p2_size', 'p3_size', 'place_capture_excess',
                     'second_rank_cond', 'third_rank_cond')


def split_record_gaps(shadow_docs, review_docs):
    """PR #739 の回帰 (n)(4)：影の券（R*.shadow.json・R*.rev2.shadow.json の candidates）の roles・second_order・
    third_order と、review の shadow 行の place_split_metrics の欠けを数える。error の行は別に数える。"""
    out = {'shadow_rows': 0, 'shadow_errors': 0, 'shadow_missing': {}, 'review_rows': 0, 'review_missing': {}}
    for s in shadow_docs:
        for cid, c in ((s or {}).get('candidates') or {}).items():
            out['shadow_rows'] += 1
            if 'error' in c:
                out['shadow_errors'] += 1
                continue
            for k in SPLIT_TICKET_KEYS:
                if not c.get(k):
                    out['shadow_missing'][f'{k}:{cid}'] = out['shadow_missing'].get(f'{k}:{cid}', 0) + 1
    for r in review_docs:
        for cid, v in ((r or {}).get('shadow') or {}).items():
            out['review_rows'] += 1
            for k in SPLIT_REVIEW_KEYS:
                if (v or {}).get(k) is None:
                    out['review_missing'][f'{k}:{cid}'] = out['review_missing'].get(f'{k}:{cid}', 0) + 1
    # B5 n456（HQ3_BAN_CP018 B18_RECORD）：影の券・review の行が片側でも0件なら「欠けなし」でも complete にしない
    # （両側が空・片側が空で complete になる架空例）。行が揃ったことと欠けが無いことを分けて返す。
    out['has_rows'] = out['shadow_rows'] > 0 and out['review_rows'] > 0
    out['complete'] = (out['has_rows'] and not out['shadow_missing'] and not out['review_missing']
                       and not out['shadow_errors'])
    return out


def forward_record(root, days):
    """開催日ごとの (n)(3)(4) の記録（台帳に写す数字）。root は output_ban。"""
    import json
    from pathlib import Path
    revs = registry._all_reviews(root)
    P3 = registry._pairs(revs, 'PREV', None, with_rev=True)
    skipped = {}
    guard = [g for g in money_guard_by_day(P3, skipped) if g['day'] in days]
    gaps = {}
    for d in days:
        dd = Path(root) / d
        sh = [json.loads(f.read_text()) for f in sorted(dd.glob('R*.shadow.json'))]
        rv = [json.loads(f.read_text()) for f in sorted((dd / 'review').glob('R*.review.json'))]
        gaps[d] = split_record_gaps(sh, rv)
    formal = [g for g in money_guard_by_day(P3, None, 'FORMAL') if g['day'] in days]
    reference = [g for g in money_guard_by_day(P3, None, 'REFERENCE') if g['day'] in days]
    return {'money_guard_by_day': guard, 'money_guard_by_day_formal': formal,
            'money_guard_by_day_reference': reference, 'split_gaps': gaps,
            'money_guard_time_invalid': skipped.get('post_time_invalid', 0)}
