import pytest
from acceptance_audit import classify


def sample(n):
    return [
        dict(
            id=i,
            kind="FLAT",
            terminal="FULL_FORMAL_E2E_PASS",
            signed_saved_readback=True,
            at="2099-01-01T15:00:00+09:00",
            cutoff="2099-01-01T15:00:00+09:00",
            post="2099-01-01T15:15:00+09:00",
        )
        for i in range(n)
    ]


@pytest.mark.parametrize(
    "n,k,expected,rollback",
    [
        (36, 1, "WITHIN_LIMITS", False),
        (36, 2, "FAIL", False),
        (20, 1, "WITHIN_LIMITS", False),
        (20, 2, "FAIL", False),
        (20, 3, "FAIL", True),
        (12, 1, "FAIL", False),
    ],
)
def test_thresholds(n, k, expected, rollback):
    rows = sample(n)
    for i in range(k):
        rows[i]["error_code"] = f"E{i}"
    result = classify(rows)
    assert result["c2"] == expected
    assert result["technical_rollback_exceeded"] is rollback
    assert result["adoption_authority"] is False


def test_same_code_and_unrun():
    rows = sample(40)
    for i in (0, 1):
        rows[i]["terminal"] = "NOT_RUN"
    assert classify(rows)["c2"] == "FAIL"
    assert classify(rows)["repeated"] == ["NOT_RUN"]
    rows[0]["terminal"] = "AKI_NO_BET_TERMINAL"
    rows[2]["signed_saved_readback"] = False
    assert classify(rows)["c2"] == "WITHIN_LIMITS"


def test_paper_and_unknown():
    rows = sample(36)
    rows[0].update(terminal="PAPER", reason="BUDGET")
    rows[1].update(terminal="NO_BET", reason="NEWCOMER")
    rows[2].update(terminal="PAPER", reason="EXTERNAL_VARIATION_UNOBSERVABLE")
    rows[3].update(kind="JUMP")
    assert classify(rows)["failed"] == 1 and classify(rows)["flat"] == 35
    rows[4].update(terminal="PAPER", reason="UNREGISTERED")
    assert classify(rows)["c2"] == "UNKNOWN"
    assert classify([])["c2"] == "UNKNOWN"


def test_deadline_and_readback():
    rows = sample(36)
    rows[0]["at"] = "2099-01-01T15:00:01+09:00"
    rows[1]["signed_saved_readback"] = False
    assert classify(rows)["failed"] == 2
    with pytest.raises(ValueError):
        classify(rows + rows[:1])
