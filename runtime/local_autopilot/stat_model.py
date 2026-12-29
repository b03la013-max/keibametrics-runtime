"""Independent statistical models A / B run in parallel with the formal 29-index integration, RECORD ONLY
(ChatGPT external research review 12/03: 直近9日331R で正式推薦 PFS 56.34%、12/1〜3 の108R で的中74R のうち63R が赤字。
「統合算式の問題か、情報不足か」を切り分ける。Owner 上濵さん 2026-12-04 00:0x「中央・地方とも今から（推奨）」、常設方針 11/28・11/21).

Differs from stat_rank.py (PL + L2 ranking only, nightly, C37/C38 re-order the signed MEC) and from shadow_measure /
forward_oos C9/C10 (combinations of the PAPER model): here the formal 29 indices are the input of an independent
probability model whose OWN exacta / trifecta tickets are built, frozen before the start and settled.

  Model A  — conditional logit / Plackett-Luce on the first three places, Elastic Net (L1+L2, proximal gradient).
             Inputs (all fixed before the start): the 29 indices of the signed Full29 (z-scored within the race),
             class_move label of each runner (JRA 転入初戦 etc.), and venue x main-index / distance band x main-index /
             wet going x main-index / large field x main-index interactions, penalised like everything else (one
             venue's pattern is not borrowed by the others: each venue has its own interaction column).
             The penalty (lambda, l1 ratio) is chosen ONLY by a day-level rolling-origin split inside the training days.
  Model B  — Benter: p ∝ exp(alpha * s_A + beta * log p_market); alpha, beta fitted on the out-of-sample A scores
             of the rolling folds (never on in-sample scores).
  MKT      — market only: p ∝ p_market^beta (fitted), and MKT_RAW (normalised 1/odds).
  Order    — 2nd / 3rd with discounted Harville (prob ∝ p^lambda among the rest); A uses lambda = 1 (it is fitted as
             PL), B uses lambda2 / lambda3 fitted on the same out-of-sample folds.
  Tickets  — same points as delivered: 60 points = the 18 most probable exacta + the 42 most probable trifecta
             (shares fixed from the delivered mix, exacta : trifecta ≈ 0.3 : 0.7). Triple umatan excluded. A small
             field fills what it can (all permutations when fewer exist).
WEEKLY: the version used for race day D is trained on settled races BEFORE the Monday of D's ISO week
(models/<monday>.json, version KM-LOCAL-STATMODEL-v1@<monday>, sha256 of its canonical content).
FREEZE: for each formal run the probabilities and tickets are written ONCE (exclusive create) next to the Full29,
with the version / sha256 / input sha256 and the time; an existing record is never rewritten.
Probabilities are not used for EV / Kelly (uncalibrated until measured); nothing delivered changes unless the
pre-registered candidate GEN:STATPL is promoted by auto_promote's fixed rules.
"""
from __future__ import annotations

import hashlib
import json
import math
from datetime import date, datetime, timedelta
from pathlib import Path

import numpy as np

from runtime.local_autopilot import stat_rank

PROFILE = 'KM-LOCAL-STAT-MODEL-AB-v1.0-20261204'
VERSION = 'KM-LOCAL-STATMODEL-v1'
MIN_TRAIN_RACES = 150
N_FOLDS = 6                      # rolling-origin validation days (the last 6 race days of the training window)
GRID = [(lam, a) for a in (0.3, 0.8) for lam in (0.002, 0.006, 0.02, 0.06)]   # (lambda, l1 ratio)
N_MAIN = 6                       # indices that get context interactions (largest |coef| of the base fit, training only)
CLASS_LABELS = ['UNKNOWN', 'PROMOTED_AFTER_3RD_OR_WORSE', 'DEMOTED_BOARD_IN_UPPER', 'PROMOTED_AFTER_WIN',
                'DEMOTED_NO_BOARD_IN_UPPER', 'JRA_TRANSFER_FIRST', 'PROMOTED_AFTER_2ND', 'NO_PRIOR', 'DEMOTED_AFTER_3RD']
CTX = ['short', 'long', 'wet', 'big']   # distance <= 1200 / >= 1700, going not 良, field >= 10
N_EXACTA, N_TRIFECTA = 18, 42
LAM_GRID = (0.6, 0.7, 0.8, 0.9, 1.0)
ARMS = ('STATIC', 'PAPER', 'MKT_RAW', 'MKT', 'A', 'B')


