"""JRA independent statistical model, run alongside Production, RECORD ONLY.

Owner 上濵さん 2026-12-04 00:0x「中央・地方とも今から（推奨）」. ChatGPT external research review: let an
independent statistical model (ranking likelihood, Benter market combination, regularisation, Harville
conditional finishing order) compete with the current index system, to separate "the integration formula is
wrong" from "the information is missing". Production effect NONE: nothing here is delivered, signed, or read
by Role, MEC, Capital or Delivery. The probabilities are NOT calibrated forward and are never used for EV,
Kelly or a purchase decision; tickets are a same-budget shadow only.

How it differs from existing research (not duplicated):
  * research/jra_conditional_rank (2026-10-18): pairwise logistic with fixed L2, rank only, no market,
    one day of training. Here: Plackett-Luce maximum likelihood, Elastic Net chosen on a day-split, refitted
    weekly, plus the Benter second stage with the market.
  * benter_second_stage / benter_index_diagnostics: offline measurement of ZAI vs market. Here: a frozen
    forward model with tickets.
  * jra_conversion_challenger MARKET_BLIND / MARKET_VMI: re-weighted Production composite. Here: fitted weights.
  * local_autopilot/stat_rank.py (地方版, ridge): untouched; this file is the 中央版 counterpart.

Models (all conditional logits inside one race):
  STATIC  Production ZAI_WIN turned into a probability by one fitted scale (softmax(g * ZAI_WIN / 10)).
  MARKET  official pre-cutoff win odds (Rev1 SOURCE market observation), 1/odds normalised (takeout removed).
  A       独自のみ: Plackett-Luce over the first three finishers with an Elastic Net penalty. Inputs: the 12
          non-market base indices (VMI excluded: it is the market index; DCR excluded: it has a late market
          component; the composites ZAI/TPI/SRI/F3S/T3I excluded: they contain VMI and changed version on
          2026-11-30), centred within the race; interactions of HPI/SSI/CFI/PRI/JTI/BVI with dirt, sprint
          (<= 1400 m) and field size; HPI x venue for venues with >= 30 training races. The penalty strength
          and mix are chosen only on a day-based split (inner days -> later validation days).
  B       Benter: conditional logit on (A's log strength, log market probability), fitted on the validation
          days with A trained on the inner days only (out-of-sample A scores, as Benter's second stage).
Finishing order: Harville (Plackett-Luce, lambda = 1) and Benter discounting (stage 2/3 use p^lambda2,
p^lambda3, fitted on the validation days). Roles: the same W/P2/P3 counts as the Production FINAL, by
P(1st), P(top 2), P(top 3). Tickets: the Production MEC (build_mec_plan) on those roles, cut/spread to the
Production budget of the same race (same 100-yen units, CORE tier first, then the model's own ticket
probability), as in jra_multi_primary_shadow.

Versions: a model is trained on settled races up to a training last day (a Monday) and used only for races
strictly after that day. The registered version (REGISTERED_VERSION) is fixed in the pre-registration and is
the primary series; weekly Monday refits get new version names and are recorded as a secondary series.

  python runtime/analysis/jra_stat_model_shadow.py refit --asof 2026-11-30 [--force]
  python runtime/analysis/jra_stat_model_shadow.py freeze 2026-12-05 [--now ISO]
  python runtime/analysis/jra_stat_model_shadow.py summary
  python runtime/analysis/jra_stat_model_shadow.py walkforward --from 2026-11-01 --to 2026-11-30
"""
from __future__ import annotations

