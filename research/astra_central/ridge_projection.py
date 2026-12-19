"""L2 geometry of the active 20-column map. Offline only. No change to ledger or scoring.

B maps 15 standardized columns to 20 before six-decimal rounding.
With C C' = B B', Q = inv(C) B has orthonormal rows.
For ridge on X B beta, u = Q beta is lossless and ||u|| <= ||beta||.
Conversely beta = Q' u has equal norm and gives the same predictions.
"""

import numpy as np
from scipy.optimize import minimize
from analysis.jra_stat_model_shadow import _pl_nll
from reduced import BASE, ORDER, WIN, PLACE

INTERMEDIATE = BASE + ["DCR", "TPI"]
FULL = INTERMEDIATE + ["ZAI_WIN", "ZAI_PLACE", "SRI", "F3S", "T3I"]
RIDGE = 0.04


def transform(keys):
    """Known coefficients. No regression on training or holdout data."""
    if list(keys) != FULL:
        raise ValueError("COLUMN_ORDER_OR_REGIME")
    unit = dict(zip(INTERMEDIATE, np.eye(15)))

    def combine(weights):
        return sum(unit[k] * v for k, v in weights.items())

    unit["ZAI_WIN"] = combine(dict(zip(ORDER, WIN, strict=True)))
    unit["ZAI_PLACE"] = combine(dict(zip(ORDER, PLACE, strict=True)))
    unit["SRI"] = combine(dict(ZAI_PLACE=0.45, TPI=0.25, RFI=0.1, PRI=0.08, KGI=0.07, BWI=0.05))
    scenario = combine(dict(PRI=0.35, CFI=0.25, GCI=0.20, SSI=0.12, RFI=0.08))
    unit["F3S"] = combine(dict(ZAI_WIN=0.30, ZAI_PLACE=0.25, TPI=0.25, SRI=0.15)) + 0.05 * scenario
    unit["T3I"] = combine(
        dict(ZAI_PLACE=0.35, TPI=0.20, RFI=0.15, PRI=0.10, GCI=0.08, CFI=0.07, VMI=0.05)
    )
    return np.column_stack([unit[k] for k in FULL])


def operators(keys, scale):
    scale = np.asarray(scale)
    if scale.shape != (20,) or not np.all(np.isfinite(scale) & (scale > 0)):
        raise ValueError("INVALID_TRAIN_SCALE")
    B = transform(keys) * scale[:15, None] / scale[None, :]
    C = np.linalg.cholesky(B @ B.T)
    Q = np.linalg.solve(C, B)
    assert np.max(np.abs(Q @ Q.T - np.eye(15))) < 1e-12
    return B, C, Q


def value_grad(b, x, y, mask):
    nll, g = _pl_nll(x @ b, mask, y, 3)
    return nll + RIDGE / 2 * (b @ b), np.einsum("rn,rnd->d", g, x) + RIDGE * b


def information(b, x, y, mask):
    """Three-stage PL Hessian (mean of within-alive covariance matrices plus ridge)."""
    alive = mask.copy()
    scores = x @ b
    hessian = RIDGE * np.eye(len(b))
    rows = np.arange(len(x))
    for stage in range(3):
        u = np.where(alive, scores, -np.inf)
        w = np.exp(u - u.max(axis=1, keepdims=True))
        w /= w.sum(axis=1, keepdims=True)
        centered = x - (w[..., None] * x).sum(axis=1, keepdims=True)
        weighted = (np.sqrt(w)[..., None] * centered).reshape(-1, len(b))
        hessian += weighted.T @ weighted / len(x)
        alive[rows, y[:, stage]] = False
    return hessian


