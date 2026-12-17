"""Negative and positive controls for interpreting role-conditioned selections."""

from copy import deepcopy
from itertools import combinations
import pytest
from conditional_audit import factored, constant_field, strong_field_controls, worlds, margin, probes
import lab as L


@pytest.mark.parametrize("seed,grouped", [(19, False), (28, True), (352, True), (9, False)])
def test_roles_alone_recover_dispositions(seed, grouped):
    a, w, *_ = L.trial(seed, grouped=grouped)
    for q in (a, w):
        assert all(not x["mismatches"] for x in factored(q).values())


def test_factoring_fails_for_a_pair_local_rejection():
    w, *_ = constant_field(4)
    assert factored(w)["thirds"] == dict(count=24, mismatches=0)
    q = deepcopy(w)
    q["third_dispositions"][0]["status"] = "EXCLUDE"
    assert factored(q)["thirds"]["mismatches"] == 1
    q["third_dispositions"].pop()
    assert factored(q)["thirds"]["mismatches"] == 2
    q["pair_dispositions"].append(q["pair_dispositions"][0])
    with pytest.raises(ValueError, match="DUPLICATE_DISPOSITION"):
        factored(q)


def test_capital_applies_common_default_and_rookie_override():
    results = strong_field_controls()
    assert [r["tickets"] for r in results] == [12, 36, 80, 150, 36]
    assert [r["decision"] for r in results] == ["EXECUTE_FULL_MEC"] * 3 + ["PAPER"] * 2
    assert [r["gate"] for r in results] == ["ALLOW"] * 4 + ["PAPER"]
    assert all(r["limit"] == 100 for r in results)
    assert "local_ticket_cap" not in L.AUTH["family_scoped_authority"]["JRA"]
    assert L.AUTH["family_scoped_authority"]["LOCAL"]["local_ticket_cap"]["max_tickets"] == 60


def test_identical_every_pair_margin_does_not_identify_third():
    a, b, e, o = worlds()
    assert all(margin(a, k) == margin(b, k) for k in range(4))
    assert all(margin(e, *keys) == margin(o, *keys) for keys in combinations(range(4), 2))
    for left, right, k in [(a, b, 2), (e, o, 3)]:
        assert not margin(left, *range(k)).keys() & margin(right, *range(k)).keys()


def test_shadow_signal_with_same_budget_can_help_or_hurt():
    report = probes()
    for name, size in [("drive38", 8), ("drive39", 5)]:
        res = report[name]
        assert res["points_per_arm"] == size
        assert res["oracle"]["on_own_support"] > res["static"]["on_own_support"]
        assert res["oracle"]["on_opposite_support"] < res["static"]["on_opposite_support"]
    assert report["drive40"] == dict(same_pairs=True, points_per_arm=2)
    assert report["actual_engine_run"] is report["forward_oos"] is False
