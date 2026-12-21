"""Test the closed-form discordance bounds and decision-impact witnesses."""

from fractions import Fraction as F
from itertools import combinations, permutations, product
from copy import deepcopy
import pytest
import tie_audit as t


def test_tie_without_rounding():
    proof = t.proof()
    assert sum(F(str(v)) for v in proof["WIN"]["terms"].values()) == 0
    assert F(proof["PLACE"]["exact_difference"]) == F(758, 625)
    assert len(t.DIFFERENCE) == 3


@pytest.mark.parametrize(
    "scenario,needs,counts,hits,affected",
    [
        ("width", [6400, 8000], [64, 80], [128, 160], ["10"]),
        ("capital", [9400, 14000], [94, 0], [188, 0], ["10", "6"]),
        ("pair", [0, 5400], [0, 54], [0, 160], ["10", "3", "4", "5"]),
    ],
)
def test_exact_tie_reaches_effective_ticket_or_terminal(scenario, needs, counts, hits, affected):
    x = t.evaluate(scenario)
    y = t.evaluate(scenario, 10, 2)
    assert x == t.evaluate(scenario, reverse=True)
    assert y == t.evaluate(scenario, 10, 2, reverse=True)
    assert x[0]["input_scores_sha256"] == y[0]["input_scores_sha256"]
    assert [z[0]["required"] for z in (x, y)] == needs
    assert [z[0]["effective_tickets"] for z in (x, y)] == counts
    assert [len(z[1]) for z in (x, y)] == hits
    if scenario == "width":
        assert x[1] < y[1]
    if scenario == "capital":
        assert y[0]["decision"] == "PAPER"
    if scenario == "pair":
        assert "NO_BET_DIAGNOSTIC" in x[0]["decision"]
    rows = t.field(scenario)[2]["runners"]
    ref = deepcopy(rows)
    result = t.shadow(rows)
    assert result["sensitive_p2"]["BASE"] == affected
    assert result["sensitive_p2"]["REVIEW"] == []
    assert result["possible_discordance_band_change"] == (scenario == "capital")
    assert not result["authority"] and ref == rows
    # Only the 10-vs-2 comparison is lexical here. Shared numeric order
    # would still select one of these two different outcomes.
    assert x[0]["static_top"] == y[0]["anchors"]["W"] == "A"
    assert y[0]["static_top"] == x[0]["anchors"]["W"] == "B"
    assert x[0]["triggers"] == y[0]["triggers"]
    assert x[0]["triggers"]["P2"] == "BASE"


def brute(pairs, ids):
    n = len(pairs)
    ranks = [sorted(range(n), key=lambda i: (-pairs[i][col], ids[i])) for col in range(2)]
    return sum(
        (ranks[0].index(i) < ranks[0].index(j)) != (ranks[1].index(i) < ranks[1].index(j))
        for i, j in combinations(range(n), 2)
    )


def test_all_small_tie_patterns_and_shared_orders():
    for sample in product(list(product((0, 1, 2), repeat=2)), repeat=4):
        d = t.discordance_bounds(sample)
        counts = [brute(sample, order) for order in permutations(range(4))]
        assert (min(counts), max(counts)) == (d["low"], d["high"])


def test_unchanged_when_support_is_symmetric():
    a = t.field("width")[2]["runners"]
    same = [deepcopy(a[2]) for _ in range(10)]
    for i, r in enumerate(same):
        r["runner_id"] = str(i + 1)
    result = t.shadow(same)
    assert not any(result["sensitive_p2"].values())
    assert result["discordance"] == dict(denominator=45, low=0, high=0, common_ties=45)
    assert not result["possible_discordance_band_change"]


@pytest.mark.parametrize(
    "values", [[], [(1, 2)], [(None, 1), (2, 3)], [(True, 2), (1, 2)], [(float("nan"), 0), (0, 1)]]
)
def test_malformed_scores(values):
    with pytest.raises(ValueError, match="DISCORDANCE_INPUT"):
        t.discordance_bounds(values)
