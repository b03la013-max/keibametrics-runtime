import pytest
from aki_audit import L, exact_band, external, run_case, sweep, tie
from coverage_controls import bounds, bits
from ticket_audit import hit_set


def test_registered_external_symmetric_threshold():
    down, up = run_case(10, 9), run_case(10, 11)
    assert down["registered"] == "LOW" and up["registered"] == "MID"
    assert down["exact_decimal"] == up["exact_decimal"] == "MID"
    assert down["columns"] == up["columns"]
    assert up["AKI_total"] - down["AKI_total"] == 5
    assert sweep()["-10"]["binary_mismatches"] > 0


@pytest.mark.parametrize(
    "x,expected",
    [
        (6.9, "HIGH"),
        (7, "HIGH"),
        (7.1, "MID"),
        (8.9, "MID"),
        (9, "MID"),
        (9.1, "LOW"),
        (10, "LOW"),
        (10.9, "LOW"),
        (11, "MID"),
        (11.1, "MID"),
        (12.9, "MID"),
        (13, "HIGH"),
    ],
)
def test_exact_edges(x, expected):
    edges = L.POLICY["external_change_edges"]
    assert exact_band({"1": 10, "2": 2}, {"2": 2, "1": x}, edges) == expected
    assert (
        external({"going": "良", "win_odds": {"1": 10}}, {"going": "重", "win_odds": {"1": x}}, edges)
        == "HIGH"
    )


@pytest.mark.parametrize("x", [True, 0, -1, None, float("nan"), float("inf")])
def test_invalid_odds(x):
    with pytest.raises(ValueError):
        exact_band({"1": 10}, {"1": x}, [0.1, 0.3])


def test_lexical_axis_is_not_the_static_leader():
    a, b = tie(2), tie(10)
    for item in [a, b]:
        assert item["static_top"] == ["2", "10"] and item["compiler_axis"] == "10"
        assert len(set(item["tied_scores"])) == 1
    assert (a["ASI"], b["ASI"]) == (60, 40)
    assert a["triggers"] == b["triggers"]


@pytest.mark.parametrize(
    "seed,grouped,choices,covered,maximum",
    [(19, False, 1, 8, 8), (28, True, 126, 48, 48), (352, True, 330, 41, 42)],
)
def test_exhaustive_equal_cost_control(seed, grouped, choices, covered, maximum):
    _, _, m, p, r, _ = L.trial(seed, grouped=grouped)
    result = bounds(m, p, r["added_head"], 10)
    assert result["subsets"] == choices and result["max_structural"] == maximum
    assert result["covered"] == covered and not result["strict_superset_with_head"]
    assert bits(p["tickets"], 10).bit_count() == len(hit_set(p["tickets"], 10))


def test_propagation_includes_the_discontinuous_correction():
    from aki_audit import boundary_controls
    from jra_aki_capital_preflight import sha

    grid = boundary_controls()
    for group, delta in (("stable_eligible", 15), ("without_correction", 5)):
        rows = grid[group]
        assert (
            rows[0]["calculated_total"] + delta == rows[0]["decimal_total"] == rows[1]["decimal_total"]
        )
        assert rows[1]["calculated_total"] == rows[1]["decimal_total"]
        assert rows[3]["decimal_total"] == rows[0]["decimal_total"]
        assert (
            rows[4]["decimal_total"]
            == rows[5]["decimal_total"]
            == rows[6]["decimal_total"]
            == rows[7]["decimal_total"]
        )
        for i in (4, 5):
            assert rows[i]["decimal_total"] - rows[i]["calculated_total"] == 5
        for key in ("other_axes", "ticket_hash", "triggers", "columns", "planned", "decision"):
            assert len({sha(row[key]) for row in rows}) == 1
        assert rows[0]["planned"] == 9
