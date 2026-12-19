"""B5 n254/n255 (Drive「確率シミュレーション大学」第2・5・6講): evidence only, never changes a decision.

For every candidate the automatic promotion evaluates, record next to its checks:
  * a paired race-level bootstrap of the PFS difference (candidate - champion) on the same races:
    one-sided p = share of resamples where the difference is <= 0, and the 90% interval;
  * the power table entry: the smallest PFS difference detectable at n=100 races
    (one-sided 5%, power 80% -> (1.645 + 0.842) x the bootstrap SE rescaled to 100 races);
  * multiplicity: k = number of candidates judged that day, Bonferroni threshold 0.05/k and Holm order,
    so a "best of k" winner is not read as if it were the only test.
  * B5 n260 (Drive YouTube 東京コース攻略「5年とも同じ方向」): sign consistency of the difference by race day
    and by venue (share of groups where the candidate is ahead), so a lead carried by one day/venue is visible.
  * B5 n373 (Drive KMI_Astra63_WORLD015「2回判定と開催内相関」): the races of one day are not independent and the same
    candidate is judged every night. day_block = the same interval resampled by race day; looks = how many nights the
    candidate has been judged at >= 100 races; lower_at_looks = the day-block lower bound at 5% / looks.
  * B5 n379 (Drive KMI_Astra63_HK025B DRC24): when only a few race days differ and none is behind, a day-block lower
    bound is above 0 almost by construction (k days ahead, 0 behind: about exp(-k) of the resamples miss them all).
    day_effect = days ahead / behind / without a difference, the difference with each race day left out, and a
    day-level sign-flip p. No rule reads it.
auto_promote's PROMOTE rule (Owner-fixed) reads `paired`'s ci90 (from 2026-12-15) and `day_block`'s lower_fixed_looks
(from 2026-12-20, OD-LOCAL-20261219-PROMOTE-LOOKS); nothing else here. DEMOTE reads nothing here.
Rollback: delete this file and the two try-blocks in auto_promote.decide / md.
"""
from __future__ import annotations

import hashlib
import math
import random

PROFILE = 'KM-LOCAL-B5-MULTIPLICITY-v1.1-20261219'
B = 400
ALPHA = 0.05
Z_ALPHA, Z_POWER = 1.645, 0.842


def _pfs(inv, pay):
    return 100.0 * pay / inv if inv else 0.0


def paired(rows, cand, champ, seed=''):
    """rows: formal_mix race rows with (invest, payout, hit, points) under each variant name."""
    pairs = [(r[cand][0], r[cand][1], r[champ][0], r[champ][1]) for r in rows if cand in r and champ in r]
    n = len(pairs)
    if n < 2:
        return {'races': n, 'diff': None, 'p_one_sided': None, 'ci90': None, 'se': None, 'mde_100': None}
    ci, cp, hi, hp = (sum(p[i] for p in pairs) for i in range(4))
    obs = _pfs(ci, cp) - _pfs(hi, hp)
    rng = random.Random(int(hashlib.sha256(f'{seed}|{cand}|{champ}|{n}'.encode()).hexdigest()[:12], 16))
    ds = []
    for _ in range(B):
        a = b = c = d = 0
        for _ in range(n):
            x = pairs[rng.randrange(n)]
            a += x[0]; b += x[1]; c += x[2]; d += x[3]
        ds.append(_pfs(a, b) - _pfs(c, d))
    ds.sort()
    mu = sum(ds) / B
    se = math.sqrt(sum((x - mu) ** 2 for x in ds) / (B - 1))
    return {'races': n, 'diff': round(obs, 2), 'p_one_sided': round(sum(1 for x in ds if x <= 0) / B, 4),
            'ci90': [round(ds[int(0.05 * B)], 2), round(ds[int(0.95 * B) - 1], 2)], 'se': round(se, 2),
            'mde_100': round((Z_ALPHA + Z_POWER) * se * math.sqrt(n / 100.0), 2)}


DAY_B = 4000
LOOKS_DIV = 17           # Owner 2026-12-19「足す」: fixed number of judgements the 5% is divided by (as in Banei)
LOOK_MIN_RACES = 100     # auto_promote.MIN_RACES: the first night a candidate can be promoted
FEW_DAYS = 10            # fewer race days than this: a day-block interval is itself too narrow, so it is marked


