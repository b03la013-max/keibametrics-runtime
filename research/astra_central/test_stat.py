from copy import deepcopy
from datetime import datetime, timedelta

import pytest
import stat_audit as s


@pytest.fixture(scope="module")
def experiment():
    return s.run()


def test_preregistered_jra_only_comparison_and_control(experiment):
    panel = experiment["comparison"]
    eligible = panel["official"]
    assert eligible["models"] == ["A", "B", "MARKET", "STATIC"]
    assert eligible["primary"] and len(eligible["arms"]) == 5
    assert eligible["counts"] == dict(orders=6, joint_metrics=6)
    rich = panel["jravan"]
    assert rich["observation_status"] == "PASS" and rich["fact_authority"] and not rich["official"]
    assert rich["notes"] == ["OFFICIAL_REQUIRED_BY_STATMODEL"]
    assert rich["budget"] == eligible["budget"] == 200 and set(rich["arms"]) == {"A_H", "A_L"}
    assert panel["late"]["notes"] == ["AFTER_CUTOFF"]
    assert "OBSERVATION_NOT_PASS" in panel["no_o1"]["notes"] and panel["no_o1"]["budget"] == 0
    for name, row in panel.items():
        assert row["production_effect"] == "NONE" and not row["forward_admission"]
        assert row["status"] == "FROZEN"
        if name != "official":
            assert not row["primary"]
            assert row["models"] == ["A", "STATIC"]
            assert row["counts"] == dict(orders=6, joint_metrics=0)


def test_registered_and_legacy_calendar_guards(experiment):
    cases = experiment["time"]["samples"]
    assert experiment["time"]["true_forward"] == 0
    assert cases["control"]["writer_margin_met"]
    assert cases["control"]["notes"] == ["MAIN_ENTRY_UNKNOWN"]
    assert "BEFORE_STATMODEL_START" in cases["too_early"]["notes"]
    assert "RECORD_DIGEST" in cases["bad_hash"]["notes"]
    for k in ("late", "edge"):
        assert "OUTSIDE_FREEZE_MARGIN" in cases[k]["notes"]
        assert not cases[k]["writer_margin_met"]
    assert {k for k, v in cases.items() if v["legacy_counted"]} == {
        "control",
        "bad_hash",
        "too_early",
        "edge",
        "late",
    }


def test_declared_main_entry_is_checked():
    post = datetime.fromisoformat("2026-12-05T15:00:00+09:00")
    frozen = post - timedelta(seconds=61)
    row = dict(race_id="KM-JRA-ZZZ-20261205-R03", frozen_at=frozen.isoformat(), post=post.isoformat())
    row["sha256"] = s.sm._sha(row)
    assert not s.conflicts(row, added_at=frozen, entry_at=frozen - timedelta(seconds=1))
    for at in (frozen, frozen + timedelta(seconds=1)):
        assert s.conflicts(row, added_at=frozen, entry_at=at) == ["PREREG_NOT_YET_ON_MAIN"]
    assert "CLOCK_UNKNOWN" in s.conflicts(dict(row, post="bad"), added_at=frozen)


def test_active_ranking_and_unknown_winner(experiment):
    cases = experiment["scores"]
    assert cases["withdrawn"]["diagnostic"]["frozen"] == {"winner_rank": 2, "top3_in_top5": 2}
    assert cases["withdrawn"]["diagnostic"]["active"] == {"winner_rank": 1, "top3_in_top5": 3}
    assert cases["active"]["legacy"]["winner_rank"] == cases["withdrawn"]["legacy"]["winner_rank"]
    assert cases["active"]["legacy"]["winner_logloss"] > cases["withdrawn"]["legacy"]["winner_logloss"]
    for k in ("unlisted_winner", "duplicated"):
        assert cases[k]["diagnostic"]["problems"] == ["TOP_THREE_UNBOUND"]
        assert cases[k]["legacy"]["winner_rank"] == 2


@pytest.mark.parametrize("v", [True, False, 0, None, -1, float("nan"), float("inf")])
def test_odds_require_full_numeric_rows(v):
    at = "2099-01-01T14:50:00+09:00"
    o = s.synthetic_official(at)["source_snapshot"]["jra_official_market_observation"]
    assert not s.market_notes(o, ["1", "2", "3"], at)
    o["runners"][0]["win_odds"] = v
    assert s.market_notes(o, ["1", "2", "3"], at) == ["ODDS_NOT_COMPLETE"]


def test_no_substitution_of_unobserved_fields():
    at = "2099-01-01T14:50:00+09:00"
    o = s.synthetic_official(at)["source_snapshot"]["jra_official_market_observation"]
    o["runners"].append(deepcopy(o["runners"][0]))
    assert s.market_notes(o, ["1", "2"], at) == ["DUPLICATED_ID", "RECONCILE_ACTIVE_SET"]
    assert "TIME_UNKNOWN" in s.market_notes(o, ["1", "2", "3"], at[:-6])
    assert s.market_notes({}, ["1"], at) == ["OBSERVATION_MISSING"]
    assert s.outcome_notes({"1": 0.9, "2": 0.1, "3": 0.1}, dict(order=["1", "2", "3"], non_starters=[]))[
        "problems"
    ] == ["SCORE_VECTOR_INVALID"]
