"""Sampling-error control with known Plackett-Luce law, NOT a KRS physics implementation."""

import json
import itertools
import numpy as np
from analysis.jra_stat_model_shadow import order_probs


def exact(strength):
    # Independently integrate without replacement over the ordered first three.
    p = strength / strength.sum()
    triple = np.zeros((len(p),) * 3)
    for i, j, k in itertools.permutations(range(len(p)), 3):
        triple[i, j, k] = p[i] * p[j] / (1 - p[i]) * p[k] / (1 - p[i] - p[j])
    assert abs(triple.sum() - 1) < 1e-12
    reference = order_probs(dict(enumerate(p)))
    assert len(reference["trifecta"]) == len(p) * (len(p) - 1) * (len(p) - 2)
    assert max(abs(triple[order] - v) for order, v in reference["trifecta"].items()) < 1e-12
    # PL one-position marginals, plus inclusion.
    first, second, third = [triple.sum(tuple(i for i in range(3) if i != pos)) for pos in range(3)]
    return np.stack((first, second, third, first + second + third)), triple


def controls(strength, seed=6301, repeats=100):
    rng = np.random.default_rng(seed)
    p, triple = exact(strength)
    results = {}
    for n in (5000, 20000):
        draws = rng.multinomial(n, triple.reshape(-1), size=repeats).reshape((repeats,) + triple.shape)
        first, second, third = [
            draws.sum(tuple(i for i in range(1, 4) if i != pos)) / n for pos in range(1, 4)
        ]
        means = np.stack((first, second, third, first + second + third), axis=1)
        error = means - p[None]
        top = first.argmax(axis=1)
        results[n] = dict(
            winner_frequency_rmse=float(np.sqrt((error[:, 0, :] ** 2).mean())),
            all_marginal_rmse=float(np.sqrt((error**2).mean())),
            worst_absolute_error=float(abs(error).max()),
            wrong_top_count=int((p[0, top] < p[0].max()).sum()),
            exact_gap=float(p[0, 0] - p[0, 1]),
        )
    return results


def run():
    return dict(
        seed=6301,
        repeats=100,
        clear=controls(np.array([2.5, 1.7, 1.2, 1, 1, 0.9, 0.8, 0.6, 0.4, 0.3])),
        close=controls(np.array([1.71, 1.7, 1.2, 1, 1, 0.9, 0.8, 0.6, 0.4, 0.3])),
    )


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