def day_block(rows, cand, champ, seed=''):
    """The PFS difference resampled by race day (races of one day kept together) + the number of judgements so far.
    lower_fixed_looks (lower bound at 5% / LOOKS_DIV) is a promotion condition from 2026-12-20; the rest is evidence."""
    g = {}
    for r in rows:
        if cand in r and champ in r:
            x = g.setdefault(str(r.get('day')), [0, 0, 0, 0, 0])
            x[0] += r[cand][0]; x[1] += r[cand][1]; x[2] += r[champ][0]; x[3] += r[champ][1]; x[4] += 1
    days = sorted(g)
    looks = cum = 0
    for d in days:
        cum += g[d][4]
        looks += cum >= LOOK_MIN_RACES
    out = {'days': len(days), 'looks': looks, 'few_days': len(days) < FEW_DAYS, 'ci90': None, 'p_one_sided': None,
           'lower_at_looks': None, 'lower_fixed_looks': None}
    if len(days) < 2:
        return out
    v = [g[d] for d in days]
    n = len(v)
    rng = random.Random(int(hashlib.sha256(f'DAY|{seed}|{cand}|{champ}|{n}'.encode()).hexdigest()[:12], 16))
    ds = []
    for _ in range(DAY_B):
        a = b = c = d = 0
        for _ in range(n):
            x = v[rng.randrange(n)]
            a += x[0]; b += x[1]; c += x[2]; d += x[3]
        ds.append(_pfs(a, b) - _pfs(c, d))
    ds.sort()
    out.update(ci90=[round(ds[int(0.05 * DAY_B)], 2), round(ds[int(0.95 * DAY_B) - 1], 2)],
               p_one_sided=round(sum(1 for x in ds if x <= 0) / DAY_B, 5),
               lower_at_looks=round(ds[int(ALPHA / max(looks, 1) * DAY_B)], 2),
               lower_fixed_looks=round(ds[int(ALPHA / LOOKS_DIV * DAY_B)], 2))
    return out


EXACT_FLIP_DAYS = 12      # 2^12 sign patterns are enumerated; above that FLIP_B random patterns
FLIP_B = 4000


def day_effect(rows, cand, champ, seed=''):
    """Which race days carry the difference (evidence only, n379). A day 'differs' when invest or payout differs; ahead /
    behind is the sign of the net (payout - invest) difference. sign_flip_p (one-sided) swaps candidate and champion on
    whole days; it assumes the two are exchangeable within a day and is descriptive, not a promotion condition."""
    g = {}
    for r in rows:
        if cand in r and champ in r:
            x = g.setdefault(str(r.get('day')), [0, 0, 0, 0])
            x[0] += r[cand][0]; x[1] += r[cand][1]; x[2] += r[champ][0]; x[3] += r[champ][1]
    v = [g[d] for d in sorted(g)]
    net = [(x[1] - x[0]) - (x[3] - x[2]) for x in v]
    moved = [x for x in v if x[:2] != x[2:]]
    out = {'days': len(v), 'differs': len(moved), 'ahead': sum(1 for n in net if n > 0),
           'behind': sum(1 for n in net if n < 0), 'few_differs': len(moved) < FEW_DAYS,
           'loo_min': None, 'loo_max': None, 'sign_flip_p': None, 'miss_all': None}
    if len(v) < 2:
        return out
    tot = [sum(x[i] for x in v) for i in range(4)]
    obs = _pfs(tot[0], tot[1]) - _pfs(tot[2], tot[3])
    loo = [_pfs(tot[0] - x[0], tot[1] - x[1]) - _pfs(tot[2] - x[2], tot[3] - x[3]) for x in v]
    # share of day resamples that contain none of the differing days (the difference is then exactly 0)
    out.update(loo_min=round(min(loo), 2), loo_max=round(max(loo), 2),
               miss_all=round((1 - len(moved) / len(v)) ** len(v), 5))
    if not moved:
        return out
    k = len(moved)

    def _flipped(mask):
        a, b, c, d = tot
        for i, x in enumerate(moved):
            if mask >> i & 1:
                a += x[2] - x[0]; b += x[3] - x[1]; c += x[0] - x[2]; d += x[1] - x[3]
        return _pfs(a, b) - _pfs(c, d) >= obs - 1e-9
    if k <= EXACT_FLIP_DAYS:
        p = sum(_flipped(m) for m in range(1 << k)) / (1 << k)
    else:
        rng = random.Random(int(hashlib.sha256(f'FLIP|{seed}|{cand}|{champ}|{k}'.encode()).hexdigest()[:12], 16))
        p = (1 + sum(_flipped(rng.getrandbits(k)) for _ in range(FLIP_B))) / (FLIP_B + 1)
    out['sign_flip_p'] = round(p, 5)
    return out


def _effect_md(e):
    if not e or e.get('loo_min') is None:
        return ''
    return (f"／差が出た日 {e['differs']}/{e['days']}日（上 {e['ahead']}・下 {e['behind']}）、1日除外の差 "
            f"{e['loo_min']:+}〜{e['loo_max']:+}pt、日の符号反転 片側p {e['sign_flip_p']}"
            + ('（差が出た日が少なく、下限が正でも根拠は弱い）' if e.get('few_differs') else ''))


MIN_GROUP = 3