def _load(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def _sha(obj):
    return hashlib.sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def monday(day):
    d = date.fromisoformat(str(day)[:10])
    return (d - timedelta(days=d.weekday())).isoformat()


# ---------------------------------------------------------------- inputs (pre-race only)
def race_ctx(paper, hs):
    """Race context + per-runner class_move labels from the PAPER prediction saved before the start."""
    race = (paper or {}).get('race') or {}
    pred = (paper or {}).get('prediction') or {}
    try:
        from runtime.local_autopilot import shadow_measure as sm
        lab = sm.class_move_labels(pred, race.get('race_name'))
    except Exception:
        lab = {}
    dist = race.get('distance') or 0
    ctx = {'venue': race.get('venue_id') or '', 'short': float(0 < dist <= 1200), 'long': float(dist >= 1700),
           'wet': float(race.get('going') not in (None, '良')), 'big': float(len(hs) >= 10)}
    return ctx, {h: lab.get(str(h), 'UNKNOWN') for h in hs}


def paper_pwin(paper, hs):
    rows = ((paper or {}).get('prediction') or {}).get('ranking') or []
    p = {int(r['no']): float(r['p_win']) for r in rows if isinstance(r.get('p_win'), (int, float)) and r.get('no') is not None}
    v = np.array([p.get(h, np.nan) for h in hs])
    if np.all(np.isnan(v)):
        return None
    v = np.where(np.isnan(v), np.nanmin(v) if np.nanmin(v) > 0 else 1e-3, v)
    v = np.maximum(v, 1e-6)
    return v / v.sum()


def static_scores(day_dir, key, hs):
    dd = Path(day_dir)
    for fd in (dd / 'formal' / 'rev2', dd / 'formal'):
        n = _load(fd / f'{key}.numerical_prediction.json')
        if n and (fd.name != 'rev2' or (fd / f'{key}.result.json').exists()):
            sc = {int(r['runner_id']): float(r['w_score']) for r in n.get('runner_scores') or [] if r.get('w_score') is not None}
            if sc:
                m = np.mean(list(sc.values()))
                return np.array([sc.get(h, m) for h in hs])
    return None


def mkt_logp(odds, hs):
    v = np.array([1.0 / odds[h] if h in odds and odds[h] > 0 else np.nan for h in hs])
    if np.all(np.isnan(v)):
        return None
    v = np.where(np.isnan(v), np.nanmin(v), v)
    v = v / v.sum()
    return np.log(v)


class Race:
    __slots__ = ('day', 'key', 'hs', 'X', 'mk', 'lp', 'ctx', 'cls', 'top', 'static', 'paper', 'payouts', 'ns', 'delivered',
                 'live')


def build(day, key, full29, odds, paper):
    r = Race()
    r.day, r.key = day, key
    r.hs, r.X, r.mk = stat_rank.features(full29, odds)
    r.lp = mkt_logp(odds, r.hs)
    r.ctx, r.cls = race_ctx(paper, r.hs)
    r.top, r.static, r.paper, r.payouts, r.ns, r.delivered, r.live = [], None, None, {}, set(), None, None
    return r


def dataset(root, before=None, since=None, drops=None):
    """Settled races with the frozen inputs of the effective revision (Rev2 where it took effect).
    drops: optional list; every formal race left out here is appended with its reasons (n350: never dropped silently)."""
    out = []
    drop = (lambda dd, key, why: drops.append({'day': dd.name, 'key': key, 'reasons': [why]})) if drops is not None else (lambda *a: None)
    for dd in sorted(Path(root).glob('20??-??-??')):
        if (before and dd.name >= before) or (since and dd.name < since):
            continue
        for sp in sorted((dd / 'formal').glob('*.summary.json')):
            key = sp.name.split('.')[0]
            res = _load(dd / f'{key}.result.json') or {}
            if not res.get('order'):
                drop(dd, key, 'NO_RESULT_ORDER')
                continue
            f, odds = stat_rank.race_src(dd, key)
            if not f:
                drop(dd, key, 'NO_FROZEN_29_INDEX_SOURCE')
                continue
            paper = _load(dd / f'{key}.json')
            r = build(dd.name, key, f, odds, paper)
            r.ns = set(int(x) for x in (res.get('non_starters') or [])) | set(int(x) for x in (res.get('non_starters_inferred') or []))
            r.top = [int(h) for h in res['order'] if int(h) not in r.ns and int(h) in r.hs][:3]
            if len(r.top) < 2 or len(r.hs) < 4:
                drop(dd, key, 'TOO_FEW_FINISHERS' if len(r.top) < 2 else 'FIELD_UNDER_4')
                continue
            r.static = static_scores(dd, key, r.hs)
            r.paper = paper_pwin(paper, r.hs)
            r.payouts = res.get('payouts') or {}
            eff = dd / 'formal' / 'rev2'
            sm_ = _load((eff if (eff / f'{key}.result.json').exists() else dd / 'formal') / f'{key}.summary.json') or {}
            if not sm_.get('no_bet'):
                tk = lambda L: [(t['bet_type'], [int(x) for x in t['selection']]) for t in L or []]
                # same budget as A/B (60 points): the delivered tickets before the budget cut (B6_ALL30 from 12/10,
                # ChatGPT 12/11 P0-06); the tickets actually delivered stay as DELIVERED_LIVE
                r.live = tk(sm_.get('tickets'))
                r.delivered = tk(sm_.get('tickets_before_budget')) or r.live
            out.append(r)
    return out


# ---------------------------------------------------------------- design
def columns(spec):
    from runtime.local_autopilot.kiep import INDEX_IDS
    cols = list(INDEX_IDS) + ['cls:' + c for c in CLASS_LABELS]
    for v in spec.get('venues', []):
        cols += [f'{v}x{INDEX_IDS[j]}' for j in spec['main']]
    for c in CTX:
        cols += [f'{c}x{INDEX_IDS[j]}' for j in spec['main']]
    return cols


def design(r, spec):
    n = len(r.hs)
    C = np.array([[1.0 if r.cls[h] == c else 0.0 for c in CLASS_LABELS] for h in r.hs]) if n else np.zeros((0, len(CLASS_LABELS)))
    parts = [r.X, C]
    M = r.X[:, spec['main']] if spec.get('main') else np.zeros((n, 0))
    for v in spec.get('venues', []):
        parts.append(M * (1.0 if r.ctx['venue'] == v else 0.0))
    for c in CTX:
        parts.append(M * r.ctx[c])
    return np.hstack(parts)


def _pack(races, spec):
    N = max(len(r.hs) for r in races)
    d = design(races[0], spec).shape[1]
    X = np.zeros((len(races), N, d))
    mask = np.zeros((len(races), N), bool)
    top = -np.ones((len(races), 3), int)
    for i, r in enumerate(races):
        Z = design(r, spec)
        X[i, :len(r.hs)] = Z
        mask[i, :len(r.hs)] = True
        for k, h in enumerate(r.top):
            top[i, k] = r.hs.index(h)
    return X, mask, top


def _nll(w, X, mask, top, places=3):
    """Mean PL negative log-likelihood per race (first `places` places) and its gradient."""
    R = X.shape[0]
    s = X @ w
    alive = mask.copy()
    nll, g = 0.0, np.zeros_like(w)
    idx = np.arange(R)
    for k in range(places):
        ok = top[:, k] >= 0
        if not ok.any():
            break
        sa = np.where(alive, s, -np.inf)
        mx = sa.max(axis=1, keepdims=True)
        e = np.where(alive, np.exp(sa - mx), 0.0)
        Zs = e.sum(axis=1, keepdims=True)
        p = e / Zs
        t = np.where(ok, top[:, k], 0)
        ll = s[idx, t] - mx[:, 0] - np.log(Zs[:, 0])
        nll -= ll[ok].sum()
        gk = X[idx, t] - np.einsum('rn,rnd->rd', p, X)
        g -= gk[ok].sum(axis=0)
        alive[idx[ok], t[ok]] = False
    return nll / R, g / R


def fit_en(X, mask, top, lam, a, w0=None, iters=300):
    """Elastic Net PL by FISTA: min nll + lam * (a*|w|_1 + (1-a)/2*|w|^2)."""
    d = X.shape[2]
    w = np.zeros(d) if w0 is None else w0.copy()
    y, t, L = w.copy(), 1.0, 1.0
    l1, l2 = lam * a, lam * (1 - a)
    prev = None
    for _ in range(iters):
        f, g = _nll(y, X, mask, top)
        g = g + l2 * y
        f = f + 0.5 * l2 * y @ y
        while True:
            z = y - g / L
            wn = np.sign(z) * np.maximum(np.abs(z) - l1 / L, 0.0)
            fn, _ = _nll(wn, X, mask, top)
            fn += 0.5 * l2 * wn @ wn
            dlt = wn - y
            if fn <= f + g @ dlt + 0.5 * L * dlt @ dlt + 1e-12 or L > 1e6:
                break
            L *= 2
        tn = (1 + math.sqrt(1 + 4 * t * t)) / 2
        y = wn + ((t - 1) / tn) * (wn - w)
        w, t = wn, tn
        obj = fn + l1 * np.abs(wn).sum()
        if prev is not None and abs(prev - obj) < 1e-7:
            break
        prev = obj
        L = max(1.0, L / 1.5)
    return w


def _win_probs(s):
    p = np.exp(s - s.max())
    return p / p.sum()


def _fit_benter(rows):
    """rows: [(sA, lp, winner_idx)] -> (alpha, beta) maximising the win log-likelihood (Newton, 2 params)."""
    w = np.array([1.0, 1.0])
    rows = [x for x in rows if x[1] is not None]
    if not rows:
        return 1.0, 0.0
    for _ in range(50):
        g, H = np.zeros(2), np.zeros((2, 2))
        for sA, lp, wi in rows:
            Z = np.stack([sA, lp], 1)
            p = _win_probs(Z @ w)
            m = p @ Z
            g += Z[wi] - m
            H -= (Z * p[:, None]).T @ Z - np.outer(m, m)
        H -= 1e-6 * np.eye(2)
        step = np.linalg.solve(H, g)
        w = w - step
        if np.abs(step).max() < 1e-7:
            break
    return float(w[0]), float(w[1])


def _fit_beta(rows):
    rows = [x for x in rows if x[0] is not None]
    if not rows:
        return 1.0
    best = None
    for b in np.arange(0.5, 1.61, 0.02):
        ll = sum(math.log(max(1e-12, _win_probs(b * lp)[wi])) for lp, wi in rows)
        if best is None or ll > best[0]:
            best = (ll, float(b))
    return round(best[1], 3)


def _fit_temp(rows):
    rows = [x for x in rows if x[0] is not None]
    if not rows:
        return None
    best = None
    for T in (1, 1.5, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 30):
        ll = sum(math.log(max(1e-12, _win_probs(sc / T)[wi])) for sc, wi in rows)
        if best is None or ll > best[0]:
            best = (ll, T)
    return best[1]


def _harv_ll(p, order, l2, l3):
    ll = 0.0
    used = [order[0]]
    for pos, lam in ((1, l2), (2, l3)):
        if len(order) <= pos:
            break
        rest = np.array([p[i] ** lam if i not in used else 0.0 for i in range(len(p))])
        ll += math.log(max(1e-12, rest[order[pos]] / rest.sum()))
        used.append(order[pos])
    return ll


def _fit_lams(rows):
    best = None
    for l2 in LAM_GRID:
        for l3 in LAM_GRID:
            ll = sum(_harv_ll(p, o, l2, l3) for p, o in rows)
            if best is None or ll > best[0]:
                best = (ll, l2, l3)
    return (best[1], best[2]) if best else (1.0, 1.0)


def train(root, cutoff, races=None):
    """Fit the version used from `cutoff` (a Monday) on settled races strictly before it."""
    from runtime.local_autopilot.kiep import INDEX_IDS
    races = races if races is not None else dataset(root, before=cutoff)
    races = [r for r in races if r.day < cutoff]
    out = {'profile': PROFILE, 'version': f'{VERSION}@{cutoff}', 'cutoff': cutoff, 'trained_races': len(races),
           'train_days': sorted({r.day for r in races})}
    if len(races) < MIN_TRAIN_RACES:
        out['status'] = 'TOO_FEW_RACES'
        return out
    days = sorted({r.day for r in races})
    folds = days[-N_FOLDS:] if len(days) > N_FOLDS + 2 else days[-max(1, len(days) // 3):]
    out['train_last_day'] = days[-1]
    # main indices for the interactions: largest |coef| of a base fit (indices + class only) on the training races
    base_spec = {'venues': [], 'main': []}
    Xb, mb, tb = _pack(races, base_spec)
    wb = fit_en(Xb, mb, tb, 0.006, 0.3)
    main = [int(j) for j in np.argsort(-np.abs(wb[:len(INDEX_IDS)]))[:N_MAIN]]
    venues = sorted({r.ctx['venue'] for r in races if r.ctx['venue']})
    spec = {'venues': venues, 'main': main}
    # rolling origin: for each validation day d, fit on days < d, score the winners of d
    cv = {g: [] for g in GRID}
    oos = {g: [] for g in GRID}
    for d in folds:
        tr = [r for r in races if r.day < d]
        va = [r for r in races if r.day == d]
        if len(tr) < 60 or not va:
            continue
        X, m, t = _pack(tr, spec)
        w0 = None
        for g in sorted(GRID, key=lambda x: (x[1], -x[0])):   # warm start from strong to weak penalty
            w = fit_en(X, m, t, g[0], g[1], w0=w0, iters=200)
            w0 = w
            for r in va:
                sA = design(r, spec) @ w
                wi = r.hs.index(r.top[0])
                cv[g].append(-math.log(max(1e-12, _win_probs(sA)[wi])))
                oos[g].append((sA, r.lp, wi, [r.hs.index(h) for h in r.top]))
    score = {g: (sum(v) / len(v) if v else 9e9) for g, v in cv.items()}
    lam, a = min(GRID, key=lambda g: score[g])
    X, m, t = _pack(races, spec)
    w = fit_en(X, m, t, lam, a, iters=400)
    alpha, beta_b = _fit_benter([(sA, lp, wi) for sA, lp, wi, _ in oos[(lam, a)]])
    beta_m = _fit_beta([(r.lp, r.hs.index(r.top[0])) for r in races])
    bp = []
    for sA, lp, wi, order in oos[(lam, a)]:
        if lp is not None and len(order) >= 3:
            bp.append((_win_probs(alpha * sA + beta_b * lp), order))
    l2, l3 = _fit_lams(bp)
    T = _fit_temp([(r.static, r.hs.index(r.top[0])) for r in races])
    cols = columns(spec)
    out.update(status='OK', spec=spec, columns=cols, coef=[round(float(x), 6) for x in w],
               penalty={'lambda': lam, 'l1_ratio': a, 'cv_days': folds,
                        'cv_win_logloss': {f'{g[0]}/{g[1]}': round(v, 4) for g, v in score.items()}},
               nonzero=int(np.sum(np.abs(w) > 1e-9)),
               benter={'alpha': round(alpha, 4), 'beta': round(beta_b, 4), 'fitted_on': 'rolling-origin OOS A scores'},
               market_beta=beta_m, harville_lambda={'A': [1.0, 1.0], 'B': [l2, l3]}, static_temperature=T,
               diagnostics=diagnostics(races))
    body = {k: out[k] for k in ('version', 'cutoff', 'spec', 'coef', 'benter', 'market_beta', 'harville_lambda', 'static_temperature')}
    out['sha256'] = _sha(body)
    return out


def diagnostics(races):
    """Correlation matrix (max pairs) and VIF of the 29 indices on the training races (recorded, not used)."""
    from runtime.local_autopilot.kiep import INDEX_IDS
    X = np.vstack([r.X for r in races])
    keep = [j for j in range(X.shape[1]) if X[:, j].std() > 1e-9]
    Xk = X[:, keep]
    C = np.corrcoef(Xk, rowvar=False)
    pairs = []
    for i in range(len(keep)):
        for j in range(i + 1, len(keep)):
            pairs.append((abs(C[i, j]), INDEX_IDS[keep[i]], INDEX_IDS[keep[j]], round(float(C[i, j]), 3)))
    pairs.sort(reverse=True)
    vif, dependent, failed = _vif_aux(Xk)
    vif = {INDEX_IDS[keep[i]]: v for i, v in vif.items()}
    dep = [INDEX_IDS[keep[i]] for i in dependent]
    return {'rows': int(X.shape[0]), 'constant_indices': [INDEX_IDS[j] for j in range(X.shape[1]) if j not in keep],
            'top_correlations': [{'a': a, 'b': b, 'r': r} for _, a, b, r in pairs[:15]],
            'vif': dict(sorted(vif.items(), key=lambda kv: -kv[1])),
            'vif_method': 'aux_regression',                    # 2026-12-22 #835：pinv の対角は使わない
            'vif_dependent': dep,                              # 完全従属（有限の VIF に含めない）
            'vif_failed': [INDEX_IDS[keep[i]] for i in failed],
            'vif_over_10': dep + [k for k, v in vif.items() if v > 10]}


def _vif_aux(X):
    """VIF = 1/(1-R²) を補助回帰で計算（#835）。中心化・列ノルムをそろえた行列で共通の数値許容幅を使い、
    1列を除いても数値ランクが変わらない列は完全従属として別に返す（有限値にしない）。診断のみ。"""
    vif, dependent, failed = {}, [], []
    if X.ndim != 2 or X.shape[1] == 0:
        return vif, dependent, failed
    Z = X - X.mean(axis=0)
    nrm = np.linalg.norm(Z, axis=0)
    nrm[nrm == 0] = 1.0
    Z = Z / nrm
    try:
        s = np.linalg.svd(Z, compute_uv=False)
    except Exception:
        return vif, dependent, list(range(X.shape[1]))
    tol = max(Z.shape) * np.finfo(float).eps * (s[0] if len(s) else 0.0)
    full = int(np.sum(s > tol))
    for j in range(Z.shape[1]):
        others = np.delete(Z, j, axis=1)
        try:
            if others.shape[1] == 0:
                vif[j] = 1.0
                continue
            if np.linalg.matrix_rank(others, tol=tol) == full:
                dependent.append(j)
                continue
            coef, *_ = np.linalg.lstsq(others, Z[:, j], rcond=None)
            rss = float(np.sum((Z[:, j] - others @ coef) ** 2))
            r2 = 1.0 - rss / float(np.sum(Z[:, j] ** 2))
            if 1.0 - r2 <= 1e-12:
                dependent.append(j)
            else:
                vif[j] = round(1.0 / (1.0 - r2), 2)
        except Exception:
            failed.append(j)
    return vif, dependent, failed


def model_path(root, cutoff):
    return Path(root) / 'stat_model' / 'models' / f'{cutoff}.json'


def ensure_model(root, day):
    """The weekly version for race day `day`; trained (once) if missing. Never rewrites an existing version."""
    cut = monday(day)
    p = model_path(root, cut)
    m = _load(p)
    if m is None:
        m = train(root, cut)
        if m.get('status') != 'OK':   # only a usable version is persisted (and then never rewritten)
            return None
        p.parent.mkdir(parents=True, exist_ok=True)
        try:
            with open(p, 'x') as fh:
                fh.write(json.dumps(m, ensure_ascii=False, indent=1) + '\n')
        except FileExistsError:
            m = _load(p)
    return m if m and m.get('status') == 'OK' else None


# ---------------------------------------------------------------- prediction
def probs(model, r):
    """-> {arm: win prob array over r.hs} for A / B / MKT / MKT_RAW (+ STATIC / PAPER when available)."""
    w = np.array(model['coef'])
    sA = design(r, model['spec']) @ w
    out = {'A': _win_probs(sA)}
    if r.lp is not None:
        b = model['benter']
        out['B'] = _win_probs(b['alpha'] * sA + b['beta'] * r.lp)
        out['MKT'] = _win_probs(model['market_beta'] * r.lp)
        out['MKT_RAW'] = np.exp(r.lp)
    else:
        out['B'] = out['A']
    if r.static is not None and model.get('static_temperature'):
        out['STATIC'] = _win_probs(r.static / model['static_temperature'])
    if r.paper is not None:
        out['PAPER'] = r.paper
    return out


def orders(p, l2, l3):
    """Discounted Harville probabilities of every exacta and trifecta (indices into p)."""
    n = len(p)
    q2, q3 = p ** l2, p ** l3
    ex, tri = [], []
    for i in range(n):
        r2 = q2.sum() - q2[i]
        for j in range(n):
            if j == i:
                continue
            pij = p[i] * q2[j] / r2
            ex.append((pij, i, j))
            r3 = q3.sum() - q3[i] - q3[j]
            if r3 <= 0:
                continue
            for k in range(n):
                if k in (i, j):
                    continue
                tri.append((pij * q3[k] / r3, i, j, k))
    return sorted(ex, reverse=True), sorted(tri, reverse=True)


def tickets(p, hs, lam, cap=60):
    ex, tri = orders(p, *lam)
    ne = min(len(ex), N_EXACTA)
    nt = min(len(tri), cap - ne)
    ne = min(len(ex), cap - nt)
    out = [('EXACTA', [hs[i], hs[j]]) for _, i, j in ex[:ne]]
    out += [('TRIFECTA', [hs[i], hs[j], hs[k]]) for _, i, j, k in tri[:nt]]
    return out


def predict(model, r):
    pr = probs(model, r)
    lam = model['harville_lambda']
    return {'probs': pr, 'tickets': {'A': tickets(pr['A'], r.hs, lam['A']), 'B': tickets(pr['B'], r.hs, lam['B'])}}


# ---------------------------------------------------------------- freeze (from the race-day loop)
def freeze(root, formal_dir, key, race_day, post_time=None, revision=1):
    """Write the record ONCE before the start (exclusive create). Returns the record (or the existing one)."""
    fd = Path(formal_dir)
    p = fd / f'{key}.statmodel.json'
    old = _load(p)
    if old is not None:
        return old
    now = datetime.now().astimezone()
    rec = {'profile': PROFILE, 'key': key, 'race_day': race_day, 'revision': revision, 'written_at': now.isoformat(),
           'post_time': post_time, 'production_effect': 'NONE (record only unless GEN:STATPL is promoted)'}
    if post_time and now >= datetime.fromisoformat(post_time):
        rec['status'] = 'AFTER_START_NOT_RECORDED'
    else:
        model = ensure_model(Path(root), race_day)
        f = _load(fd / f'{key}.full29.json')
        srcp = fd / f'{key}.source_receipt.json'
        src = _load(srcp)
        if not model:
            rec['status'] = 'NO_MODEL'
        elif not f or not src:
            rec['status'] = 'NO_INPUT'
        else:
            paper = _load(Path(root) / race_day / f'{key}.json')
            odds = stat_rank._odds(src)
            r = build(race_day, key, f, odds, paper)
            out = predict(model, r)
            # n523 (Drive HQ3_LOCAL_CP090 / L105): MKT_RAW fills a missing price with the longest-shot level
            # (mkt_logp). Record which runners were filled so a reader can keep complete-market races apart.
            rec['mkt_imputed'] = [h for h in r.hs if not (isinstance((odds or {}).get(h), (int, float)) and odds[h] > 0)]
            rec.update(status='OK', version=model['version'], model_sha256=model['sha256'],
                       train_last_day=model.get('train_last_day'),
                       inputs={'full29_sha256': _sha(f), 'source_receipt_sha256': hashlib.sha256(srcp.read_bytes()).hexdigest(),
                               'paper_saved_at': (paper or {}).get('saved_at')},
                       horses=r.hs, win_prob={a: [round(float(x), 6) for x in v] for a, v in out['probs'].items()
                                              if a in ('A', 'B', 'MKT', 'MKT_RAW')},
                       tickets={a: [{'bet_type': bt, 'selection': sel} for bt, sel in t] for a, t in out['tickets'].items()})
    rec['sha256'] = _sha(rec)
    fd.mkdir(parents=True, exist_ok=True)
    try:
        with open(p, 'x') as fh:
            fh.write(json.dumps(rec, ensure_ascii=False, indent=1) + '\n')
    except FileExistsError:
        return _load(p)
    return rec


def frozen_record(root, day, key):
    """The frozen record of the effective revision (Rev2 where it took effect), or None."""
    dd = Path(root) / day
    for fd in (dd / 'formal' / 'rev2', dd / 'formal'):
        if fd.name == 'rev2' and not (fd / f'{key}.result.json').exists() and not (fd / f'{key}.summary.json').exists():
            continue
        rec = _load(fd / f'{key}.statmodel.json')
        if rec and rec.get('status') == 'OK':
            return rec
        if (fd / f'{key}.full29.json').exists():
            return None
    return None


def frozen_tickets(root, day, key, arm):
    """Frozen tickets of the effective revision (for formal_mix GEN:STATPL); recomputed from the same weekly version
    and frozen pre-race inputs only when the freeze is missing (recorded as such)."""
    rec = frozen_record(root, day, key)
    if rec:
        return [(t['bet_type'], [int(x) for x in t['selection']]) for t in rec['tickets'][arm]], 'FROZEN'
    dd = Path(root) / day
    m = _load(model_path(root, monday(day)))
    if not m or m.get('status') != 'OK':
        return None, 'NO_MODEL'
    f, odds = stat_rank.race_src(dd, key)
    if not f:
        return None, 'NO_INPUT'
    r = build(day, key, f, odds, _load(dd / f'{key}.json'))
    return predict(m, r)['tickets'][arm], 'RECOMPUTED'


# ---------------------------------------------------------------- evaluation
def _settle(t, r):
    from runtime.local_autopilot import shadow_measure as sm
    return sm.settle(t, r.payouts, r.ns)


def evaluate(root, since=None, until=None, frozen_only=False, races=None, models=None):
    """Same race set for every arm: winner log loss / Brier / winner rank / top-3 capture, and the same-point tickets
    of A and B against the delivered tickets (PFS, hits, PFS without the largest payout, hit-but-loss), by venue."""
    drops = None
    if races is None:
        drops = []
        races = dataset(root, since=since, drops=drops)
        if until:
            drops = [d for d in drops if d['day'] <= until]
    models = models if models is not None else {}
    rows, excluded = [], []
    for r in races:
        if until and r.day > until:
            continue
        cut = monday(r.day)
        if cut not in models:
            m = _load(model_path(root, cut))
            models[cut] = m if m and m.get('status') == 'OK' else None
        m = models[cut]
        why = [w for w, bad in (('NO_MODEL', not m), ('NO_FROZEN_MARKET_ODDS', r.lp is None),
                                 ('NO_STATIC_SCORES', r.static is None), ('NO_PAPER', r.paper is None),
                                 ('NO_DELIVERED_TICKETS', not r.delivered)) if bad]
        if why:   # every race left out is listed with its reason (never dropped silently)
            excluded.append({'day': r.day, 'key': r.key, 'reasons': why})
            continue
        src = 'RECOMPUTED'
        out = predict(m, r)
        if frozen_only:   # forward evidence: only what was written before the start, as written
            rec = frozen_record(root, r.day, r.key)
            if not rec or [int(h) for h in rec['horses']] != r.hs:
                excluded.append({'day': r.day, 'key': r.key, 'reasons': ['NO_MATCHING_FROZEN_RECORD']})
                continue
            src = 'FROZEN'
            for a, v in rec['win_prob'].items():
                out['probs'][a] = np.array(v, float)
            out['tickets'] = {a: [(t['bet_type'], [int(x) for x in t['selection']]) for t in rec['tickets'][a]] for a in ('A', 'B')}
        wi = r.hs.index(r.top[0])
        y = np.zeros(len(r.hs))
        y[wi] = 1
        row = {'day': r.day, 'key': r.key, 'venue': r.ctx['venue'], 'source': src}
        for arm, p in out['probs'].items():
            order = list(np.argsort(-p))
            row[arm] = {'ll': -math.log(max(1e-12, p[wi])), 'brier': float(((p - y) ** 2).sum()),
                        'rank': order.index(wi) + 1, 'top3': len({r.hs[i] for i in order[:3]} & set(r.top))}
        for name, t in (('DELIVERED', r.delivered), ('DELIVERED_LIVE', r.live or r.delivered),
                        ('TICKET_A', out['tickets']['A']), ('TICKET_B', out['tickets']['B'])):
            i, pay, h = _settle(t, r)
            row[name] = (i, pay, h, len(t))
        rows.append(row)
    considered = len(rows) + len(excluded) + len(drops or [])
    return {'profile': PROFILE, 'races': len(rows), 'excluded': excluded, 'days': sorted({x['day'] for x in rows}),
            'dataset_excluded': drops,
            # n350: formal races considered = evaluated + excluded at evaluation + left out when the data set was built
            'reconcile': {'formal_races_considered': considered if drops is not None else None, 'evaluated': len(rows),
                          'excluded_at_evaluation': len(excluded),
                          'excluded_at_dataset': len(drops) if drops is not None else None},
            'aggregate': aggregate(rows), 'by_venue': {v: aggregate([x for x in rows if x['venue'] == v])
                                                         for v in sorted({x['venue'] for x in rows})}}


def aggregate(rows):
    out = {}
    for arm in ARMS:
        v = [x[arm] for x in rows if arm in x]
        if v:
            out[arm] = {'races': len(v), 'win_logloss': round(sum(a['ll'] for a in v) / len(v), 4),
                        'brier': round(sum(a['brier'] for a in v) / len(v), 4),
                        'winner_top1': round(100 * sum(a['rank'] == 1 for a in v) / len(v), 1),
                        'mean_winner_rank': round(sum(a['rank'] for a in v) / len(v), 2),
                        'top3_capture': round(sum(a['top3'] for a in v) / len(v), 2)}
    for name in ('DELIVERED', 'DELIVERED_LIVE', 'TICKET_A', 'TICKET_B'):
        v = [x[name] for x in rows if name in x]
        if not v:
            continue
        inv, pay = sum(x[0] for x in v), sum(x[1] for x in v)
        vs = sorted(v, key=lambda x: -x[1])
        ix, px = sum(x[0] for x in vs[1:]), sum(x[1] for x in vs[1:])
        out[name] = {'races': len(v), 'invest': inv, 'payout': pay, 'pfs': round(100 * pay / inv, 2) if inv else None,
                     'pfs_ex_top1': round(100 * px / ix, 2) if ix else None, 'hit_races': sum(1 for x in v if x[2]),
                     'hit_but_loss': sum(1 for x in v if x[2] and x[1] < x[0]),
                     'points_per_race': round(sum(x[3] for x in v) / len(v), 1)}
    return out


def walk_forward(root, since='2026-11-13', until=None, write=True):
    """Reference only (results known; not forward evidence): weekly versions trained before each Monday, then
    evaluated on that week's races. Models are written to stat_model/reference/, never to models/."""
    races = dataset(root, since=since)
    if until:
        races = [r for r in races if r.day <= until]
    cuts = sorted({monday(r.day) for r in races})
    models, info = {}, {}
    for c in cuts:
        m = train(root, c, races=[r for r in races if r.day < c])
        models[c] = m if m.get('status') == 'OK' else None
        info[c] = {k: m.get(k) for k in ('version', 'status', 'trained_races', 'train_last_day', 'penalty', 'nonzero',
                                           'benter', 'market_beta', 'harville_lambda', 'static_temperature', 'sha256')}
        if write and models[c]:
            p = Path(root) / 'stat_model' / 'reference' / f'{c}.json'
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(json.dumps(m, ensure_ascii=False, indent=1) + '\n')
    ev = evaluate(root, races=races, models=models)
    ev['kind'] = 'WALK_FORWARD_REFERENCE (results known; not counted as forward evidence)'
    ev['versions'] = info
    return ev


def nightly(root, today):
    """After the day is settled: make sure next race day's weekly version exists; forward evaluation of frozen records."""
    nxt = (date.fromisoformat(today) + timedelta(days=1)).isoformat()
    m = ensure_model(Path(root), nxt)
    ev = evaluate(root, since=PREREG_FIRST_DAY, frozen_only=True)
    p = Path(root) / 'stat_model' / 'evaluation.json'
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(ev, ensure_ascii=False, indent=1) + '\n')
    return m, ev


PREREG_FIRST_DAY = '2026-12-05'
J = {'STATIC': '正式 Static', 'PAPER': 'PAPER', 'MKT_RAW': '市場（1/オッズ）', 'MKT': '市場（β較正）', 'A': 'モデルA（29指数EN）',
     'B': 'モデルB（A＋市場 Benter）', 'DELIVERED': '配信券（予算で絞る前の60点）', 'DELIVERED_LIVE': '実際の配信券（参考）', 'TICKET_A': 'A の馬単18＋三連単42', 'TICKET_B': 'B の馬単18＋三連単42'}


def md(ev, title='独立統計モデル A/B（記録のみ・発走前凍結）'):
    a = ev.get('aggregate') or {}
    L = [f'## {title}', '', f"{ev.get('races', 0)}R（{(ev.get('days') or ['—'])[0]}〜{(ev.get('days') or ['—'])[-1]}）", '',
         '| 方式 | 勝ち馬の対数損失 | Brier | 勝ち馬1位 | 勝ち馬平均順位 | 3着内捕捉 |', '|---|---|---|---|---|---|']
    for arm in ARMS:
        if arm in a:
            x = a[arm]
            L.append(f"| {J[arm]} | {x['win_logloss']} | {x['brier']} | {x['winner_top1']}% | {x['mean_winner_rank']} | {x['top3_capture']} |")
    rc = ev.get('reconcile') or {}
    ex = list(ev.get('excluded') or []) + list(ev.get('dataset_excluded') or [])
    if rc or ex:   # n350: the race count is reconciled by Race ID (which races are missing and why)
        L += ['', f"母数の照合：対象 {rc.get('formal_races_considered', '—')}R ＝ 評価 {rc.get('evaluated', ev.get('races', 0))}R"
                  f" ＋ 評価時の除外 {rc.get('excluded_at_evaluation', len(ev.get('excluded') or []))}R"
                  f" ＋ データ作成時の除外 {rc.get('excluded_at_dataset') if rc.get('excluded_at_dataset') is not None else '—'}R"]
        if ex:
            L.append('除外した Race ID：' + '、'.join(f"{x['day']}:{x['key']}（{'/'.join(x['reasons'])}）" for x in ex[:30])
                     + (f" ほか{len(ex) - 30}R" if len(ex) > 30 else ''))
    L += ['', '| 券面（同じレース・同点数） | PFS | 最大払戻除く | 的中R | 的中でも赤字 | 点/R |', '|---|---|---|---|---|---|']
    for name in ('DELIVERED', 'DELIVERED_LIVE', 'TICKET_A', 'TICKET_B'):
        if name in a:
            x = a[name]
            L.append(f"| {J[name]} | {x['pfs']}% | {x['pfs_ex_top1']}% | {x['hit_races']} | {x['hit_but_loss']} | {x['points_per_race']} |")
    return '\n'.join(L) + '\n'
