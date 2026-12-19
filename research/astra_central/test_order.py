from itertools import combinations
from math import fsum
from fractions import Fraction as F

import pytest
import order_audit as o


def test_lambda_sweep_positive_exponents():
    records = o.grid()
    assert len(records) == 5 and sum(r["combinations"] for r in records) == 2205
    for row in records:
        assert row["p2_reordered"] == row.get("p3_reordered", 0) == 0
        assert row["triple_spectrum_changed"] == (420 if row["starters"] == 3 else 440)
        assert row["top3_six_digit_ties"] == (441 if row["starters"] == 3 else 0)


def test_same_stake_does_not_imply_identical_role_counts():
    z = o.measure(9)
    assert z["status"] == "BUILT" and z["expanded"]
    assert z["old"] == dict(W=2, P2=1, P3=4)
    assert z["new"] == dict(W=2, P2=2, P3=4)
    assert z["original"] == dict(stake=600, tickets=6, orders=25)
    assert z["harville"] == z["discount"] == dict(stake=600, tickets=5, orders=20)


def test_dense_positive_controls_and_relabeling():
    for n in range(3, 11):
        p = o.strengths(n)
        for a, b in ((0.5, 1.5), (1.0, 1.0), (1.25, 0.55)):
            x = o.stable_order(p, a, b)
            y = o.stable_order(dict(reversed(list(p.items()))), a, b)
            z = o.sm.order_probs(p, a, b)
            assert x == y
            for k, total in (("Ptop2", 2), ("Ptop3", 3), ("trifecta", 1), ("exacta", 1)):
                assert abs(fsum(x[k].values()) - total) < 1e-12
                assert max(abs(v - z[k][key]) for key, v in x[k].items()) < 1e-11
            for i, j in combinations(p, 2):
                assert x["Ptop2"][i] < x["Ptop2"][j]
                if n > 3:
                    assert x["Ptop3"][i] < x["Ptop3"][j]
            for (i, j), mass in x["exacta"].items():
                assert abs(mass - fsum(x["trifecta"][i, j, h] for h in p if h not in (i, j))) < 1e-13


def test_saturated_three_horses_have_exact_unit_top3_mass():
    grid = o.conditioning()
    assert len(grid) == 14 and max(r["new_max_abs_error"] for r in grid) < 1e-14
    row = next(r for r in grid if r["epsilon"] == 1e-11 and r["lambda3"] == 1.5)
    assert row["published"] < 0.0001
    # An independent exact-rational calculation in the unmodified Harville case.
    p = [F(4, 5), F(1, 5) - F(1, 10**13), F(1, 10**13)]
    z = o.stable_order(dict(enumerate(map(float, p))), 1.0, 1.0)
    for (i, j, k), val in z["trifecta"].items():
        exact = p[i] * p[j] / (1 - p[i])
        assert abs(float(exact) - val) < 1e-15


@pytest.mark.parametrize(
    "p,a,b",
    [
        ([0.9, 0.1], 1.0, 1.0),
        ([0.4, 0.3, 0.2], 1.0, 1.0),
        ([1.0, 0.2, -0.2], 1.0, 1.0),
        ([0.1, 0.3, float("nan")], 1.0, 1.0),
        ([True, 0.0, 0.0], 1.0, 1.0),
        ([0.6, 0.3, 0.1], 2.0, 1.0),
        ([0.6, 0.3, 0.1], 1.0, float("nan")),
    ],
)
def test_controls_invalid(p, a, b):
    with pytest.raises(ValueError, match="PL_INPUT"):
        o.stable_order(dict(enumerate(p)), a, b)
