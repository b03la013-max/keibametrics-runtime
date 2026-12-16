"""Formula properties using artificial evidence. No access to archived race data."""

import pytest
import lab as L


@pytest.mark.parametrize(
    "constant,expected",
    [
        ("VERY_WEAK", (12.4808, 9.9293)),
        ("NEUTRAL", (61.8956, 62.6201)),
        ("EXCEPTIONAL", (90.898, 93.208)),
    ],
)
def test_quality_can_reduce_or_increase_tpi(constant, expected):
    rows = []
    for i, v in enumerate(("VERY_WEAK", "EXCEPTIONAL"), 1):
        row = L.runner(i, L.random.Random(1), constant=constant)
        row["evidence_features"]["official_recent_quality"] = L.feature("official_recent_quality", v)
        rows.append(row)
    lo, hi = map(L.values, L.full(rows)["runners"])
    assert hi["DCR"] - lo["DCR"] == 17.5
    assert (lo["TPI"], hi["TPI"]) == expected
    assert all(hi[k] == lo[k] for k in L.idx.BASE + ["ZAI_WIN", "ZAI_PLACE"])


@pytest.mark.parametrize(
    "starts,profile", [(0, "NEWCOMER"), (1, "LOW_CAREER"), (3, "LOW_CAREER"), (4, "ESTABLISHED")]
)
def test_missing_is_distinct_from_neutral(starts, profile):
    rng = L.random.Random(17)
    rows = [L.runner(1, rng, starts, missing=1), L.runner(2, rng, starts, constant="NEUTRAL")]
    a, b = L.full(rows)["runners"]
    assert all(a["canonical_components"][k]["profile"] == profile for k in L.idx.BASE)
    assert all(L.values(a)[k] == 50 and L.values(b)[k] == 64 for k in L.idx.BASE)
    assert L.values(a)["DCR"] == 0 and L.values(a)["TPI"] == 45.1
    assert L.values(b)["DCR"] == 64


def test_mapping_weight_totals():
    assert all(
        abs(sum(v.values()) - 1) < 1e-12
        for rows in L.M["index_profiles"].values()
        for v in rows.values()
    )
    assert abs(sum(L.idx.ZAI_WIN_WEIGHTS["v1.2"].values()) - 1.000002) < 1e-12
    assert L.idx.ZAI_PLACE_WEIGHTS["v1.1"] == L.idx.ZAI_PLACE_WEIGHTS["v1.2"]