import argparse
import copy
import datetime as dt
import glob
import hashlib
import itertools
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
for _p in (ROOT / "runtime", ROOT / "runtime/analysis", ROOT / "runtime/jra_source_runtime"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

PROFILE = "KM-JRA-STAT-MODEL-SHADOW-v1"
OUT = ROOT / "runtime/jra_stat_model_shadow"
PREREG = "profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_STATMODEL.json"
FIRST_ELIGIBLE = "20261205"
REGISTERED_VERSION = "SM-JRA-20261130"
JST = dt.timezone(dt.timedelta(hours=9))
FREEZE_MARGIN = dt.timedelta(minutes=1)
RACE_RE = re.compile(r"KM-JRA-([A-Z]{3})-(\d{8})-R(\d{2})$")

BASE12 = ("HPI", "SSI", "CFI", "RFI", "BVI", "JTI", "CSI", "TRI", "BWI", "GCI", "PRI", "KGI")
INTERACT = ("HPI", "SSI", "CFI", "PRI", "JTI", "BVI")
CONTEXT = ("dirt", "sprint", "field")
VENUE_MIN_RACES = 30
GRID_ALPHA = (0.0001, 0.0003, 0.001, 0.003, 0.01, 0.03, 0.1)
GRID_L1 = (0.2, 0.5, 0.8)
LAMBDA_GRID = tuple(round(0.5 + 0.05 * i, 2) for i in range(21))  # 0.50 .. 1.50
VALID_FRACTION = 0.3
STAGES = 3
PROB_MODELS = ("STATIC", "MARKET", "A", "B")
TICKET_ARMS = ("A_H", "A_L", "B_H", "B_L", "MKT_H")
PRIMARY_ARM = "B_L"
LIVE = ("CORE", "PROTECTED")


def _j(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def _sha(o):
    return hashlib.sha256(json.dumps(o, ensure_ascii=False, sort_keys=True, allow_nan=False).encode()).hexdigest()


def _ts(s):
    d = dt.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    if d.tzinfo is None:
        raise ValueError("NAIVE_TIMESTAMP")
    return d


def _date_of(rid):
    m = RACE_RE.match(rid)
    return m.group(2) if m else None


# ---------------------------------------------------------------- pre-race inputs (never results)

def load_prerace(final: dict, root: Path = None) -> dict:
    """Everything the model may see, taken from the signed FINAL and the pre-cutoff request snapshot.

    Index values come from the FINAL, whose signature must precede the post time. The market comes from the
    request's official JRA market observation captured at or before prediction_cutoff. Results, payouts and
    any later observation are never opened here."""
    root = root or ROOT
    rid = final.get("race_id")
    out = {"race_id": rid, "date": _date_of(rid or ""), "venue": (RACE_RE.match(rid or "") or [None, None])[1],
           "post": final.get("scheduled_post_at"), "final_sha256": final.get("sha256"), "status": "OK"}
    try:
        signed = _ts(final["final_receipt"]["receipt"]["timestamp"])
        post = _ts(final["scheduled_post_at"])
        cutoff = _ts(final["prediction_cutoff"])
    except (KeyError, TypeError, ValueError):
        out["status"] = "FINAL_SIGNATURE_OR_POST_TIME_INVALID"
        return out
    if signed >= post:
        out["status"] = "FINAL_NOT_PRE_RACE"
        return out
    fp = final.get("final_prediction_package") or {}
    rr = (fp.get("index_provenance_replay") or {}).get("runners") or {}
    runners = {}
    for h, x in rr.items():
        bv = x.get("base_final_values") or {}
        try:
            runners[str(h)] = {"base": {k: float(bv[k]) for k in BASE12}, "zai_win": float(x["zai_win"])}
        except (KeyError, TypeError, ValueError):
            out["status"] = "INDEX_VALUE_MISSING"
            return out
    if len(runners) < 3:
        out["status"] = "FIELD_TOO_SMALL"
        return out
    out["runners"] = runners
    out["static_ranking"] = [str(x) for x in ((final.get("static_prediction") or {}).get("ranking")
                                              or fp.get("ranking") or [])]
    req = _j(root / f"runtime/requests/{rid}-LIVE-R1-FORMAL.json") or {}
    race = req.get("race") or {}
    ctx = ((req.get("source_snapshot") or {}).get("jra_calendar_race_context") or {})
    surface = str(race.get("surface") or ctx.get("surface") or "")
    if not surface:
        raw = str(ctx.get("raw_race_context") or "")
        surface = "ダ" if "ダ" in raw else "芝" if "芝" in raw else ""
    try:
        distance = int(race.get("distance") or ctx.get("distance_m") or 0)
    except (TypeError, ValueError):
        distance = 0
    out["surface"], out["distance"], out["n"] = surface, distance, len(runners)
    out["market"], out["market_status"] = None, "MARKET_MISSING"
    m = ((req.get("source_snapshot") or {}).get("jra_official_market_observation") or {})
    try:
        if m.get("status") == "PASS" and m.get("official") is True and _ts(m["captured_at"]) <= cutoff:
            odds = {str(r["runner_id"]): float(r["win_odds"]) for r in m.get("runners") or []
                    if r.get("win_odds") not in (None, "")}
            if set(runners) <= set(odds) and all(odds[h] > 0 for h in runners):
                inv = {h: 1.0 / odds[h] for h in runners}
                tot = sum(inv.values())
                out["market"] = {h: v / tot for h, v in inv.items()}
                out["market_status"] = "OK"
                out["market_captured_at"] = m["captured_at"]
                out["market_sha256"] = m.get("sha256")
            else:
                out["market_status"] = "WIN_ODDS_MISSING_FOR_A_RUNNER"
        elif m:
            out["market_status"] = "MARKET_NOT_PASS_OR_AFTER_CUTOFF"
    except (KeyError, TypeError, ValueError):
        out["market_status"] = "MARKET_INVALID"
    return out


def load_result(rid: str, root: Path = None):
    """Post-race outcome for training/evaluation only: the first three finishers among the starters."""
    root = root or ROOT
    res = _j(root / f"runtime/results/{rid}.json")
    off = (res or {}).get("official_result") or {}
    order = off.get("finish_order") or off.get("top3") or []
    if not order:
        return None
    gone = {str(x) for x in off.get("refund_runner_ids") or []}
    for r in off.get("non_finishers") or []:
        st = str(r.get("status") or r.get("finish_status") or r.get("reason") or "").upper()
        if st in {"CANCELLED", "SCRATCHED", "出走取消", "取消", "EXCLUDED", "競走除外", "除外"}:
            gone.add(str(r.get("runner_id", r.get("horse_no"))))
    fo = [str(x.get("runner_id", x.get("horse_no")) if isinstance(x, dict) else x) for x in order]
    return {"order": [h for h in fo if h not in gone], "non_starters": sorted(gone, key=lambda z: int(z) if z.isdigit() else 0),
            "captured_at": off.get("captured_at")}


# ---------------------------------------------------------------- design matrix (pure python)

def context(race: dict) -> dict:
    return {"dirt": 1.0 if "ダ" in str(race.get("surface") or "") else 0.0,
            "sprint": 1.0 if 0 < int(race.get("distance") or 0) <= 1400 else 0.0,
            "field": (len(race["runners"]) - 14) / 4.0}


def feature_names(venues) -> list:
    names = list(BASE12)
    names += [f"{k}*{c}" for k in INTERACT for c in CONTEXT]
    names += [f"HPI*venue={v}" for v in venues]
    return names


def raw_rows(race: dict, venues, active=None) -> dict:
    """Unscaled features per runner; base indices centred within the race (a race-level constant has no
    effect in a conditional logit, so only within-race differences matter)."""
    hs = [h for h in race["runners"] if active is None or h in active]
    mean = {k: sum(race["runners"][h]["base"][k] for h in hs) / len(hs) for k in BASE12}
    c = context(race)
    rows = {}
    for h in hs:
        b = {k: race["runners"][h]["base"][k] - mean[k] for k in BASE12}
        v = [b[k] for k in BASE12]
        v += [b[k] * c[x] for k in INTERACT for x in CONTEXT]
        v += [b["HPI"] * (1.0 if race.get("venue") == ven else 0.0) for ven in venues]
        rows[h] = v
    return rows


def softmax(d: dict) -> dict:
    m = max(d.values())
    e = {k: math.exp(v - m) for k, v in d.items()}
    t = sum(e.values())
    return {k: v / t for k, v in e.items()}


def strengths(model: dict, race: dict) -> dict:
    """Log-strengths s_A (A) for every runner."""
    rows = raw_rows(race, model["venues"])
    beta, scale = model["A"]["coef"], model["scale"]
    return {h: sum(b * x / s for b, x, s in zip(beta, v, scale)) for h, v in rows.items()}


def win_probs(model: dict, race: dict) -> dict:
    out = {}
    hs = list(race["runners"])
    zm = sum(race["runners"][h]["zai_win"] for h in hs) / len(hs)
    g = model["STATIC"]["gamma"]
    out["STATIC"] = softmax({h: g * (race["runners"][h]["zai_win"] - zm) / 10.0 for h in hs})
    sA = strengths(model, race)
    out["A"] = softmax(sA)
    mk = race.get("market")
    out["MARKET"] = dict(mk) if mk else None
    if mk:
        bA, bM = model["B"]["beta_A"], model["B"]["beta_M"]
        out["B"] = softmax({h: bA * sA[h] + bM * math.log(max(mk[h], 1e-12)) for h in hs})
    else:
        out["B"] = None
    return out


def order_probs(p: dict, lam2: float = 1.0, lam3: float = 1.0) -> dict:
    """Joint probabilities of the first three (Harville when lambda = 1; Benter discount otherwise)."""
    hs = list(p)
    q2 = {h: max(p[h], 1e-15) ** lam2 for h in hs}
    q3 = {h: max(p[h], 1e-15) ** lam3 for h in hs}
    t2, t3 = sum(q2.values()), sum(q3.values())
    exacta, trif = {}, {}
    P1 = dict(p)
    Ptop2 = {h: 0.0 for h in hs}
    Ptop3 = {h: 0.0 for h in hs}
    for i in hs:
        d2 = t2 - q2[i]
        if d2 <= 0:
            continue
        for j in hs:
            if j == i:
                continue
            pij = p[i] * q2[j] / d2
            exacta[(i, j)] = pij
            Ptop2[i] += pij
            Ptop2[j] += pij
            d3 = t3 - q3[i] - q3[j]
            if d3 <= 0:
                continue
            for k in hs:
                if k in (i, j):
                    continue
                pijk = pij * q3[k] / d3
                trif[(i, j, k)] = pijk
                Ptop3[i] += pijk
                Ptop3[j] += pijk
                Ptop3[k] += pijk
    return {"P1": P1, "Ptop2": Ptop2, "Ptop3": Ptop3, "exacta": exacta, "trifecta": trif}


# ---------------------------------------------------------------- fitting (numpy/scipy, weekly workflow only)

def _pack(races, venues):
    import numpy as np
    rows = []
    for r in races:
        act = [h for h in r["runners"] if h not in set(r["result"]["non_starters"])]
        if len(act) < 3:
            continue
        rr = raw_rows(r, venues, set(act))
        order = [h for h in r["result"]["order"] if h in rr][:STAGES]
        if not order:
            continue
        rows.append((r, act, rr, order))
    R = len(rows)
    N = max(len(a) for _, a, _, _ in rows)
    d = len(feature_names(venues))
    X = np.zeros((R, N, d)); M = np.zeros((R, N), bool); Y = -np.ones((R, STAGES), int)
    LM = np.zeros((R, N)); HM = np.zeros(R, bool); Z = np.zeros((R, N))
    for i, (r, act, rr, order) in enumerate(rows):
        idx = {h: n for n, h in enumerate(act)}
        for h, n in idx.items():
            X[i, n] = rr[h]; M[i, n] = True
            Z[i, n] = r["runners"][h]["zai_win"]
        Z[i, :len(act)] -= Z[i, :len(act)].mean()
        for k, h in enumerate(order):
            Y[i, k] = idx[h]
        mk = r.get("market")
        if mk and all(h in mk for h in act):
            tot = sum(mk[h] for h in act)
            for h, n in idx.items():
                LM[i, n] = math.log(max(mk[h] / tot, 1e-12))
            HM[i] = True
    return {"X": X, "M": M, "Y": Y, "LM": LM, "HM": HM, "Z": Z / 10.0, "races": [r for r, *_ in rows]}


def _pl_nll(S, M, Y, stages, lam=None):
    """Mean negative log-likelihood of the observed first `stages` finishers and its gradient wrt S."""
    import numpy as np
    R, N = S.shape
    alive = M.copy()
    nll = 0.0
    G = np.zeros_like(S)
    rows = np.arange(R)
    for k in range(stages):
        y = Y[:, k]
        ok = y >= 0
        if not ok.any():
            break
        f = 1.0 if lam is None else lam[k]
        T = np.where(alive, f * S, -np.inf)
        mx = T.max(axis=1, keepdims=True)
        mx[~np.isfinite(mx)] = 0
        E = np.where(alive, np.exp(T - mx), 0.0)
        Zs = E.sum(axis=1, keepdims=True)
        P = E / np.where(Zs > 0, Zs, 1)
        lse = (np.log(np.where(Zs[:, 0] > 0, Zs[:, 0], 1)) + mx[:, 0])
        ys = np.where(ok, y, 0)
        chosen = T[rows, ys]
        nll += float(np.sum(np.where(ok, lse - chosen, 0.0)))
        g = f * P
        g[rows[ok], ys[ok]] -= f
        G += np.where(ok[:, None], g, 0.0)
        alive[rows[ok], ys[ok]] = False
    return nll / R, G / R


def fit_A(P, alpha, l1, scale):
    import numpy as np
    from scipy.optimize import minimize
    X = P["X"] / scale
    d = X.shape[2]

    def f(w):
        b = w[:d] - w[d:]
        S = np.einsum("rnd,d->rn", X, b)
        nll, G = _pl_nll(S, P["M"], P["Y"], STAGES)
        gb = np.einsum("rn,rnd->d", G, X)
        pen = alpha * (l1 * w.sum() + (1 - l1) / 2 * float(b @ b))
        gpen_b = alpha * (1 - l1) * b
        grad = np.concatenate([gb + gpen_b + alpha * l1, -gb - gpen_b + alpha * l1])
        return nll + pen, grad
    r = minimize(f, np.zeros(2 * d), jac=True, method="L-BFGS-B", bounds=[(0, None)] * (2 * d),
                 options={"maxiter": 3000})
    return r.x[:d] - r.x[d:]


def _scores(P, beta, scale):
    import numpy as np
    return np.einsum("rnd,d->rn", P["X"] / scale, beta)


def _stage_nll(S, P, stage, lam=1.0, mask_rows=None):
    """Mean NLL of stage `stage` (0-based) only, with the earlier finishers removed; lam = discount."""
    import numpy as np
    R = S.shape[0]
    rows = np.arange(R)
    alive = P["M"].copy()
    for k in range(stage):
        y = P["Y"][:, k]
        ok = y >= 0
        alive[rows[ok], y[ok]] = False
    y = P["Y"][:, stage]
    ok = (y >= 0) if mask_rows is None else (y >= 0) & mask_rows
    T = np.where(alive, lam * S, -np.inf)
    mx = T.max(axis=1, keepdims=True); mx[~np.isfinite(mx)] = 0
    lse = np.log(np.where(alive, np.exp(T - mx), 0).sum(axis=1)) + mx[:, 0]
    ys = np.where(y >= 0, y, 0)
    v = lse - T[rows, ys]
    return float(v[ok].mean()) if ok.any() else None


def _logsoftmax(S, M):
    import numpy as np
    T = np.where(M, S, -np.inf)
    mx = T.max(axis=1, keepdims=True)
    return np.where(M, T - mx - np.log(np.where(M, np.exp(T - mx), 0).sum(axis=1, keepdims=True)), -np.inf)


def _fit_cond_logit(F, P, rows_mask, ridge=1e-4):
    """Winner-only conditional logit on stacked per-runner features F (R, N, k)."""
    import numpy as np
    from scipy.optimize import minimize
    M = P["M"] & rows_mask[:, None]
    Y = np.where(rows_mask[:, None], P["Y"], -1)
    n = max(int(rows_mask.sum()), 1)
    k = F.shape[2]

    def f(b):
        S = np.einsum("rnk,k->rn", F, b)
        S = np.where(M, S, 0.0)
        nll, G = _pl_nll(S, M, Y, 1)
        nll *= F.shape[0] / n; G *= F.shape[0] / n
        return nll + ridge * float(b @ b), np.einsum("rn,rnk->k", G, F) + 2 * ridge * b
    r = minimize(f, np.ones(k) * 0.5, jac=True, method="L-BFGS-B")
    return r.x


def _vif(P):
    import numpy as np
    X = P["X"][P["M"]][:, :len(BASE12)]
    C = np.corrcoef(X, rowvar=False)
    try:
        inv = np.linalg.inv(C)
        vif = {k: round(float(inv[i, i]), 3) for i, k in enumerate(BASE12)}
    except np.linalg.LinAlgError:
        vif = {k: None for k in BASE12}
    return {"correlation": {a: {b: round(float(C[i, j]), 3) for j, b in enumerate(BASE12)} for i, a in enumerate(BASE12)},
            "vif": vif, "rows": int(X.shape[0])}


def fit_version(races: list, train_last: str, version: str, created_at: str) -> dict:
    """races: dicts from load_prerace with 'result' (load_result) attached, all dated <= train_last."""
    if any(r["date"] > train_last for r in races):
        raise ValueError("TRAIN_RACE_AFTER_TRAIN_LAST")
    import numpy as np
    vcount = {}
    for r in races:
        vcount[r["venue"]] = vcount.get(r["venue"], 0) + 1
    venues = sorted(v for v, c in vcount.items() if c >= VENUE_MIN_RACES)
    days = sorted({r["date"] for r in races})
    nval = max(2, int(round(VALID_FRACTION * len(days))))
    inner_days, valid_days = days[:-nval], days[-nval:]
    inner = [r for r in races if r["date"] in set(inner_days)]
    valid = [r for r in races if r["date"] in set(valid_days)]
    P_all, P_in, P_va = _pack(races, venues), _pack(inner, venues), _pack(valid, venues)
    Xf = P_all["X"][P_all["M"]]
    scale = np.where(Xf.std(axis=0) > 1e-9, Xf.std(axis=0), 1.0)
    grid = []
    for a in GRID_ALPHA:
        for l1 in GRID_L1:
            b = fit_A(P_in, a, l1, scale)
            grid.append({"alpha": a, "l1_ratio": l1, "valid_win_nll": _stage_nll(_scores(P_va, b, scale), P_va, 0),
                         "nonzero": int(np.sum(np.abs(b) > 1e-6))})
    best = min(grid, key=lambda g: (g["valid_win_nll"], -g["alpha"]))
    b_in = fit_A(P_in, best["alpha"], best["l1_ratio"], scale)
    S_va = _scores(P_va, b_in, scale)
    # Benter second stage on the validation days: A out-of-sample, market as observed.
    hm = P_va["HM"]
    F = np.stack([np.where(P_va["M"], S_va, 0.0), P_va["LM"]], axis=2)
    bB = _fit_cond_logit(F, P_va, hm)
    S_B = np.einsum("rnk,k->rn", F, bB)
    lam = {}
    for name, S, mask in (("A", S_va, None), ("B", S_B, hm)):
        LS = _logsoftmax(S, P_va["M"])
        LSf = np.where(P_va["M"], LS, 0.0)
        lam[name] = {}
        for st, key in ((1, "lambda2"), (2, "lambda3")):
            sc = [(l, _stage_nll(LSf, P_va, st, l, mask)) for l in LAMBDA_GRID]
            sc = [x for x in sc if x[1] is not None]
            lam[name][key] = min(sc, key=lambda x: (x[1], abs(x[0] - 1)))[0] if sc else 1.0
    # Static: one scale on ZAI_WIN (winner stage), all training races.
    g = _fit_cond_logit(P_all["Z"][:, :, None], P_all, np.ones(len(P_all["races"]), bool))[0]
    bA = fit_A(P_all, best["alpha"], best["l1_ratio"], scale)
    names = feature_names(venues)
    manifest = sorted([r["race_id"], r["final_sha256"]] for r in races)
    model = {"profile": PROFILE + "-MODEL", "version": version, "created_at": created_at, "train_last_date": train_last,
             "use_for_races_after": train_last, "record_only": True, "production_effect": "NONE",
             "calibrated_probabilities": False, "ev_kelly_purchase_authority": False,
             "training": {"races": len(P_all["races"]), "days": days, "inner_days": inner_days,
                          "valid_days": valid_days, "valid_races_with_market": int(hm.sum()),
                          "race_manifest_sha256": _sha(manifest)},
             "features": names, "venues": venues, "scale": [round(float(x), 8) for x in scale],
             "A": {"coef": [round(float(x), 8) for x in bA], "alpha": best["alpha"], "l1_ratio": best["l1_ratio"],
                   "selection_grid": grid, "nonzero": int(np.sum(np.abs(bA) > 1e-6)),
                   "coef_by_feature": {n: round(float(x), 5) for n, x in zip(names, bA)}},
             "B": {"beta_A": round(float(bB[0]), 8), "beta_M": round(float(bB[1]), 8),
                   "fitted_on": "valid_days, A trained on inner_days (out-of-sample A scores)"},
             "STATIC": {"gamma": round(float(g), 8), "input": "ZAI_WIN centred in race / 10"},
             "discount": lam, "collinearity": _vif(P_all)}
    model["sha256"] = _sha({k: v for k, v in model.items() if k != "sha256"})
    return model


def training_races(train_last: str, train_first: str = "20261001", root: Path = None, now=None) -> list:
    root = root or ROOT
    out = []
    for p in sorted((root / "runtime/final_artifacts").glob("KM-JRA-*-[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]-R*.json")):
        d = _date_of(p.stem)
        if not d or not train_first <= d <= train_last:
            continue
        final = _j(p)
        res = load_result(p.stem, root)
        if not final or not res:
            continue
        if now and res.get("captured_at") and _ts(res["captured_at"]) > now:
            continue
        r = load_prerace(final, root)
        if r["status"] != "OK":
            continue
        r["result"] = res
        out.append(r)
    return out


def refit(asof: str, force: bool = False, now=None, root: Path = None) -> dict:
    """Weekly (Monday) refit. Writes models/SM-JRA-<asof>.json once; never overwrites."""
    root = root or ROOT
    now = now or dt.datetime.now(JST)
    d = dt.date.fromisoformat(asof)
    if d.weekday() != 0 and not force:
        return {"status": "NOT_MONDAY", "asof": asof}
    version = "SM-JRA-" + asof.replace("-", "")
    dst = root / "runtime/jra_stat_model_shadow/models" / f"{version}.json"
    if dst.exists():
        return {"status": "EXISTS", "version": version}
    races = training_races(asof.replace("-", ""), root=root, now=now)
    if len(races) < 100:
        return {"status": "TOO_FEW_RACES", "races": len(races)}
    model = fit_version(races, asof.replace("-", ""), version, now.isoformat(timespec="seconds"))
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(json.dumps(model, ensure_ascii=False, indent=1) + "\n")
    return {"status": "WRITTEN", "version": version, "sha256": model["sha256"], "races": model["training"]["races"]}


# ---------------------------------------------------------------- model choice (temporal guard)

def model_usable(model: dict, race_date8: str, now=None) -> bool:
    """A version is used only for races strictly after its training last day, and only once it existed."""
    if not model or model.get("sha256") != _sha({k: v for k, v in model.items() if k != "sha256"}):
        return False
    if not race_date8 > model["train_last_date"]:
        return False
    if now is not None and _ts(model["created_at"]) > now:
        return False
    return True


def available_models(root: Path = None) -> dict:
    root = root or ROOT
    return {p.stem: _j(p) for p in sorted((root / "runtime/jra_stat_model_shadow/models").glob("SM-JRA-*.json"))}


def pick_versions(race_date8: str, now, root: Path = None) -> dict:
    ms = available_models(root)
    out = {}
    reg = ms.get(REGISTERED_VERSION)
    if model_usable(reg, race_date8, now):
        out["REGISTERED"] = reg
    usable = [m for m in ms.values() if model_usable(m, race_date8, now)]
    if usable:
        latest = max(usable, key=lambda m: m["train_last_date"])
        if latest["version"] != REGISTERED_VERSION:
            out["WEEKLY"] = latest
    return out


# ---------------------------------------------------------------- roles and same-budget MEC tickets

def _live(final, col):
    return [str(x["runner_id"]) for x in final.get("role_registry") or [] if x["column"] == col and x["status"] in LIVE]


def role_counts(final) -> dict:
    return {c: len(_live(final, c)) for c in ("W", "P2", "P3")}


def model_roles(op: dict, counts: dict) -> dict:
    by = lambda d: sorted(d, key=lambda h: (-d[h], int(h) if h.isdigit() else 0))
    W = by(op["P1"])[:max(counts["W"], 1)]
    r2 = by(op["Ptop2"])
    P2 = r2[:max(counts["P2"], 1)]
    for h in W:  # every head needs a second other than itself
        if not [s for s in P2 if s != h]:
            P2.append(next(s for s in r2 if s not in P2 and s != h))
    P3 = by(op["Ptop3"])[:max(counts["P3"], 1)]
    return {"W": W, "P2": P2, "P3": P3}


def _ticket_prob(op, t):
    sel = [str(x) for x in t["selection"]]
    if t["bet_type"] == "EXACTA":
        return op["exacta"].get(tuple(sel), 0.0)
    if t["bet_type"] == "TRIFECTA":
        return op["trifecta"].get(tuple(sel), 0.0)
    if t["bet_type"] == "TRIO":
        return sum(op["trifecta"].get(p, 0.0) for p in itertools.permutations(sel))
    return 0.0


def build_arm(final: dict, op: dict, budget: int) -> dict:
    from minimum_efficient_coverage import build_mec_plan
    roles = model_roles(op, role_counts(final))
    f = copy.deepcopy(final)
    reg = []
    for col in ("W", "P2", "P3"):
        for h in f["final_prediction_package"]["index_provenance_replay"]["runners"]:
            reg.append({"column": col, "runner_id": str(h), "status": "CORE" if str(h) in roles[col] else "EXCLUDED",
                        "reason": "STAT_MODEL_SHADOW", "review_mode": "BASE", "rule_matches": []})
    f["role_registry"] = reg
    n_pair_buy = sum(1 for x in final.get("pair_dispositions") or [] if x.get("status") == "PURCHASE")
    n_third_buy = sum(1 for x in final.get("third_dispositions") or [] if x.get("status") == "PURCHASE")
    pairs = sorted([(h, s) for h in roles["W"] for s in roles["P2"] if s != h],
                   key=lambda k: -op["exacta"].get(k, 0.0))
    f["pair_dispositions"] = [{"head": h, "second": s, "status": "PURCHASE" if i < n_pair_buy else "PROTECT",
                               "reason": "STAT_MODEL_SHADOW", "rule_matches": []} for i, (h, s) in enumerate(pairs)]
    thirds = sorted([(h, s, t) for h, s in pairs for t in roles["P3"] if t not in (h, s)],
                    key=lambda k: -op["trifecta"].get(k, 0.0))
    f["third_dispositions"] = [{"head": h, "second": s, "third": t,
                                "status": "PURCHASE" if i < n_third_buy else "PROTECT",
                                "reason": "STAT_MODEL_SHADOW", "rule_matches": []} for i, (h, s, t) in enumerate(thirds)]
    f["orientation_exclusions"] = []
    f["purchased_heads"] = list(roles["W"])
    f["head_nonselection_reasons"] = {}
    try:
        mec = build_mec_plan(f)
    except Exception as exc:  # noqa: BLE001 - a refusal is itself a result
        return {"status": "MEC_REFUSED", "error": str(exc)[:200], "roles": roles}
    tk = [{"bet_type": t["bet_type"], "selection": [int(x) for x in t["selection"]], "mec_tier": t.get("mec_tier"),
           "p": _ticket_prob(op, t)} for t in mec["tickets"]]
    tk.sort(key=lambda t: (t["mec_tier"] != "CORE", -t["p"]))
    units = budget // 100
    keep = tk[:units]
    if keep:
        base, extra = divmod(units, len(keep))
        for i, t in enumerate(keep):
            t["stake"] = 100 * (base + (1 if i < extra else 0))
            t["p"] = round(t["p"], 6)
    return {"status": "BUILT", "roles": roles, "mec_ticket_count": len(tk), "tickets": keep,
            "investment": sum(t["stake"] for t in keep)}


def predict_race(model: dict, race: dict) -> dict:
    wp = win_probs(model, race)
    out = {"version": model["version"], "model_sha256": model["sha256"], "train_last_date": model["train_last_date"],
           "win_probability": {k: ({h: round(v, 6) for h, v in p.items()} if p else None) for k, p in wp.items()},
           "discount": model["discount"]}
    ops = {"A_H": order_probs(wp["A"]),
           "A_L": order_probs(wp["A"], model["discount"]["A"]["lambda2"], model["discount"]["A"]["lambda3"])}
    if wp["B"]:
        ops["B_H"] = order_probs(wp["B"])
        ops["B_L"] = order_probs(wp["B"], model["discount"]["B"]["lambda2"], model["discount"]["B"]["lambda3"])
        ops["MKT_H"] = order_probs(wp["MARKET"])
    out["top3_probability"] = {a: {"P1": {h: round(v, 6) for h, v in o["P1"].items()},
                                   "Ptop2": {h: round(v, 6) for h, v in o["Ptop2"].items()},
                                   "Ptop3": {h: round(v, 6) for h, v in o["Ptop3"].items()}} for a, o in ops.items()}
    return out, ops


def build(final: dict, models: dict, now: dt.datetime, root: Path = None) -> dict:
    race = load_prerace(final, root)
    ft = final.get("final_ticket") or {}
    prod = list(ft.get("tickets") or [])
    budget = sum(int(t.get("stake") or 0) for t in prod)
    rec = {"profile": PROFILE, "prereg": PREREG, "race_id": final.get("race_id"), "record_only": True,
           "production_effect": "NONE", "frozen_at": now.isoformat(timespec="seconds"), "post": final.get("scheduled_post_at"),
           "rev1_final_sha256": final.get("sha256"), "budget": budget, "production_role_counts": role_counts(final),
           "production": {"tickets": [{"bet_type": t.get("bet_type"), "selection": t.get("selection"),
                                       "stake": int(t.get("stake") or 0)} for t in prod]},
           "inputs": {k: race.get(k) for k in ("status", "surface", "distance", "n", "market_status",
                                              "market_captured_at", "market_sha256")}}
    if race["status"] != "OK":
        rec["status"] = race["status"]
    elif not models:
        rec["status"] = "NO_USABLE_MODEL_VERSION"
    else:
        rec["status"] = "FROZEN"
        rec["versions"] = {}
        for kind, m in models.items():
            pred, ops = predict_race(m, race)
            pred["arms"] = {}
            if ft.get("no_bet") or budget <= 0:
                pred["arms_status"] = "PRODUCTION_NO_BET_SAME_BUDGET_ZERO"
            else:
                for a in TICKET_ARMS:
                    if a in ops:
                        pred["arms"][a] = build_arm(final, ops[a], budget)
            rec["versions"][kind] = pred
    rec["sha256"] = _sha(rec)
    return rec


def freeze(date: str, now=None, root: Path = None) -> list:
    """Write runtime/jra_stat_model_shadow/<date>/<race_id>.json once, strictly before post."""
    root = root or ROOT
    now = now or dt.datetime.now(JST)
    d8 = date.replace("-", "")
    out_dir = root / "runtime/jra_stat_model_shadow" / date
    done = []
    for p in sorted((root / "runtime/final_artifacts").glob(f"KM-JRA-*-{d8}-R*.json")):
        dst = out_dir / f"{p.stem}.json"
        if dst.exists():
            continue  # write once; a frozen record is never rewritten
        final = _j(p)
        if not final or not final.get("scheduled_post_at"):
            continue
        try:
            post = _ts(final["scheduled_post_at"])
        except ValueError:
            continue
        if now >= post - FREEZE_MARGIN:
            continue  # never at or after post; a missed race stays missing
        try:
            rec = build(final, pick_versions(d8, now, root), now, root)
        except Exception as exc:  # noqa: BLE001 - record only
            done.append({"race_id": p.stem, "error": str(exc)[:200]})
            continue
        out_dir.mkdir(parents=True, exist_ok=True)
        dst.write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n")
        done.append({"race_id": p.stem, "status": rec["status"]})
    return done


# ---------------------------------------------------------------- evaluation

def prob_metrics(p: dict, res: dict, roles_p3=None) -> dict:
    if not res.get("order") or res["order"][0] not in p:
        return None  # actual winner absent from the saved distribution: hold, never promote the next finisher (CP026 #758)
    order = [h for h in res["order"] if h in p]
    w = order[0]
    rk = sorted(p, key=lambda h: (-p[h], int(h) if h.isdigit() else 0))
    tot = sum(p[h] for h in p if h not in res["non_starters"]) or 1.0
    q = {h: (p[h] / tot if h not in res["non_starters"] else 0.0) for h in p}
    out = {"winner_logloss": -math.log(max(q[w], 1e-12)),
           "brier": sum((q[h] - (1.0 if h == w else 0.0)) ** 2 for h in q),
           "winner_rank": rk.index(w) + 1, "top3_in_top5": sum(1 for h in order[:3] if h in rk[:5])}
    if roles_p3 is not None:
        out["top3_in_P3"] = sum(1 for h in order[:3] if h in roles_p3)
    return out


def _mean(xs):
    xs = [x for x in xs if x is not None]
    return round(sum(xs) / len(xs), 4) if xs else None


def agg_probs(rows: list) -> dict:
    """Same race set for every model: races where STATIC, MARKET, A and B all exist."""
    rows = [r for r in rows if all(r["prob"].get(k) for k in PROB_MODELS)]
    out = {"races": len(rows)}
    for k in PROB_MODELS:
        out[k] = {m: _mean([r["prob"][k][m] for r in rows]) for m in ("winner_logloss", "brier", "winner_rank", "top3_in_top5")}
        out[k]["winner_rank1_rate"] = _mean([1.0 if r["prob"][k]["winner_rank"] == 1 else 0.0 for r in rows])
    p3 = [r for r in rows if r.get("p3_capture")]
    out["top3_capture_same_P3_count"] = {k: _mean([r["p3_capture"][k] for r in p3]) for k in ("PRODUCTION", "A_L", "B_L")} if p3 else None
    return out


def evaluate_record(pre: dict, kind: str, res: dict, pay, root: Path = None) -> dict:
    import jra_multi_primary_shadow as MP
    v = pre["versions"][kind]
    row = {"race_id": pre["race_id"], "version": v["version"], "prob": {}}
    final = _j((root or ROOT) / f"runtime/final_artifacts/{pre['race_id']}.json") or {}
    prod_p3 = _live(final, "P3") if final else None
    for k in PROB_MODELS:
        p = v["win_probability"].get(k)
        row["prob"][k] = prob_metrics(p, res) if p else None
    tp = v.get("top3_probability") or {}
    if prod_p3 is not None:
        n3 = max(len(prod_p3), 1)
        cap = {"PRODUCTION": sum(1 for h in res["order"][:3] if h in prod_p3)}
        for a in ("A_L", "B_L"):
            if a in tp:
                rk = sorted(tp[a]["Ptop3"], key=lambda h: -tp[a]["Ptop3"][h])[:n3]
                cap[a] = sum(1 for h in res["order"][:3] if h in rk)
        if len(cap) == 3:
            row["p3_capture"] = cap
    if pay is not None and pay.get("agrees_with_production_result", False) and v.get("arms"):
        refund = res["non_starters"]
        row["production"] = _settle(pre["production"]["tickets"], pay["payouts"], refund)
        for a, arm in v["arms"].items():
            if arm.get("status") == "BUILT":
                row[a] = _settle(arm["tickets"], pay["payouts"], refund)
    return row


def _settle(tickets: list, payouts: dict, refund_ids) -> dict:
    """Settle a saved ticket set, but hold (never a miss) when a ticketed bet type has an empty payout list.
    A genuine no-sale / refund needs its own evidence (Astra HQ3_JRA_CP026, #758 comment 3)."""
    import jra_multi_primary_shadow as MP
    empty = sorted({t["bet_type"] for t in tickets if t["bet_type"] in payouts and not payouts[t["bet_type"]]})
    if empty:
        return {"status": "PAYOUT_EMPTY", "empty": empty}
    return MP.settle_tickets(tickets, payouts, refund_ids)


def _chrono(rows: list) -> list:
    """Order-dependent metrics (max drawdown) follow scheduled post time, not file names (CP026 #758 comment 1).
    Rows without a post time go last in race-id order; totals and PFS do not depend on this order."""
    return sorted(rows, key=lambda r: (r.get("post") is None, r.get("post") or "", r.get("race_id") or ""))


def summarize_rows(rows: list) -> dict:
    import jra_multi_primary_shadow as MP
    rows = _chrono(rows)
    out = {"probability": agg_probs(rows)}
    tk = [r for r in rows if (r.get("production") or {}).get("status") == "SETTLED"
          and all((r.get(a) or {}).get("status") == "SETTLED" for a in TICKET_ARMS)]
    out["tickets_same_budget"] = {"races": len(tk), **{k: MP._agg(tk, k) for k in ("production", *TICKET_ARMS)}}
    out["paired_vs_production"] = {a: MP._paired(tk, a, "production") for a in TICKET_ARMS}
    return out


def summary(root: Path = None) -> dict:
    import jra_multi_primary_shadow as MP
    root = root or ROOT
    base = root / "runtime/jra_stat_model_shadow"
    fwd = {"REGISTERED": [], "WEEKLY": []}
    excluded = []
    for p in sorted(base.glob("20*/KM-JRA-*.json")):
        pre = _j(p)
        if not pre or pre.get("status") != "FROZEN":
            continue
        res = load_result(p.stem, root)
        if not res:
            continue
        pay = _j(root / f"runtime/jra_multi_primary/payouts/{p.stem}.json")
        post = _ts(pre["post"])
        ok, reason = MP.forward_eligibility(p.stem, pre["frozen_at"], post, MP._git_added_at(p))
        if not ok:
            excluded.append({"race_id": p.stem, "reason": reason or "BEFORE_FIRST_ELIGIBLE"})
            continue
        for kind in pre.get("versions") or {}:
            row = evaluate_record(pre, kind, res, pay, root)
            row["post"] = post.astimezone(dt.timezone.utc).isoformat() if post else None
            fwd.setdefault(kind, []).append(row)
    out = {"profile": PROFILE + "-SUMMARY", "prereg": PREREG, "production_effect": "NONE",
           "first_eligible": FIRST_ELIGIBLE, "registered_version": REGISTERED_VERSION, "primary_arm": PRIMARY_ARM,
           "forward": {k: summarize_rows(v) for k, v in fwd.items()},
           "forward_excluded": excluded,
           "known_result_reference": "runtime/jra_stat_model_shadow/walkforward_202611.json (not forward evidence)",
           "forward_races": fwd}
    base.mkdir(parents=True, exist_ok=True)
    (base / "summary.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    return out


# ---------------------------------------------------------------- known-result walk-forward (reference only)

def walkforward(start: str, end: str, root: Path = None) -> dict:
    """Weekly-refit emulation: races on day D use a model trained on races up to the last Monday before D.
    Results are known: this is reference context, never forward evidence."""
    root = root or ROOT
    s8, e8 = start.replace("-", ""), end.replace("-", "")
    finals = {}
    for p in sorted((root / "runtime/final_artifacts").glob("KM-JRA-*-[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]-R*.json")):
        d = _date_of(p.stem)
        if d and s8 <= d <= e8:
            finals.setdefault(d, []).append(p)
    rows, fits = [], {}
    for d8 in sorted(finals):
        day = dt.date(int(d8[:4]), int(d8[4:6]), int(d8[6:]))
        monday = day - dt.timedelta(days=(day.weekday() or 7))
        tl = monday.strftime("%Y%m%d")
        if tl not in fits:
            races = training_races(tl, root=root)
            fits[tl] = fit_version(races, tl, "WF-" + tl, "known-result-walkforward")
        m = fits[tl]
        for p in finals[d8]:
            final = _j(p)
            res = load_result(p.stem, root)
            if not final or not res:
                continue
            race = load_prerace(final, root)
            if race["status"] != "OK" or not model_usable(m, d8):
                continue
            ft = final.get("final_ticket") or {}
            budget = sum(int(t.get("stake") or 0) for t in ft.get("tickets") or [])
            pred, ops = predict_race(m, race)
            pred["arms"] = {a: build_arm(final, ops[a], budget) for a in TICKET_ARMS
                            if a in ops and budget > 0 and not ft.get("no_bet")}
            pre = {"race_id": p.stem, "production": {"tickets": [{"bet_type": t["bet_type"], "selection": t["selection"],
                                                                  "stake": int(t.get("stake") or 0)} for t in ft.get("tickets") or []]},
                   "versions": {"WF": pred}}
            pay = _j(root / f"runtime/jra_multi_primary/payouts/{p.stem}.json")
            rows.append(evaluate_record(pre, "WF", res, pay, root))
    out = {"profile": PROFILE + "-WALKFORWARD", "kind": "KNOWN_RESULT_REFERENCE_NOT_FORWARD", "from": start, "to": end,
           "refit_rule": "weekly: races on day D use a model trained on settled races up to the last Monday before D",
           "fits": {k: {"races": v["training"]["races"], "alpha": v["A"]["alpha"], "l1_ratio": v["A"]["l1_ratio"],
                        "nonzero": v["A"]["nonzero"], "B": v["B"], "STATIC": v["STATIC"], "discount": v["discount"]}
                    for k, v in fits.items()},
           **summarize_rows(rows), "rows": rows}
    return out


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("refit"); r.add_argument("--asof"); r.add_argument("--force", action="store_true")
    f = sub.add_parser("freeze"); f.add_argument("date"); f.add_argument("--now")
    sub.add_parser("summary")
    w = sub.add_parser("walkforward"); w.add_argument("--from", dest="start", required=True); w.add_argument("--to", required=True)
    w.add_argument("--out")
    x = ap.parse_args()
    if x.cmd == "refit":
        now = dt.datetime.now(JST)
        print(json.dumps(refit(x.asof or now.date().isoformat(), x.force, now), ensure_ascii=False))
    elif x.cmd == "freeze":
        print(json.dumps(freeze(x.date, _ts(x.now) if x.now else None), ensure_ascii=False))
    elif x.cmd == "summary":
        o = summary()
        print(json.dumps(o["forward"], ensure_ascii=False)[:3000])
    else:
        o = walkforward(x.start, x.to)
        if x.out:
            Path(x.out).write_text(json.dumps(o, ensure_ascii=False, indent=1) + "\n")
        print(json.dumps({k: o[k] for k in ("probability", "tickets_same_budget", "paired_vs_production")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