def polish(b, x, y, mask):
    """Only refine the optional compression diagnostic, with its original loss and tolerances."""
    b = b.copy()
    for _ in range(10):
        f, g = value_grad(b, x, y, mask)
        err = float(np.linalg.norm(g))
        if err <= 2e-6:
            return b, err
        step = np.linalg.solve(information(b, x, y, mask), g)
        for j in range(24):
            u = b - step / (2**j)
            if value_grad(u, x, y, mask)[0] <= f:
                b = u
                break
        else:
            break
    raise ArithmeticError("RIDGE_STATIONARITY_NOT_MET")


def solve(x, y):
    mask = np.ones(x.shape[:2], bool)
    sol = minimize(
        value_grad,
        np.zeros(x.shape[-1]),
        args=(x, y, mask),
        method="L-BFGS-B",
        jac=True,
        options=dict(ftol=1e-14, gtol=1e-10, maxiter=500),
    )
    err = float(np.linalg.norm(sol.jac))
    if not sol.success or not np.isfinite(err):
        # Discard an unsuccessful optimizer state and solve anew.
        return polish(np.zeros(x.shape[-1]), x, y, mask)
    if err > 2e-6:
        return polish(sol.x, x, y, mask)
    return sol.x, err


def compare_rank(a, b):
    aa, bb = (np.argsort(-x, axis=1, kind="stable") for x in (a, b))
    return dict(
        changed_race_order=int((aa != bb).any(axis=1).sum()),
        changed_winner=int((aa[:, 0] != bb[:, 0]).sum()),
        max_score_error=float(np.max(np.abs(a - b))),
    )


def audit(fields, keys, n_train, train_top3, scale, full_beta, plain_holdout):
    if not 0 < n_train < len(fields) or train_top3.shape != (n_train, 3):
        raise ValueError("SPLIT_MISMATCH")
    centred = fields - fields.mean(axis=1, keepdims=True)
    assert np.array_equal(scale, centred[:n_train].std(axis=(0, 1)))
    B, C, Q = operators(keys, scale)
    Z = centred / scale
    X = Z[:, :, :15]
    new = X @ C
    refit20, g20 = solve(Z[:n_train], train_top3)
    refit15, g15 = solve(new[:n_train], train_top3)
    plain15, g0 = solve(X[:n_train], train_top3)
    full = Z[n_train:] @ full_beta
    projection = X[n_train:] @ (B @ full_beta)
    # Fixed-coefficient error bound for comparison *within* a race.
    # The five published linear columns round to 6 dp. The TPI and scenario
    # roundings enter with absolute coefficient sum <= .34 in each column.
    # 1e-6 per uncentred column is conservative, given finite scores in [0,100].
    error_per_row = 1e-6 * np.sum(np.abs(full_beta[15:] / scale[15:]))
    smallest_gap = np.diff(np.sort(projection, axis=1), axis=1).min(axis=1)
    safe = smallest_gap > 2 * error_per_row + 1e-11
    raw_diff = float(np.abs(fields[:, :, :15] @ transform(keys) - fields).max())
    assert raw_diff < 1e-6
    assert np.abs(projection - full).max() <= 2 * error_per_row + 1e-11
    assert np.array_equal(np.argsort(projection[safe]), np.argsort(full[safe]))
    assert np.max(np.abs(new @ (Q @ full_beta) - X @ (B @ full_beta))) < 1e-11
    return dict(
        test=len(full),
        max_map_residual=raw_diff,
        at_fixed_beta=compare_rank(full, projection),
        beta_margin_check_passed=int(safe.sum()),
        ambiguous_races=int((~safe).sum()),
        plain15_from_existing_solver=compare_rank(full, plain_holdout),
        matched_ridge_refit=compare_rank(Z[n_train:] @ refit20, new[n_train:] @ refit15),
        plain_ridge_refit=compare_rank(Z[n_train:] @ refit20, X[n_train:] @ plain15),
        gradient_norms=[g20, g15, g0],
        projection_full_vs_refit_norm=float(np.linalg.norm(Q @ refit20 - refit15)),
        full_null_component_norm=float(np.linalg.norm(refit20 - Q.T @ (Q @ refit20))),
    )
