"""Loss-preserving projection, numerical qualifications and failure controls."""

from itertools import permutations
import numpy as np
import pytest
import lab as L
import ridge_projection as R


def test_three_stage_likelihood_and_gradient_from_enumeration():
    rng = np.random.default_rng(361)
    x = rng.normal(size=(2, 5, 3))
    mask = np.ones((2, 5), dtype=bool)
    y = np.array([[3, 2, 1], [1, 3, 4]])
    b = np.array([0.75, -0.34, 0.21])

    def reference(v):
        values = []
        for a, t in zip(x, y):
            scores = np.exp(a @ v)
            mass = {}
            for h, s, k in permutations(range(len(a)), 3):
                mass[h, s, k] = (
                    scores[h]
                    / scores.sum()
                    * scores[s]
                    / np.delete(scores, h).sum()
                    * scores[k]
                    / np.delete(scores, [h, s]).sum()
                )
            assert abs(sum(mass.values()) - 1) < 1e-12
            values.append(-np.log(mass[tuple(t)]))
        return np.mean(values) + R.RIDGE * (v @ v) / 2

    actual, g = R.value_grad(b, x, y, mask)
    assert abs(reference(b) - actual) < 1e-12
    step = 1e-5
    numeric = np.array(
        [(reference(b + e * step) - reference(b - e * step)) / (2 * step) for e in np.eye(3)]
    )
    assert np.max(np.abs(g - numeric)) < 1e-8


def test_projection_nonisotropic_and_minimum_norm():
    rng = np.random.default_rng(739)
    scale = rng.uniform(1, 19, 20)
    B, C, Q = R.operators(L.KEYS, scale)
    x = rng.normal(size=(12, 15))
    b = rng.normal(size=20)
    u = Q @ b
    assert np.allclose(x @ B @ b, x @ C @ u)
    assert np.linalg.norm(u) <= np.linalg.norm(b)
    assert np.isclose(np.linalg.norm(Q.T @ u), np.linalg.norm(u))
    assert not np.allclose(C, np.eye(15))
    assert not np.isclose(np.abs(Q.T @ u).sum(), np.abs(u).sum())  # no L1 claim


def test_rounding_can_break_an_unqualified_equivalence():
    A = R.transform(L.KEYS)
    rng = L.random.Random(16)
    fields = L.full([L.runner(i, rng) for i in range(1, 11)])["runners"]
    rows = np.stack([list(L.values(row).values()) for row in fields])
    # A score that cancels exactly before rounding is a deliberate adverse case.
    b = np.zeros(20)
    b[15] = 1
    b[:15] = -A[:, 15]
    direct = rows @ b
    projected = rows[:, :15] @ (A @ b)
    assert np.ptp(projected) < 1e-12 and np.ptp(direct) > 1e-8
    assert np.max(np.abs(direct)) < 1e-6
    assert np.min(np.diff(np.sort(projected))) < 2e-6


@pytest.mark.parametrize("v", [0, -1, np.inf, np.nan])
def test_refuse_bad_training_scale(v):
    with pytest.raises(ValueError, match="TRAIN_SCALE"):
        R.operators(L.KEYS, [v] + [1.0] * 19)
    with pytest.raises(ValueError, match="COLUMN"):
        R.operators(list(reversed(L.KEYS)), np.ones(20))


def test_equal_ridge_objective_in_reduced_space():
    rng = np.random.default_rng(3)
    x = rng.normal(size=(48, 6, 15))
    y = np.argsort(rng.normal(size=(48, 6)), axis=1)[:, :3]
    B, C, Q = R.operators(L.KEYS, np.linspace(4, 11, 20))
    b, _ = R.solve(x @ B, y)
    u, _ = R.solve(x @ C, y)
    assert np.max(np.abs(Q @ b - u)) < 1e-5
    mask = np.ones(x.shape[:2], bool)
    v20 = R.value_grad(b, x @ B, y, mask)[0]
    v15 = R.value_grad(u, x @ C, y, mask)[0]
    assert abs(v20 - v15) < 1e-10


def test_newton_polishing_maintains_original_loss_and_tolerance():
    rng = np.random.default_rng(271)
    x = rng.normal(size=(27, 6, 5))
    mask = np.ones((27, 6), bool)
    y = np.argsort(rng.normal(size=(27, 6)), axis=1)[:, :3]
    b0 = rng.normal(size=5)
    a = R.information(b0, x, y, mask)
    gradient = lambda b: R.value_grad(b, x, y, mask)[1]
    eps = 1e-5
    finite = np.column_stack(
        [(gradient(b0 + d * eps) - gradient(b0 - d * eps)) / (2 * eps) for d in np.eye(5)]
    )
    assert np.max(np.abs(finite - a)) < 1e-8
    b, e = R.polish(b0, x, y, mask)
    assert e <= 2e-6 and np.linalg.norm(gradient(b)) <= 2e-6
    assert R.value_grad(b, x, y, mask)[0] <= R.value_grad(b0, x, y, mask)[0]
    assert np.linalg.norm(R.solve(x, y)[0] - b) < 1e-5
