"""Conditional randomization controls for the synthetic no-signal generator only.

No probabilistic claim about real races. Uses rank-sum differences in integer units.
The train/holdout split, fitted predictors and within-race tie-breaking stay fixed.
"""

from itertools import combinations
import numpy as np


def positions(scores):
    values = np.asarray(scores)
    if values.ndim != 2 or values.shape[0] < 1 or values.shape[1] < 3 or not np.all(np.isfinite(values)):
        raise ValueError("INVALID_FIELD")
    return np.argsort(np.argsort(-values, axis=1, kind="stable"), axis=1) + 1


def row_laws(diff, k):
    n = diff.shape[1]
    if not 0 < k < n or not np.issubdtype(diff.dtype, np.integer) or not np.all(diff.sum(axis=1) == 0):
        raise ValueError("INVALID_RANK_DELTA")
    keys = np.array(list(combinations(range(n), k)))
    samples = diff[:, keys].sum(axis=2)
    half = int(np.max(np.abs(samples)))
    width = half * 2 + 1
    codes = samples + half + width * np.arange(len(samples))[:, None]
    hist = np.bincount(codes.ravel(), minlength=width * len(samples)).reshape(len(samples), width)
    return hist / keys.shape[0]


def distribution(diff, k):
    """Multiply generating polynomials pairwise with common support centred on 0."""
    from scipy.signal import fftconvolve

    laws = row_laws(diff, k)
    while len(laws) > 1:
        if len(laws) % 2:
            extra = np.zeros_like(laws[:1])
            extra[0, laws.shape[1] // 2] = 1.0
            laws = np.vstack((laws, extra))
        laws = fftconvolve(laws[::2], laws[1::2], axes=1)
    mass = laws[0]
    if mass.min() < -1e-12 or abs(mass.sum() - 1) > 1e-8:
        raise ValueError("CONVOLUTION_ERROR")
    discarded = -mass[mass < 0].sum()
    mass = np.maximum(mass, 0)
    mass /= mass.sum()
    support = np.arange(len(mass)) - len(mass) // 2
    n = diff.shape[1]
    variance = k * (n - k) / (n - 1) * np.mean(diff * diff, axis=1).sum()
    if abs(support @ mass) > 1e-6 or abs(support**2 @ mass - variance) > 1e-6 * max(1, variance):
        raise ValueError("FINITE_POPULATION_CHECK")
    return support, mass, float(variance), float(discarded)


def test_pair(left, right, y, k=3):
    diff = positions(left) - positions(right)
    if y.shape != diff.shape or not np.all(np.sort(y, axis=1) == np.arange(y.shape[1])):
        raise ValueError("INVALID_ORDERS")
    taken = np.take_along_axis(diff, y[:, :k], axis=1)
    obs = int(taken.sum())
    support, prob, var, discarded = distribution(diff, k)
    mu = obs / taken.size
    return dict(
        held_out_fields=len(y),
        mean=mu,
        integer_sum=obs,
        sd=float(np.sqrt(var) / taken.size),
        p_two_sided=min(1.0, float(prob[np.abs(support) >= abs(obs)].sum())),
        discarded_negative_mass=discarded,
        distinct_orders=int(np.any(diff != 0, axis=1).sum()),
    )


def holm(probs):
    if any(not 0 <= p <= 1 for p in probs.values()):
        raise ValueError("INVALID_P_VALUE")
    result = {}
    running = 0.0
    for j, key in enumerate(sorted(probs, key=probs.get)):
        running = min(1.0, max(running, (len(probs) - j) * probs[key]))
        result[key] = running
    return result
