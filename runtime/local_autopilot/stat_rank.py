"""Independent statistical challenger to the formal ranking (ChatGPT 12/03 「独立した予測モデルによる競争研究」:
Learning to Rank, Benter-style combination with the market, regularisation; Owner 2026-11-28 「改善は承認無しで」).

Same information as the formal prediction, frozen before the start: the 29 indices of the formal Full29 (z-scored
within the race, missing = race mean) and the win odds in the signed SOURCE (log implied probability, z-scored).
Model: a Plackett-Luce ranking model (conditional logit, McFadden / Benter 1994) fitted on the first three places of
every settled race, with an L2 penalty (ridge) that keeps correlated indices stable. Three arms:
    OWN  — 29 indices only (is the formal *integration* the weak part?)
    MKT  — market only (the baseline every model must beat)
    BOTH — 29 indices + market (Benter's combination)
WALK-FORWARD only: the model used for day D is fitted on races before D (models/<D>.json, written each night for
the next day), so every evaluated race is out of sample. Nothing here changes the delivered tickets; the ticket
candidates GEN:STATRANK:v=0/1 (OWN / BOTH ranking through the same MEC, 60-point cap and G008 head rule) are judged
by auto_promote / venue_improve like any other candidate. The scores are uncalibrated preferences: never EV / Kelly.
"""
from __future__ import annotations

import json
import math
from datetime import date, timedelta
from pathlib import Path

import numpy as np

PROFILE = 'KM-LOCAL-STAT-RANK-v1.0-20261204'
L2 = 1.0
MIN_TRAIN_RACES = 150
ARMS = {'OWN': 'own', 'MKT': 'mkt', 'BOTH': 'both'}


