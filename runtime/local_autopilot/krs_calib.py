"""KRS calibration baseline for LOCAL (Owner 2026-11-26 19:53 「進めて」 for Claude's 19:4x proposal on ChatGPT KCP v1.0).

Measurement only (Phase 2 "現行誤差測定"): KRS-Engine, parameter_map, the formal ranking, MEC and tickets are untouched;
SSR stays an uncalibrated simulation frequency (no EV / Kelly). Any change found here goes in as a new candidate through
the automatic Forward OOS like every other one.

Per settled formal race (<day>/formal/<KEY>.krs_prediction_utility.json + <day>/<KEY>.result.json + the PAPER record
<day>/<KEY>.json for the market odds and the PAPER win rate, + <day>/formal/<KEY>.summary.json for the formal ranking):
  CAL-05 probability: winner log loss / Brier (one-of-N) and top-3 Brier for
         KRS  = SSR-W normalised over the field (SSR-T3 / 3 for top 3),
         PAPER = the PAPER model's p_win (uncalibrated),
         MKT  = 1/odds normalised (the market, with the take removed by normalising);
         reliability (10 bins) and ECE; a one-parameter temperature T fitted on the earlier 60 % of race days and
         tested on the later 40 % (grid; time split by day, all horses and revisions of a race stay together).
  CAL-03 stage: predicted 1角 / 4角 median vs the official passing order when the result page gave it
         (result.json 'corners', recorded from 2026-11-26): MAE in positions, share of actual positions inside the
         p25-p75 band (nominal 50 %), predicted leader actually 1st at 1角, front 3 at 1角 still front 3 at 4角
         (predicted vs actual rate). Races without passing order are counted, not guessed.
  CAL-06 increment: winner's rank under SSR-W vs under the formal ranking (better / same / worse), top-3 AUC.
"""
from __future__ import annotations

import json
import math
from datetime import date
from pathlib import Path

PROFILE = 'KM-LOCAL-KRS-CALIB-BASELINE-v1.0-20261126'
EPS = 1e-6
TRAIN_SHARE = 0.6
T_GRID = [round(0.4 + 0.05 * i, 2) for i in range(53)]   # 0.40 .. 3.00


