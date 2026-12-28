"""n477（Drive 精読 HQ3_FAMILY_GUARD03 G03venue、B10）：場別候補の市場入力の空・一部・不正を、基準券と同じ券が出た場合と分けて記録する（券面不変）。"""

from itertools import permutations
import pytest
from runtime.local_autopilot import auto_promote as ap


def play(variant, market):
    rank = list(map(str, range(1, 11)))
    roles = {i: (["W"] if int(i) <= 3 else []) + ["P2", "P3"] for i in rank}
    signed = [
        {"bet_type": "TRIFECTA", "selection": list(x), "stake": 100}
        for x in permutations(rank, 3)
    ]
    out = ap.apply_to_cap(
        {"tickets": signed[:60]},
        rank,
        roles,
        signed,
        market,
        {"candidate": "test", "variant": "GEN:" + variant},
    )
    assert len(out["tickets"]) == 60
    return out["promotion_generator_audit"]


def test_empty_market_wplus_is_not_a_computed_noop():
    r = play("WPLUS:add=1", [])
    assert r["equal_to_r54"] and r["executed"] is False
    assert r["fallback"] == "market_missing" and r["market_gap"] == "EMPTY"


def test_complete_market_retains_existing_audit_and_favorite():
    r = play("WPLUS:add=1", list(range(1, 11)))
    assert r["equal_to_r54"] and r["executed"] and "market_gap" not in r


def test_trio_protect_still_runs_without_market():
    r = play("TRIOPROT:k=12", [])
    assert (
        not r["equal_to_r54"] and r["executed"] is True and r["market_gap"] == "EMPTY"
    )


@pytest.mark.parametrize("variant", ["TRIOPROT:k=12", "WPLUS:add=1"])
def test_partial_market_is_not_an_empty_market(variant):
    r = play(variant, list(range(10, 1, -1)))
    assert r["market_gap"] == "PARTIAL" and r["market_n"] == 9 and r["field_n"] == 10
    assert r["executed"] is True and not r["fallback"]


@pytest.mark.parametrize("bad", [[1] * 10, [14, 2], ["1", "2"], [True, 2]])
def test_wrong_field_is_not_just_missing(bad):
    r = play("WPLUS:add=1", bad)
    assert r["market_gap"] == "INVALID"


def test_no_market_required_for_disabled_addition():
    r = play("WPLUS:add=0", [])
    assert r["executed"] and "market_gap" not in r