def sign_consistency(rows, cand, champ, min_group=MIN_GROUP):
    """Per race day and per venue (key prefix): PFS difference sign. Groups with fewer than min_group races
    are not judged. Evidence only."""
    def _by(fn):
        g = {}
        for r in rows:
            if cand in r and champ in r:
                x = g.setdefault(fn(r), [0, 0, 0, 0, 0])
                x[0] += r[cand][0]; x[1] += r[cand][1]; x[2] += r[champ][0]; x[3] += r[champ][1]; x[4] += 1
        det = {k: round(_pfs(v[0], v[1]) - _pfs(v[2], v[3]), 2) for k, v in g.items() if v[4] >= min_group}
        pos = sum(1 for d in det.values() if d > 0)
        neg = sum(1 for d in det.values() if d < 0)
        return {'groups': len(det), 'ahead': pos, 'behind': neg, 'tied': len(det) - pos - neg,
                'share_ahead': round(pos / len(det), 3) if det else None,
                'small_groups': len(g) - len(det), 'by': det}
    return {'min_group': min_group, 'day': _by(lambda r: r.get('day')),
            'venue': _by(lambda r: str(r.get('key') or '').split('_')[0] or None)}


def ticket_change(rows, cand, champ):
    """How many of the compared races have tickets that really differ (a candidate that falls back to the delivered
    tickets adds races to the 100R count but no information). `at_30` = the same after the 30-point cut.
    Evidence only (Drive 精読 n371); the promotion rule still counts every race."""
    def _n(a, b):
        fp = [(r['tk'][a], r['tk'][b]) for r in rows
              if cand in r and champ in r and a in (r.get('tk') or {}) and b in (r.get('tk') or {})]
        same = sum(1 for x, y in fp if x == y)
        return {'known': len(fp), 'same': same, 'changed': len(fp) - same}
    return {**_n(cand, champ), 'at_30': _n('B6x' + cand, 'B6x' + champ)}


def _change_md(t):
    if not t or not t.get('known'):
        return ''
    c = t.get('at_30') or {}
    return (f"／券面が変わったレース {t['changed']}/{t['known']}R"
            + (f"（30点では {c['changed']}/{c['known']}R）" if c.get('known') else ''))


def _day_md(b):
    if not b or b.get('ci90') is None:
        return ''
    return (f"／開催日単位 90% {b['ci90'][0]}〜{b['ci90'][1]}（{b['days']}日、判定 {b['looks']}回目、"
            f"回数補正の下限 {b['lower_at_looks']}、昇格条件の下限〔5%/{LOOKS_DIV}〕{b.get('lower_fixed_looks')}" + ('、日数が少なく幅は狭めに出る' if b.get('few_days') else '') + '）')


def summarize(stats):
    """stats: {cid: paired(...)} -> k, Bonferroni and Holm flags per candidate (evidence)."""
    k = len(stats)
    thr = ALPHA / k if k else None
    order = sorted((cid for cid, s in stats.items() if s.get('p_one_sided') is not None),
                   key=lambda c: stats[c]['p_one_sided'])
    holm, still = {}, True
    for i, cid in enumerate(order):
        ok = still and stats[cid]['p_one_sided'] < ALPHA / (k - i)
        holm[cid] = ok
        still = ok
    per = {cid: {'raw_5pct': s.get('p_one_sided') is not None and s['p_one_sided'] < ALPHA,
                 'bonferroni': s.get('p_one_sided') is not None and s['p_one_sided'] < thr,
                 'holm': holm.get(cid, False)} for cid, s in stats.items()}
    best = max((c for c in stats if stats[c].get('diff') is not None), key=lambda c: stats[c]['diff'], default=None)
    return {'profile': PROFILE, 'k': k, 'alpha': ALPHA, 'bonferroni_threshold': round(thr, 5) if thr else None,
            'bootstrap_resamples': B, 'best_observed': best, 'per_candidate': per,
            'note': '証拠のみ。自動昇格の判定（Owner 固定の条件）は候補数の補正（Bonferroni・Holm）を使わない'}


def _sign_md(sg):
    if not sg:
        return ''
    out = []
    for k, nm in (('day', '開催日'), ('venue', '場')):
        x = sg.get(k) or {}
        if x.get('groups'):
            out.append(f"{nm} {x['ahead']}/{x['groups']} で上")
    return ('／符号一致 ' + '・'.join(out)) if out else ''


def md(rec):
    m = rec.get('multiplicity')
    if not m:
        return ''
    L = ['', f"### 多重比較と検出力（証拠のみ、候補 k={m['k']}、Bonferroni {m['bonferroni_threshold']}）", '']
    for cid, e in (rec.get('evaluated') or {}).items():
        s = e.get('stats') or {}
        if s.get('diff') is None:
            continue
        f = m['per_candidate'].get(cid, {})
        L.append(f"- {cid}：差 {s['diff']:+}pt（90% {s['ci90'][0]}〜{s['ci90'][1]}）／片側p {s['p_one_sided']}"
                 f"／k補正 {'有意' if f.get('bonferroni') else '有意でない'}／100Rで検出できる最小差 {s['mde_100']}pt"
                 + _day_md(s.get('day_block')) + _effect_md(s.get('day_effect')) + _sign_md(s.get('sign')) + _change_md(s.get('ticket_change')))
    return '\n'.join(L) + '\n'
