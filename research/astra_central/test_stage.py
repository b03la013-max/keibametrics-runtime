"""No published stage rows. Check ambiguity against exhaustive subsets."""

from itertools import combinations, product
from math import nan
import pytest
import stage_audit as S


def test_identifiability_of_tied_front():
    tied = S.trial("tied")
    reverse = S.trial("reversed")
    assert (tied["existing"]["front3_keep_rate"], reverse["existing"]["front3_keep_rate"]) == (1, 0)
    assert tied["independent"] == reverse["independent"]
    a = tied["independent"]["checked_front"]
    assert a["lower"] == 0 and a["upper"] == 1 and a["take"] == 3


@pytest.mark.parametrize("vals", [(1, 2, 3, 4, 5), (1, 1, 1, 1, 1), (1, 2, 2, 2, 3), (2, 2, 3, 3, 3)])
def test_bounds_against_independent_subsets(vals):
    choices = list(combinations(range(len(vals)), 3))
    low = min(sum(vals[i] for i in group) for group in choices)
    choices = [group for group in choices if sum(vals[i] for i in group) == low]
    for known in product([None, 1, 4], repeat=len(vals)):
        result = S.checked_front(dict(enumerate(vals)), dict(enumerate(known)))
        least = min(sum(known[i] == 1 for i in g) for g in choices)
        most = max(sum(known[i] != 4 for i in g) for g in choices)
        assert (result["lower"], result["upper"]) == (least / 3, most / 3)


@pytest.mark.parametrize(
    "label,n,baseline", [("complete", 6, 1), ("partial", 3, 0.5), ("absent", 0, 0), ("one", 0, 1)]
)
def test_missing_interval_is_not_a_miss(label, n, baseline):
    t = S.trial(label)
    assert t["existing"]["iqr_coverage"] == baseline
    d = t["independent"]
    assert d["eligible_intervals"] == n and d["covered"] == n
    assert d["coverage"] == (1 if n else None)


def test_missing_actual_does_not_change_prediction_set():
    a = S.trial("lead_missing")["independent"]["checked_front"]
    assert a["lower"] == 2 / 3 and a["upper"] == 1 and a["known"] == 5


@pytest.mark.parametrize("bad", [[1], [1, 2, 3, 4, 5], [0, 1], [7, 2], [True, 1], [1.5, 2], None])
def test_missing_corner(bad):
    assert not S.passing(bad, 6)
    assert S.passing([1, 2], 6) == {"3角": 1, "4角": 2}
    assert S.passing([2, 1, 3, 4], 6) == {"1角": 2, "3角": 3, "4角": 4}


def test_invalid_source_identity_and_quantiles():
    f, h = S.reference()
    q = f["krs_prediction_utility"]["summary"]
    q[0]["positions"]["4角"]["p25"] = 2
    q[1]["positions"]["4角"]["median"] = nan
    result = S.audit(f, h)
    assert result["invalid"] == 2 and result["eligible_intervals"] == 4
    assert result["checked_front"] is None
    q[0]["horse_no"] = 2
    with pytest.raises(ValueError, match="AMBIGUOUS_IDS"):
        S.audit(f, h)


def test_symmetric_missingness_for_same_k():
    x = S.missing_rank()
    assert x["existing"]["P2"] == dict(krs_topk=0, races=1, static_topk=1)
    assert x["independent"]["P2"] is None
    assert x["independent"]["P3"] == dict(static_hit=True, krs_hit=True)
