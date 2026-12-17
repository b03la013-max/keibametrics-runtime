"""Exhaustive independent discrete-law controls; no resampling library."""

from itertools import permutations, product
from collections import Counter
import numpy as np
import pytest
import placebo as P


def test_all_assignments_on_three_fields():
    s = np.array([[4, 4, 3, 3], [2, 3, 4, 1], [3, 4, 2, 1]])
    t = np.array([[2, 1, 3, 4], [3, 2, 1, 4], [2, 1, 4, 3]])
    delta = P.positions(s) - P.positions(t)
    assert list(P.positions(s)[0]) == [1, 2, 3, 4]
    law = Counter()
    for r in product(permutations(range(4)), repeat=3):
        law[sum(delta[i, j] for i, ids in enumerate(r) for j in ids[:2])] += 1
    support, mass, var, neg = P.distribution(delta, 2)
    assert neg < 1e-12 and abs(sum(mass) - 1) < 1e-12
    assert np.max(np.abs(mass - [law[x] / law.total() for x in support])) < 1e-12
    y = np.tile(np.arange(4), (3, 1))
    a = P.test_pair(s, t, y, k=2)
    b = P.test_pair(t, s, y, k=2)
    expected = sum(n for x, n in law.items() if abs(x) >= abs(a["integer_sum"])) / law.total()
    assert a["p_two_sided"] == pytest.approx(expected)
    assert b["p_two_sided"] == pytest.approx(expected)
    assert a["mean"] == -b["mean"]
    assert a["sd"] == pytest.approx(np.sqrt(var) / 6)


def test_zero_difference():
    y = np.tile(np.arange(10), (5, 1))
    r = P.test_pair(y, y, y)
    assert r["p_two_sided"] == 1.0 and r["mean"] == r["sd"] == 0


def test_holm_monotonicity():
    adj = P.holm({"a": 0.03, "b": 0.008, "c": 0.01, "d": 0.55})
    assert adj == pytest.approx({"b": 0.032, "c": 0.032, "a": 0.06, "d": 0.55})
    with pytest.raises(ValueError):
        P.holm({"p": float("nan")})


def test_invalid_data():
    y = np.tile(np.arange(10), (5, 1))
    with pytest.raises(ValueError, match="INVALID_FIELD"):
        P.positions(np.full((5, 10), np.nan))
    with pytest.raises(ValueError, match="INVALID_ORDERS"):
        P.test_pair(y, y, np.zeros_like(y))
    with pytest.raises(ValueError, match="INVALID_RANK_DELTA"):
        P.distribution(y, 3)
