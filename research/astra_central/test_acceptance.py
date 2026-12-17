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


def test_schedule_and_late_finals_are_never_dropped():
    from acceptance_audit import reconcile_schedule

    rows = sample(36)
    sched = [{k: r[k] for k in ("id", "kind", "cutoff", "post")} for r in rows]
    obs = [{k: r[k] for k in ("id", "at", "terminal", "signed_saved_readback")} for r in rows]
    obs[-1].update(at="2099-01-01T15:00:01+09:00")
    d = reconcile_schedule(sched, obs[1:], range(1, 35), range(1, 36))
    assert d["c2"]["flat"] == 36 and d["c2"]["failed"] == 2 and d["c2"]["c2"] == "FAIL"
    assert d["c3_membership"] == dict(required=35, absent=1, unexpected=0)
    assert d["c4_membership"]["absent"] == 1
    with pytest.raises(ValueError, match="SCHEDULE_OVERRIDE"):
        reconcile_schedule(sched, [dict(obs[0], kind="JUMP")], [], [])


def test_c1_no_variable_fields_or_empty_equality():
    from acceptance_audit import compare_cards
    from copy import deepcopy
    import flow

    a = flow.t.baseline(flow.sample())
    b = deepcopy(a)
    card = b["jra_official_race_card_detail"]["runners"]
    ref = compare_cards(a, b)
    card.reverse()
    card[0].update(current_body_weight=500, win_odds=4.5)
    assert compare_cards(a, b) == ref and ref["counts"]["equal"] > 0
    card[0]["trainer"] = "架空の別調教師"
    d = compare_cards(a, b)
    assert d["counts"]["different"] == 1 and d["fields"]["trainer"] == 1
    card[1]["trainer"] = None
    assert compare_cards(a, b)["counts"]["unknown"] > 0
    card.append(deepcopy(card[0]))
    with pytest.raises(ValueError, match="C1_NUMBER"):
        compare_cards(a, b)


def partition(rows):
    return (
        [{k: r[k] for k in ("id", "kind", "post", "cutoff")} for r in rows],
        [{k: v for k, v in r.items() if k not in {"kind", "post", "cutoff"}} for r in rows],
    )


def test_all_races_for_c4_and_all_signed_for_c3():
    from acceptance_audit import reconcile_schedule

    rows = sample(21)
    rows[-1].update(kind="JUMP", terminal="NOT_RUN", signed_saved_readback=False)
    rows[0].update(terminal="PAPER", reason="BUDGET", signed_final_reached=True)
    rows[1].update(
        terminal="EXCEPTION",
        error_code="STORAGE",
        signed_final_reached=True,
        signed_saved_readback=False,
    )
    rows[2].update(terminal="AKI_NO_BET_TERMINAL", signed_saved_readback=False)
    d = reconcile_schedule(*partition(rows), range(3, 20), range(20))
    assert d["c2"]["flat"] == 20 and d["c2"]["jumps"] == 1 and d["c2"]["c2"] == "WITHIN_LIMITS"
    assert d["c3_membership"] == dict(required=19, absent=2, unexpected=0)
    assert d["c3_scope_uncertain"] == 1 and d["c3_scope_contradictions"] == 0
    assert d["c4_membership"] == dict(required=21, absent=1, unexpected=0)
    rows[-1].update(terminal="PAPER", signed_saved_readback=True, signed_final_reached=False)
    d = reconcile_schedule(*partition(rows), range(21), range(21))
    assert d["c3_membership"] == dict(required=20, absent=0, unexpected=1)
    assert d["c3_scope_contradictions"] == 1 and not d["adoption_authority"]


def test_one_jst_day_including_distinct_offsets():
    rows = sample(20)
    rows[0].update(at="2099-01-01T06:00:00Z", post="2099-01-01T06:15:00Z")
    assert classify(rows)["evaluation_day_jst"] == "2099-01-01"
    rows[1].update(post="2099-01-01T15:00:00Z")
    with pytest.raises(ValueError, match="MULTIPLE_EVALUATION_DAYS"):
        classify(rows)


@pytest.mark.parametrize(
    "stamp,failed,unknown",
    [
        ("2099-01-01T15:00:00", 0, 1),
        ("2099-01-01T06:00:00+00:00", 0, 0),
        ("2098-12-31T23:59:59+09:00", 0, 1),
        ("2099-01-02T01:00:00+09:00", 1, 0),
    ],
)
def test_preceding_replay_is_unconfirmed_and_next_day_is_late(stamp, failed, unknown):
    rows = sample(20)
    rows[0]["at"] = stamp
    d = classify(rows)
    assert (d["failed"], d["unknown"]) == (failed, unknown)


@pytest.mark.parametrize("bad", [True, "", None, " 0", "0 ", 0.0])
def test_no_schedule_id_coercion(bad):
    from acceptance_audit import reconcile_schedule

    schedule, obs = partition(sample(2))
    obs[0]["id"] = bad
    with pytest.raises(ValueError, match="SCHEDULE_ID"):
        reconcile_schedule(schedule, obs, [], [])


def test_c1_clocks_unknown_and_missing_never_disappear():
    from acceptance_audit import compare_cards
    from copy import deepcopy
    import flow

    a = flow.t.baseline(flow.sample())
    b = deepcopy(a)
    b["source_freeze_at"] = "2099-01-01T05:50:00Z"
    assert compare_cards(a, b)["counts"] == {"equal": 126}
    b["source_freeze_at"] = "2099-01-01T06:01:00Z"
    assert compare_cards(a, b)["fields"] == {"source_freeze_at": 1, "post_cutoff_source": 1}
    for row in a["jra_official_race_card_detail"]["runners"]:
        del row["recent_runs"]
    d = compare_cards(a, a)
    assert d["counts"] == {"equal": 18, "unknown": 3}
    assert d["fields"] == {"history_unavailable": 3}
    for row in a["jra_official_race_card_detail"]["runners"]:
        row["recent_runs"] = []
    assert compare_cards(a, a)["fields"] == {"history_scope": 3}
    for row in a["jra_official_race_card_detail"]["runners"]:
        row["career_record"] = {"starts": 0}
    assert compare_cards(a, a)["fields"] == {"empty_history_not_independently_confirmed": 3}


@pytest.mark.parametrize("missing", [None, False, "  ", [], [None], float("nan"), float("inf")])
def test_c1_empty_or_invalid_cannot_compare_as_equal(missing):
    from acceptance_audit import compare_cards
    import flow

    a = flow.t.baseline(flow.sample())
    a["jra_official_race_card_detail"]["runners"][0]["recent_runs"][0]["passing_positions"] = missing
    assert compare_cards(a, a)["fields"] == {"passing_positions": 1}


def test_calendar_and_count_boundaries_exhaustive():
    for n in range(1, 61):
        for k in range(n + 1):
            rows = sample(n)
            for i in range(k):
                rows[i].update(error_code="E" + str(i))
            d = classify(rows)
            assert (d["c2"] == "WITHIN_LIMITS") == (k <= n // 20)
            assert d["technical_rollback_exceeded"] == (k > n // 10)
            if k >= 2:
                rows[0]["error_code"] = rows[1]["error_code"]
                assert classify(rows)["c2"] == "FAIL"