def _load(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def _odds(receipt):
    out = {}
    try:   # the runner list sits in artifact.declared_runner_universe (frozen before the start)
        ev = receipt['artifact']
    except (KeyError, TypeError):
        return out

    def walk(o):
        if isinstance(o, dict):
            if 'win_odds' in o and ('horse_no' in o or 'runner_id' in o):
                try:
                    v = float(o['win_odds'])
                    if v > 0:
                        out[int(o.get('horse_no') or o.get('runner_id'))] = v
                except (TypeError, ValueError):
                    pass
                return
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(ev)
    return out


def features(full29, odds):
    """-> (horses, X_idx [n x 29], x_mkt [n]) z-scored within the race."""
    from runtime.local_autopilot.kiep import INDEX_IDS
    hs = [int(r.get('no') or r.get('horse_no') or r.get('runner_id')) for r in full29['runners']]
    X = np.zeros((len(hs), len(INDEX_IDS)))
    for j, idx in enumerate(INDEX_IDS):
        col = [r.get('indices', {}).get(idx) for r in full29['runners']]
        v = np.array([c if isinstance(c, (int, float)) else np.nan for c in col], float)
        if np.all(np.isnan(v)):
            continue
        m, s = np.nanmean(v), np.nanstd(v)
        v = np.where(np.isnan(v), m, v)
        X[:, j] = (v - m) / s if s > 1e-9 else 0.0
    mk = np.array([math.log(1.0 / odds[h]) if h in odds else np.nan for h in hs])
    if np.all(np.isnan(mk)):
        mk = np.zeros(len(hs))
    else:
        m, s = np.nanmean(mk), np.nanstd(mk)
        mk = np.where(np.isnan(mk), m, mk)
        mk = (mk - m) / s if s > 1e-9 else np.zeros(len(hs))
    return hs, X, mk


def design(X, mk, arm):
    return X if arm == 'OWN' else mk[:, None] if arm == 'MKT' else np.hstack([X, mk[:, None]])


def race_src(day_dir, key):
    # Preserve the two-item API and the same source decision.
    return _selected_src(day_dir, key)[:2]


def _selected_src(day_dir, key):
    """Read the candidate artifacts and identify the actual path, not a claim of delivery."""
    dd = Path(day_dir)
    for fd in (dd / 'formal' / 'rev2', dd / 'formal'):
        f = _load(fd / f'{key}.full29.json')
        r = _load(fd / f'{key}.source_receipt.json')
        if f and r and (fd.name != 'rev2' or (fd / f'{key}.result.json').exists() or (fd / f'{key}.summary.json').exists()):
            return f, _odds(r), ('rev2' if fd.name == 'rev2' else 'rev1')
    return None, {}, None


def _revision_snapshot(day):
    # An absent or unreadable declaration is unknown. Never infer delivery.
    try:
        races = _load(day / 'queue.json')['races']
        return {k: r.get('formal_effective') for k, r in races.items() if isinstance(r, dict)}
    except (TypeError, KeyError, ValueError, AttributeError, OSError, RecursionError):
        return {}


def _runner_no(v):
    """1..18 as int from an int or an ASCII decimal string; None otherwise (bool is not a number)."""
    if type(v) is int:
        n = v
    elif type(v) is str and v.strip().isascii() and v.strip().isdecimal():
        digits = v.strip().lstrip('0')
        if not 1 <= len(digits) <= 2:
            return None
        n = int(digits)
    else:
        return None
    return n if 1 <= n <= 18 else None


def _training_target(hs, res):
    """(gone, top3) for training, or None to skip the race (Drive n518, Astra HQ3 FAMILY_PFS CP012 TGT).
    Non-starters given as strings ("2") were not removed from the order (int 2 not in {"2"}), so a
    withdrawn runner could stay in the training target. Normalise both lists to ints; skip (never guess)
    when the order holds a duplicate or an unreadable number. Real data: 0 targets changed (CP012, 190 races)."""
    # Drive n519 (Astra HQ3 LOCAL CP084): a scalar "12" is not the runners 1 and 2. Only lists are read;
    # a non-list order or non-starter field skips the race (real data: every field is a list, 0 races change).
    if not isinstance(res, dict) or not isinstance(res.get('order'), list):
        return None
    if any(res.get(k) is not None and not isinstance(res[k], list) for k in ('non_starters', 'non_starters_inferred')):
        return None
    if (not isinstance(hs, list) or any(type(x) is not int or not 1 <= x <= 18 for x in hs)
            or len(set(hs)) != len(hs)):
        return None
    order = [_runner_no(h) for h in res['order']]
    if None in order or len(set(order)) != len(order):
        return None
    gone = set()
    for k in ('non_starters', 'non_starters_inferred'):
        for h in res.get(k) or []:
            n = _runner_no(h)
            if n is not None:
                gone.add(n)
    # Do not promote the fourth finisher if an actual finisher is absent from the field.
    if any(h not in hs and h not in gone for h in order):
        return None
    top = [h for h in order if h not in gone and h in hs][:3]
    return gone, top


def _malformed_non_starters(res):
    """Number of non-starter elements that are not a readable runner number (Drive n524, Astra HQ3 LOCAL CP093
    L108_BAD_CELL). _training_target ignores them, so a withdrawn runner may stay in the target unseen. Record only:
    the race is kept (CP093: blanket exclusion of such rows is not recommended; recover from the source first)."""
    return sum(1 for k in ('non_starters', 'non_starters_inferred') if isinstance(res.get(k), list)
               for h in res[k] if _runner_no(h) is None)


def _coerced_runner_ids(full29):
    """Runners whose number is not a clean runner number before features() casts it with int() (Drive n525,
    Astra HQ3_LOCAL_CP098 L113_TRAINING_IDS): 1.7 and True both become 1 and pass the later checks unseen.
    Counts the value features() reads (no, else horse_no, else runner_id) that _runner_no would not accept
    (float incl. 3.0, bool, None, out of range, non-decimal text). Record only: rows and features are unchanged
    (CP098: quarantining rows before the source is recovered can lose information; old tables keep no raw types).
    The win-odds side (_odds) is not covered here."""
    try:
        runners = full29.get('runners') or []
    except AttributeError:
        return 0
    return sum(1 for r in runners if isinstance(r, dict)
               and _runner_no(r.get('no') or r.get('horse_no') or r.get('runner_id')) is None)


def dataset(root, before=None, since=None, *, trace=None):
    """-> list of (day, key, horses, X, mk, finish_order_top3)"""
    out = []
    for dd in sorted(Path(root).glob('20??-??-??')):
        if (before and dd.name >= before) or (since and dd.name < since):
            continue
        effective = _revision_snapshot(dd) if trace is not None else {}
        for sp in sorted((dd / 'formal').glob('*.summary.json')):
            key = sp.name.split('.')[0]
            res = _load(dd / f'{key}.result.json') or {}
            if not isinstance(res, dict) or not res.get('order'):
                continue
            f, odds, chosen = _selected_src(dd, key)
            if not f:
                continue
            hs, X, mk = features(f, odds)
            target = _training_target(hs, res)
            if target is None:
                continue
            gone, top = target
            if len(top) < 2 or len(hs) < 4:
                continue
            out.append((dd.name, key, hs, X, mk, top))
            if trace is not None:
                trace.append((chosen, effective.get(key), hs, gone, top, _malformed_non_starters(res),
                              _coerced_runner_ids(f)))
    return out


def _nll_grad(w, races, arm):
    nll, g = 0.0, np.zeros_like(w)
    for _, _, hs, X, mk, top in races:
        Z = design(X, mk, arm)
        s = Z @ w
        alive = np.ones(len(hs), bool)
        for h in top:
            i = hs.index(h)
            sa = s[alive]
            mx = sa.max()
            p = np.exp(sa - mx)
            p /= p.sum()
            nll -= s[i] - mx - math.log(np.exp(sa - mx).sum())
            g -= Z[i] - p @ Z[alive]
            alive[i] = False
    return nll + 0.5 * L2 * w @ w, g + L2 * w


def fit(races, arm, info=None):
    """`info`（dict）を渡すと反復数・停止理由・最終勾配の最大絶対値を書き込む（記録のみ、Drive 精読 LOCAL037 P0：
    損失の差だけの停止は収束を保証せず、同じ式でも停止の仕方で順位と払戻が変わった）。係数は変えない。"""
    d = design(races[0][3], races[0][4], arm).shape[1]
    w = np.zeros(d)
    lr, prev = 0.5 / max(1, len(races)), None
    stop, it = 'MAX_ITER', -1
    for it in range(400):   # plain gradient descent with backtracking: small, dependency-free, deterministic
        f, g = _nll_grad(w, races, arm)
        step = lr
        while True:
            w2 = w - step * g
            f2, _ = _nll_grad(w2, races, arm)
            if f2 <= f or step < 1e-8:
                break
            step /= 2
        w, lr = w2, step * 1.5
        if prev is not None and abs(prev - f2) < 1e-6 * max(1.0, abs(f2)):
            stop = 'LOSS_DELTA'
            break
        prev = f2
    if info is not None:
        f, g = _nll_grad(w, races, arm)
        info.update(iterations=it + 1, stop=stop, objective=round(float(f), 6),
                    max_abs_gradient=round(float(np.abs(g).max()), 6), converged_1e_4=bool(np.abs(g).max() < 1e-4))
    return w


def training_audit(root, before=None, since=None, *, trace=None):
    """Report only rows that entered dataset, without reading candidate files twice."""
    if trace is None:
        trace = []
        dataset(root, before=before, since=since, trace=trace)
    a = {'races': len(trace), 'races_with_non_starters_in_choice_set': 0, 'non_starters_in_choice_set': 0,
         'rev2_read_not_effective': 0, 'effective_rev2_not_read': 0}
    for row in trace:
        chosen, effective, hs, withdrawn, top = row[:5]
        bad = row[5] if len(row) > 5 else 0
        if bad:   # n524: record only, the key appears only when a malformed element was seen (real data: 0)
            a['races_with_malformed_non_starters'] = a.get('races_with_malformed_non_starters', 0) + 1
            a['malformed_non_starter_elements'] = a.get('malformed_non_starter_elements', 0) + bad
        coerced = row[6] if len(row) > 6 else 0
        if coerced:   # n525: record only, the key appears only when a runner number was not clean (real data: 0)
            a['races_with_coerced_runner_ids'] = a.get('races_with_coerced_runner_ids', 0) + 1
            a['coerced_runner_ids'] = a.get('coerced_runner_ids', 0) + coerced
        if effective not in ('rev1', 'rev2'):
            a['effective_revision_unknown'] = a.get('effective_revision_unknown', 0) + 1
        else:
            a['rev2_read_not_effective'] += int(chosen == 'rev2' and effective == 'rev1')
            a['effective_rev2_not_read'] += int(chosen == 'rev1' and effective == 'rev2')
        gone = {int(h) for h in withdrawn if str(h).isdecimal()} & set(hs)
        a['races_with_non_starters_in_choice_set'] += int(bool(gone))
        a['non_starters_in_choice_set'] += len(gone)
        conflict = gone & set(top)
        if conflict:
            a['non_starters_in_target'] = a.get('non_starters_in_target', 0) + len(conflict)
    return a


def train(root, day):
    """Fit the three arms on every settled race before `day`; write models/<day>.json."""
    from runtime.local_autopilot.kiep import INDEX_IDS
    trace = []
    races = dataset(root, before=day, trace=trace)
    out = {'profile': PROFILE, 'for_day': day, 'trained_races': len(races), 'l2': L2, 'index_ids': list(INDEX_IDS)}
    if len(races) < MIN_TRAIN_RACES:
        out['status'] = 'TOO_FEW_RACES'
    else:
        diag = {}
        for arm in ARMS:
            diag[arm] = {}
            out[arm] = [round(float(x), 6) for x in fit(races, arm, diag[arm])]
        out['status'] = 'OK'
        out['fit_diagnostics'] = diag            # 記録のみ（LOCAL037 P0）：順位・昇格には使わない
        try:
            out['training_audit'] = training_audit(root, before=day, trace=trace)
        except Exception as e:                   # never stop nightly training for a record
            out['training_audit'] = {'error': type(e).__name__}
    p = Path(root) / 'stat_rank' / 'models' / f'{day}.json'
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n')
    return out


def model_for(root, day):
    m = _load(Path(root) / 'stat_rank' / 'models' / f'{day}.json')
    return m if m and m.get('status') == 'OK' else None


def rank(model, full29, odds, arm):
    hs, X, mk = features(full29, odds)
    s = design(X, mk, arm) @ np.array(model[arm])
    return [h for _, h in sorted(zip(-s, hs))], dict(zip(hs, s))


def evaluate(root, since=None):
    """Walk-forward comparison on settled races that have a model for their day: formal ranking vs OWN / MKT / BOTH."""
    rows = []
    for day, key, hs, X, mk, top in dataset(root, since=since):
        m = model_for(root, day)
        if not m:
            continue
        sm = _load(Path(root) / day / 'formal' / f'{key}.summary.json') or {}
        formal = [int(x) for x in sm.get('ranking') or []]
        r = {'day': day, 'key': key, 'winner': top[0], 'top3': top}
        for arm in ARMS:
            s = design(X, mk, arm) @ np.array(m[arm])
            order = [h for _, h in sorted(zip(-s, hs))]
            p = np.exp(s - s.max())
            p /= p.sum()
            r[arm] = {'win_rank': order.index(top[0]) + 1, 'top3_hits': len(set(order[:3]) & set(top)),
                      'win_logloss': -math.log(max(1e-9, p[hs.index(top[0])]))}
        if top[0] in formal:
            r['FORMAL'] = {'win_rank': formal.index(top[0]) + 1, 'top3_hits': len(set(formal[:3]) & set(top))}
        rows.append(r)
    agg = {}
    for arm in ('FORMAL',) + tuple(ARMS):
        v = [r[arm] for r in rows if arm in r]
        if not v:
            continue
        agg[arm] = {'races': len(v), 'winner_top1': round(100 * sum(x['win_rank'] == 1 for x in v) / len(v), 1),
                    'winner_top3': round(100 * sum(x['win_rank'] <= 3 for x in v) / len(v), 1),
                    'mean_winner_rank': round(sum(x['win_rank'] for x in v) / len(v), 2),
                    'top3_overlap': round(sum(x['top3_hits'] for x in v) / len(v), 2)}
        if 'win_logloss' in v[0]:
            agg[arm]['win_logloss'] = round(sum(x['win_logloss'] for x in v) / len(v), 4)
    return {'profile': PROFILE, 'races': len(rows), 'aggregate': agg}


def nightly(root, today):
    """Train the model for tomorrow (races up to and including today). Returns the training record."""
    nxt = (date.fromisoformat(today) + timedelta(days=1)).isoformat()
    return train(root, nxt)


def md(ev):
    J = {'FORMAL': '正式ランキング', 'OWN': '統計モデル（29指数のみ）', 'MKT': '市場のみ', 'BOTH': '統計モデル（29指数＋市場）'}
    L = ['## 独立統計モデルとの競争（walk-forward・その日より前のレースだけで学習）', '',
         '| 方式 | R | 勝ち馬1位 | 勝ち馬3位内 | 勝ち馬平均順位 | 上位3頭の重なり | 勝ち馬の対数損失 |', '|---|---|---|---|---|---|---|']
    for arm, a in (ev.get('aggregate') or {}).items():
        L.append(f"| {J[arm]} | {a['races']} | {a['winner_top1']}% | {a['winner_top3']}% | {a['mean_winner_rank']} | "
                 f"{a['top3_overlap']} | {a.get('win_logloss', '—')} |")
    return '\n'.join(L) + '\n'