def _load(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def _norm(d):
    s = sum(v for v in d.values() if v and v > 0)
    return {h: (v / s if s and v and v > 0 else 0.0) for h, v in d.items()}


def _corners(res):
    from runtime.local_autopilot import hist_stats
    cs = hist_stats.official_corners(res.get('corners'))
    if not cs:
        return None, None, None
    site = hist_stats.named_site(res.get('corners'))               # #798 追試：名前があれば名前で、飛び・2周は保留
    if site == 'COUNT':
        site = hist_stats.first_site(cs)
    return hist_stats.corner_positions(cs[0]), hist_stats.corner_positions(cs[-1]), site


def _hist_corners(root):
    """Official passing order for races settled before result.json kept it: NAR monthly CSVs (the Owner's ZIPs) and
    the Rakuten result backfill, via hist_stats.load_sources. {VEN_YYYYMMDD_Rnn: (first, last, first_site)}; {} if none."""
    import os
    try:
        from runtime.local_autopilot import hist_stats
        races, _ = hist_stats.load_sources(Path(root), os.environ.get('KM_LOCAL_NAR_ROOT'), kaku=True)
    except Exception:
        return {}
    return {rid: (r.get('first_corner') or None, r.get('last_corner') or None, r.get('first_site')) for rid, r in races.items()
            if r.get('first_corner') and r.get('last_corner')}


def intact_distribution(rows, tol=1e-3):
    """#800 追試2（2026-12-22 Drive 精読 HQ3_LOCAL_CP024 L24_ONE）：不出走の除外と再正規化の前に、生の SSR 表が
    壊れていないかを見る。馬番の欠け・重複、SSR-W / SSR-T3 の欠け・数値でない値・範囲外、SSR-W の総和の1からの
    食い違い、SSR-W > SSR-T3 のどれかがあれば False（SSR-T3 の総和3は実データでは成り立つが、既存の試験用の表に
    合わないものがあるので見ない）。実測の 0 はそのまま有効（欠けた値を 0 として再正規化すると、
    1頭のキーが欠けただけで他馬の勝率が上がり、候補の採否が反転し得る）。実データ 2,109 件はすべて通る（誤差最大 1e-16）。"""
    if not isinstance(rows, list) or len(rows) < 5 or not all(isinstance(t, dict) for t in rows):
        return False
    ids = []
    for t in rows:
        h = t.get('horse_no')
        # #800 追試4（HQ3_LOCAL_CP026）：小数の馬番（3.5 → 3 の切り捨て）や真偽値を馬番として通さない
        if isinstance(h, bool) or (isinstance(h, float) and not h.is_integer()):
            return False
        try:
            ids.append(int(h))
        except (TypeError, ValueError):
            return False
    if any(h <= 0 for h in ids) or len(set(ids)) != len(ids):
        return False
    for key in ('SSR-W', 'SSR-T3'):
        vals = [t.get(key) for t in rows]
        if not all(type(x) in (int, float) and math.isfinite(x) and 0 <= x <= 1 for x in vals):
            return False
    if abs(math.fsum(t['SSR-W'] for t in rows) - 1.0) > tol:
        return False
    return all(t['SSR-W'] <= t['SSR-T3'] + 1e-9 for t in rows)


def t3_total_ok(rows, tol=1e-3):
    """#800 追試4（2026-12-22 Drive 精読 HQ3_LOCAL_CP026 ISOLATED.patch）：不出走の除外前の生の表で SSR-T3 の総和が3か。
    件数だけ揃う異常表（総量の食い違い）を採否の比較に入れないための入口の検査。既存の試験用の表に合わないものが
    あるので intact_distribution には入れず、判定日を指定した採否の比較（compare_variants(through=...)）だけで使う。"""
    try:
        return abs(math.fsum(float(t['SSR-T3']) for t in rows) - 3.0) <= tol
    except (TypeError, ValueError, KeyError):
        return False


def _comparison_rows(rows, through=None):
    """#800 追試2：採否の比較に使う行。日付が正しい ISO 形式で、判定日 through 以前のものだけ（両腕に同じ上限）。
    同じ (日, レース) が片腕に2行以上あるものは両方とも外す。"""
    from collections import Counter
    ok = []
    for r in rows:
        d = r.get('day')
        try:
            if date.fromisoformat(d).isoformat() != d:
                continue
        except (TypeError, ValueError):
            continue
        if through is None or d <= through:
            ok.append(r)
    n = Counter((r['day'], r['key']) for r in ok)
    return [r for r in ok if n[(r['day'], r['key'])] == 1]


def _labels(xs):
    """#800 追試6（2026-12-22 Drive 精読 HQ3_LOCAL_CP029 ISOLATED.patch・L29_TYPES）：着順・取消・正式順位の馬番を
    同じ規則で読む。整数か、4桁以内の半角数字の文字列だけ（旧い読取器の '6' を残す）。真偽値・小数・空白付き・重複・
    0以下が一つでもあれば None（推測で補わない）。取消が数値の 6 と文字列の '6' で別物になり、架空100対の比較が
    数値なら99対で KEEP・文字列なら100対で ADOPT に分かれた。"""
    if not isinstance(xs, list):
        return None
    out = []
    for v in xs:
        if type(v) is int:
            h = v
        elif isinstance(v, str) and v.isascii() and v.isdecimal() and len(v) <= 4:
            h = int(v)
        else:
            return None
        if h <= 0 or h in out:
            return None
        out.append(h)
    return out


def _cal06_rank(fs, gone, summ):
    """正式順位（formal/<key>.summary.json の ranking）を同じ規則で読み、取消を除いた集合が KRS の表と一致するときだけ
    返す。壊れた順位・一致しない順位は [] （CAL06 の対象外。例外で全体を止めない）。"""
    seq = _labels(fs.get('ranking')) if isinstance(fs, dict) else None
    if not seq:
        return []
    live = [x for x in seq if x not in gone]
    return live if set(live) == set(summ) else []


def races(root, research=None):
    """research=None: the formal KRS; research='HOLD15' etc.: the after-result research re-run of the same race
    (krs_research.py), only for races that have one."""
    out = []
    hist = None
    for dd in sorted(Path(root).glob('20??-??-??')):
        pat = f'*.krs_research_{research}.json' if research else '*.krs_prediction_utility.json'
        for f in sorted((dd / 'formal').glob(pat)):
            key = f.name.split('.')[0]
            res = _load(dd / f'{key}.result.json')
            ku = _load(f)
            if not isinstance(res, dict) or not isinstance(ku, dict):
                continue
            order = _labels(res.get('order'))                        # #800 追試6：着順・取消を同じ型の規則で
            scratched = _labels(res.get('non_starters') or [])
            if not order or len(order) < 5 or scratched is None or not set(order).isdisjoint(scratched):
                continue
            if not intact_distribution(ku.get('summary')):          # #800 追試2（2026-12-22）：欠け・重複は 0 とみなさない
                continue
            gone = set(scratched)
            summ = {int(s['horse_no']): s for s in ku.get('summary') or [] if int(s['horse_no']) not in gone}
            if len(summ) < 5:
                continue
            pap = _load(dd / f'{key}.json') or {}
            rk = {int(r['no']): r for r in (pap.get('prediction') or {}).get('ranking') or []}
            fs = _load(dd / 'formal' / f'{key}.summary.json') or {}
            fc, lc, site = _corners(res)
            if not fc:
                if hist is None:
                    hist = _hist_corners(root)
                v, rn = key.split('_')[0], int(key.split('_')[1])
                fc, lc, site = hist.get(f"{v}_{dd.name.replace('-', '')}_R{rn:02d}", (None, None, None))
            out.append({'t3_total_ok': t3_total_ok(ku['summary']),
                        'day': dd.name, 'key': key, 'venue': key.split('_')[0], 'order': order,
                        'krs_w': _norm({h: s.get('SSR-W') or 0 for h, s in summ.items()}),
                        'krs_t3': {h: min(1.0, (s.get('SSR-T3') or 0)) for h, s in summ.items()},
                        'pos': {h: s.get('positions') or {} for h, s in summ.items()},
                        'paper_w': _norm({h: (rk.get(h) or {}).get('p_win') or 0 for h in summ}),
                        'mkt_w': _norm({h: 1 / (rk.get(h) or {}).get('win') if (rk.get(h) or {}).get('win') else 0 for h in summ}),
                        'formal_rank': _cal06_rank(fs, gone, summ),
                        'first_corner': fc, 'last_corner': lc, 'first_site': site})
    return out


def _temper(p, t):
    w = {h: math.exp(math.log(max(v, EPS)) / t) for h, v in p.items()}
    return _norm(w)


def _win_scores(rows, src, t=1.0):
    ll, br, n, zero = 0.0, 0.0, 0, 0
    bins = [[0, 0.0, 0] for _ in range(10)]
    for r in rows:
        p = r[src]
        if not any(p.values()):
            continue
        if t != 1.0:
            p = _temper(p, t)
        w = r['order'][0]
        zero += p.get(w, 0) <= 0
        ll += -math.log(max(p.get(w, 0), EPS))
        br += sum((v - (h == w)) ** 2 for h, v in p.items())
        n += 1
        for h, v in p.items():
            b = min(9, int(v * 10))
            bins[b][0] += 1
            bins[b][1] += v
            bins[b][2] += int(h == w)
    if not n:
        return None
    tot = sum(b[0] for b in bins)
    ece = sum(abs(b[1] / b[0] - b[2] / b[0]) * b[0] / tot for b in bins if b[0])
    return {'races': n, 'winner_at_zero': zero, 'log_loss': round(ll / n, 4), 'brier': round(br / n, 4), 'ece': round(ece, 4),
            'reliability': [{'bin': f'{i / 10:.1f}-{(i + 1) / 10:.1f}', 'n': b[0],
                             'mean_pred': round(b[1] / b[0], 3) if b[0] else None,
                             'actual': round(b[2] / b[0], 3) if b[0] else None} for i, b in enumerate(bins)]}


def _t3_brier(rows):
    s, n = 0.0, 0
    for r in rows:
        top = set(r['order'][:3])
        s += sum((v - (h in top)) ** 2 for h, v in r['krs_t3'].items()) / len(r['krs_t3'])
        n += 1
    return round(s / n, 4) if n else None


def _fit_t(rows, src):
    best = None
    for t in T_GRID:
        sc = _win_scores(rows, src, t)
        if sc and (best is None or sc['log_loss'] < best[1]):
            best = (t, sc['log_loss'])
    return best[0] if best else 1.0


def _stage(rows):
    have = [r for r in rows if r['first_corner'] and r['last_corner']]
    # #798: the first recorded order is the 1角 only when the race runs 1-2-3-4. A 3角→4角 race is compared at 3角, a
    # 2角 start has no KRS position, and on two laps the pass is ambiguous: counted in first_site, not scored as 1角.
    site = lambda r: r.get('first_site', '1角') or 'AMBIGUOUS'
    sites = {}
    for r in have:
        sites[site(r)] = sites.get(site(r), 0) + 1
    st = {'races_with_passing_order': len(have), 'races_without': len(rows) - len(have), 'first_site': sites}
    sub_err, sub_n = 0.0, 0                                          # #798 追試：4角の予測が無く3角で代用した馬は別に数える
    for cn, key in (('1角', 'first_corner'), ('3角', 'first_corner'), ('4角', 'last_corner')):
        err, inside, n = 0.0, 0, 0
        for r in have:
            if key == 'first_corner' and site(r) != cn:
                continue
            for h, p in r['pos'].items():
                q = p.get(cn)
                a = r[key].get(h)
                if cn == '4角' and not q and p.get('3角') and a is not None and p['3角'].get('median') is not None:
                    sub_err += abs(p['3角']['median'] - a)
                    sub_n += 1
                    continue
                if not q or a is None or q.get('median') is None:
                    continue
                err += abs(q['median'] - a)
                inside += int((q.get('p25') or q['median']) <= a <= (q.get('p75') or q['median']))
                n += 1
        st[cn] = {'horses': n, 'mae_positions': round(err / n, 2) if n else None,
                  'inside_p25_p75': round(inside / n, 3) if n else None, 'nominal': 0.5}
    st['4角_substituted_from_3角'] = {'horses': sub_n, 'mae_positions': round(sub_err / sub_n, 2) if sub_n else None}
    lead_ok = lead_n = keep_pred = keep_act = keep_n = 0
    for r in have:
        if site(r) != '1角':
            continue
        med = {h: (p.get('1角') or {}).get('median') for h, p in r['pos'].items() if (p.get('1角') or {}).get('median') is not None}
        if not med:
            continue
        lead = min(med, key=lambda h: med[h])
        lead_n += 1
        lead_ok += int(r['first_corner'].get(lead) == 1)
        front_act = {h for h, v in r['first_corner'].items() if v <= 3}
        for h in front_act:
            keep_n += 1
            keep_act += int((r['last_corner'].get(h) or 99) <= 3)
            q4 = (r['pos'].get(h) or {}).get('4角') or {}
            keep_pred += int((q4.get('median') or 99) <= 3)
    st['predicted_leader_led_1角'] = round(lead_ok / lead_n, 3) if lead_n else None
    st['front3_stays_front3'] = {'horses': keep_n, 'predicted': round(keep_pred / keep_n, 3) if keep_n else None,
                                 'actual': round(keep_act / keep_n, 3) if keep_n else None}
    return st


def _auc_t3(score, order):
    top = set(order[:3])
    P = [score[h] for h in score if h in top]
    N = [score[h] for h in score if h not in top]
    if not P or not N:
        return None
    return sum(1.0 if p > n else 0.5 if p == n else 0.0 for p in P for n in N) / (len(P) * len(N))


def _increment(rows):
    better = same = worse = 0
    ak, af = [], []
    for r in rows:
        if not r['formal_rank']:
            continue
        w = r['order'][0]
        kr = sorted(r['krs_w'], key=lambda h: -r['krs_w'][h])
        a, b = (kr.index(w) if w in kr else 99), (r['formal_rank'].index(w) if w in r['formal_rank'] else 99)
        better += a < b
        same += a == b
        worse += a > b
        ak.append(_auc_t3(r['krs_t3'], r['order']))
        n = len(r['formal_rank'])
        af.append(_auc_t3({h: n - i for i, h in enumerate(r['formal_rank'])}, r['order']))
    m = lambda xs: round(sum(x for x in xs if x is not None) / max(1, sum(x is not None for x in xs)), 3)
    return {'winner_rank_krs_better': better, 'same': same, 'worse': worse,
            'auc_top3_krs': m(ak), 'auc_top3_formal_ranking': m(af)}


def evaluate(root):
    R = races(root)
    rep = {'profile': PROFILE, 'races': len(R), 'days': sorted({r['day'] for r in R}),
           'notice': 'SSR は未較正のシミュレーション頻度。補正値は研究のみで EV・Kelly・購入方針に使わない'}
    if not R:
        return rep
    days = rep['days']
    cut = days[max(1, int(len(days) * TRAIN_SHARE)) - 1] if len(days) > 1 else days[-1]
    tr = [r for r in R if r['day'] <= cut]
    te = [r for r in R if r['day'] > cut] or tr
    prob = {s: _win_scores(R, s) for s in ('krs_w', 'paper_w', 'mkt_w')}
    temp = {}
    for s in ('krs_w', 'paper_w'):
        t = _fit_t(tr, s)
        temp[s] = {'T_fitted_on_train': t, 'train_days': f'{tr[0]["day"]}〜{cut}', 'test_days': f'{te[0]["day"]}〜{te[-1]["day"]}',
                   'test_log_loss_identity': (_win_scores(te, s) or {}).get('log_loss'),
                   'test_log_loss_tempered': (_win_scores(te, s, t) or {}).get('log_loss'),
                   'test_log_loss_market': (_win_scores(te, 'mkt_w') or {}).get('log_loss')}
    ven = {}
    for r in R:
        ven.setdefault(r['venue'], []).append(r)
    try:
        rep['variants'] = compare_variants(root)
    except Exception as exc:
        rep['variants_error'] = f'{type(exc).__name__}:{str(exc)[:120]}'
    rep.update(probability=prob, krs_top3_brier=_t3_brier(R), temperature=temp, stage=_stage(R),
               increment=_increment(R),
               by_venue={v: {'races': len(x), 'krs_log_loss': (_win_scores(x, 'krs_w') or {}).get('log_loss'),
                             'mkt_log_loss': (_win_scores(x, 'mkt_w') or {}).get('log_loss'),
                             **{k: v2 for k, v2 in _increment(x).items() if k in ('winner_rank_krs_better', 'same', 'worse')}}
                         for v, x in sorted(ven.items()) if len(x) >= 20})
    return rep


def _pair_consistent(a, b):
    """同じレースの正式 KRS（a）と研究版（b）の行が、同じ結果・同じ対象馬で比べられるか（#800 追試3）。"""
    ids = set(a['krs_w'])
    if set(b['krs_w']) != ids or set(a['krs_t3']) != ids or set(b['krs_t3']) != ids:
        return False
    o = a['order']
    return o == b['order'] and len(o) == len(set(o)) and set(o) <= ids


def _paired_auc(rows):
    """KRS 同士の3着内 AUC（#800 追試5、2026-12-22 Drive 精読 HQ3_LOCAL_CP027 ISOLATED.patch・L27_MAIN/L27_MASK）。
    _increment の auc_top3_krs は正式順位の無い行を飛ばすので、正式順位だけを隠すと同じ KRS・同じ結果でも AUC が
    0.732/0.731→0/0 に変わった（架空の全件マスク）。採否の比較では正式順位に依らず両腕の行全部で計算する。
    1行でも計算できなければ None（推測で埋めない）。CAL06 の正式順位との比較（_increment）は変えない。"""
    vals = [_auc_t3(r['krs_t3'], r['order']) for r in rows]
    return round(sum(vals) / len(vals), 3) if vals and None not in vals else None


def compare_variants(root, through=None):
    """Formal KRS vs each research variant on exactly the same races (CAL-01/02 shadow comparison).
    through: 判定日（ISO）。これより後の日の行は両腕とも使わない（#800 追試2）。"""
    from runtime.local_autopilot import krs_research
    out = {}
    for name in list(krs_research.VARIANTS) + ['BASE']:
        V = _comparison_rows(races(root, name), through)
        if not V:
            continue
        keys = {(r['day'], r['key']) for r in V}
        B = [r for r in _comparison_rows(races(root), through) if (r['day'], r['key']) in keys]
        both = {(r['day'], r['key']) for r in B}                        # #800: a race only one side has counts for neither
        V = [r for r in V if (r['day'], r['key']) in both]
        # #800 追試（2026-12-22）：どちらかの腕で勝者評価に使えない（SSR-W が全馬0）・対象馬の集合が違う対は両腕から外す
        vk = {(r['day'], r['key']): r for r in V}
        ok = {k for k, r in ((( r['day'], r['key']), r) for r in B)
              if k in vk and any(r['krs_w'].values()) and any(vk[k]['krs_w'].values())
              and set(r['krs_w']) == set(vk[k]['krs_w'])}
        usable = len(ok)
        # #800 追試3（2026-12-22 Drive 精読 HQ3_LOCAL_CP025 ISOLATED.patch）：結果の定義や対象が両腕で食い違う対が
        # 件数だけ揃う例（架空100対で公開判定 ADOPT・隔離案 KEEP）→ 両腕の着順・着順の重複・着順の馬が対象内・
        # SSR-T3 の対象馬の集合が同じ対だけを使う
        bk = {(r['day'], r['key']): r for r in B}
        ok = {k for k in ok if _pair_consistent(bk[k], vk[k])}
        # #800 追試4：判定日つきの採否の比較では、どちらかの腕の生の表で SSR-T3 の総和が3でない対も外す
        if through is not None:
            ok = {k for k in ok if bk[k].get('t3_total_ok', True) and vk[k].get('t3_total_ok', True)
                  and len(bk[k]['order']) >= 3 and len(bk[k]['krs_w']) > 3}     # #800 追試5：3着内と圏外が両方ある対だけ
        dropped = len(both & set(vk)) - len(ok)
        B = [r for r in B if (r['day'], r['key']) in ok]
        V = [r for r in V if (r['day'], r['key']) in ok]
        row = {}
        for lab, R in (('formal', B), (name, V)):
            st = _stage(R)
            ws = _win_scores(R, 'krs_w') or {}
            row[lab] = {'races': len(R), 'log_loss': ws.get('log_loss'), 'ece': ws.get('ece'),
                        'front3_stays_front3': st['front3_stays_front3'], '1角_mae': st['1角']['mae_positions'],
                        '4角_mae': st['4角']['mae_positions'], 'auc_top3': (_increment(R)['auc_top3_krs'] if through is None else _paired_auc(R))}
        row['unusable_pairs_dropped'] = dropped
        row['inconsistent_pairs_dropped'] = usable - len(ok)       # 上の dropped の内訳（#800 追試3 で外した対）
        out[name] = row
    return out


def md(rep):
    from runtime.local_autopilot.index_health import VENUE_JA
    if not rep.get('races'):
        return '### KRS の較正測定\n\n対象レースなし\n'
    p, t, s, inc = rep['probability'], rep['temperature'], rep['stage'], rep['increment']
    L = [f"### KRS の較正測定（{rep['days'][0]}〜{rep['days'][-1]}・確定{rep['races']}R）", '',
         '測定のみ。KRS・係数・正式順位・買い目は変更していません。SSR は未較正の頻度で、補正値も研究用です。', '',
         '**勝ち馬の確率（小さいほど良い）**', '', '| 確率の出どころ | 対数損失 | Brier | ECE |', '|---|---|---|---|']
    for k, nm in (('krs_w', 'KRS（SSR-W）'), ('paper_w', 'PAPER の勝率'), ('mkt_w', '市場（単勝オッズ）')):
        x = p.get(k) or {}
        L.append(f"| {nm} | {x.get('log_loss')} | {x.get('brier')} | {x.get('ece')} |")
    z = (p.get('krs_w') or {}).get('winner_at_zero')
    if z:
        L.append(f"- KRS が勝ち頻度0（5,000回で一度も勝たない）とした馬が勝ったレース：{z}R（対数損失を大きく悪化させる主因）")
    k = t.get('krs_w') or {}
    T = k.get('T_fitted_on_train') or 1
    L += ['', f"- 温度補正（{k.get('train_days')} で T を決め、{k.get('test_days')} で試験）：KRS の T={T}"
              f"（{'1より大＝KRSは自信過剰、ならす方向' if T > 1 else '1より小＝KRSは控えめ、尖らせる方向' if T < 1 else '補正不要'}）、"
              f"試験の対数損失 {k.get('test_log_loss_identity')} → {k.get('test_log_loss_tempered')}（市場 {k.get('test_log_loss_market')}）"]
    rel = [b for b in (p.get('krs_w') or {}).get('reliability') or [] if b['n']]
    if rel:
        L.append('- KRS の信頼度（予測の帯→実際の勝率）：' + '、'.join(f"{b['bin']} {b['mean_pred']:.2f}→{b['actual']:.2f}（{b['n']}頭）" for b in rel))
    L.append(f"- 3着内（SSR-T3）の Brier：{rep.get('krs_top3_brier')}")
    L += ['', '**位置の再現（1角・4角）**', '']
    if s['races_with_passing_order']:
        for cn in ('1角', '3角', '4角'):
            x = s[cn]
            L.append(f"- {cn}：平均ずれ {x['mae_positions']} 頭分、予測の幅（p25〜p75）に入った割合 {x['inside_p25_p75']}（名目 0.5）・{x['horses']}頭")
        f3 = s['front3_stays_front3']
        L.append(f"- 予測の先頭馬が実際に1角先頭：{s['predicted_leader_led_1角']}／1角3番手内の馬が4角も3番手内：予測 {f3['predicted']}・実際 {f3['actual']}（{f3['horses']}頭）")
    L.append(f"- 通過順あり {s['races_with_passing_order']}R・なし {s['races_without']}R（結果ページの通過順は 11/26 から記録、それ以前は NAR 月次 CSV・結果ページの過去分で補完）")
    L += ['', '**KRS を使う価値（29指数の正式順位との比較）**', '',
          f"- 勝ち馬の順位：KRS が上 {inc['winner_rank_krs_better']}R・同じ {inc['same']}R・下 {inc['worse']}R",
          f"- 3着内 AUC：KRS {inc['auc_top3_krs']}／正式順位 {inc['auc_top3_formal_ranking']}"]
    cv = rep.get('variants') or {}
    if cv:
        L += ['', '**係数を変えた再計算（研究・結果確定後に同じ入力・同じ乱数で再実行）**', '',
              '| 比較 | R | 勝ち 対数損失 | 3着内 AUC | 1角3番手内→4角3番手内（予測/実際） | 4角ずれ |', '|---|---|---|---|---|---|']
        for name, row in cv.items():
            for lab, x in row.items():
                if not isinstance(x, dict):      # 件数（unusable_pairs_dropped など）は表の行ではない（2026-12-28 KRS_CALIB_FAIL）
                    continue
                f3 = x['front3_stays_front3']
                L.append(f"| {'正式 KRS' if lab == 'formal' else lab} | {x['races']} | {x['log_loss']} | {x['auc_top3']} | "
                         f"{f3['predicted']}/{f3['actual']} | {x['4角_mae']} |")
            drop = {k: v for k, v in row.items() if not isinstance(v, dict)}
            if drop:
                L.append(f"| （{name} 除外した対） | " + '、'.join(f'{k}={v}' for k, v in drop.items()) + ' | | | | |')
    bv = rep.get('by_venue') or {}
    if bv:
        L += ['', '| 競馬場 | R | KRS 対数損失 | 市場 | 勝ち馬順位 KRS上/同/下 |', '|---|---|---|---|---|']
        for v, x in bv.items():
            L.append(f"| {VENUE_JA.get(v, v)} | {x['races']} | {x['krs_log_loss']} | {x['mkt_log_loss']} | "
                     f"{x['winner_rank_krs_better']}/{x['same']}/{x['worse']} |")
    return '\n'.join(L) + '\n'


def weekly(root, today):
    d = Path(root) / 'krs_calib'
    d.mkdir(exist_ok=True)
    wk = date.fromisoformat(today).isocalendar()[:2]
    for f in d.glob('20??-??-??.json'):
        if date.fromisoformat(f.stem).isocalendar()[:2] == wk:
            m = f.with_suffix('.md')
            if m.exists():
                return None
            # json は書けたが md で落ちた週（2026-12-28）：同じ json から md だけ作り直す
            text = md(json.loads(f.read_text()))
            m.write_text(text)
            return text
    rep = evaluate(root)
    rep['day'] = today
    (d / f'{today}.json').write_text(json.dumps(rep, ensure_ascii=False, indent=1) + '\n')
    text = md(rep)
    (d / f'{today}.md').write_text(text)
    return text
