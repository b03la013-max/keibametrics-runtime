"""Drive HQ3 LOCAL CP050 (L64) n501: delivery_ledger / formal_eval display hardening (record-only).

Synthetic counterexamples copied from Astra l64_cases.py (no operator interface).
"""

from datetime import datetime

import pytest
from runtime.local_autopilot import delivery_ledger as d
from runtime.local_autopilot import formal_eval as e

NOW = datetime.fromisoformat("2026-12-28T00:46:27.506391+09:00")
DAY = "2026-12-27"
POST = DAY + "T18:45:00+09:00"


def observed(state="SETTLED", **extra):
    row = dict(post_current=POST, status=state, **extra)
    return d._observe_outcomes_safe(dict(race_date=DAY, races=dict(R=row)), NOW)


@pytest.mark.parametrize(
    "order",
    [
        [1, 1, 2],
        ["2", 2, 3],
        [True, 2, 3],
        [0, 2, 3],
        ["A"],
        [None],
        [-1],
        [3.0],
        ["１２"],
    ],
)
def test_no_fake_order(order):
    r = observed(
        settlement=dict(order=order),
        formal_settlement=dict(result_receipt_verified=True),
    )
    assert r["uncertain"] == ["R"] and not r["receipt_flag"]


@pytest.mark.parametrize(
    "order", [[1, 3, 2], ["1", 2, "3"], ["01", "02", "03", "04"], [10, 2, 3]]
)
def test_typed_order(order):
    r = observed(
        settlement=dict(order=order),
        formal_settlement=dict(result_receipt_verified="false"),
    )
    assert r["reported_results"] == ["R"] and not r["receipt_flag"]


@pytest.mark.parametrize(
    "time",
    [
        DAY + "T24:00:00+09:00",
        DAY + "T17:50:00",
        DAY + "T22:00:00-00:00",
        DAY + "T23:31:00+08:60",
        DAY + "T23:60:00+09:00",
    ],
)
def test_due_has_real_timestamp(time):
    t = observed("PRESTART_PUSH_VERIFIED", result_next_at=time)
    assert t["check_time"] == ["R"] and t["next_day"] == []


@pytest.mark.parametrize(
    "at,elapsed",
    [
        ("2026-12-27T15:46:27.506391Z", True),
        ("2026-12-28T00:46:27.506392+09:00", False),
    ],
)
def test_exact_boundary(at, elapsed):
    v = observed("PRESTART_PUSH_VERIFIED", result_next_at=at)
    assert v["next_day"][0]["elapsed"] is elapsed


@pytest.mark.parametrize(
    "state,marker",
    [
        ("UNSIGNED", DAY + "T13:40:00+09:00"),
        ("SIGNED_FINAL", "False"),
        ("SIGNED_FINAL", True),
        ("SIGNED_FINAL", "2026-12-28T04:00:00+09:00"),
    ],
)
def test_false_sent(state, marker):
    v = observed(
        "ABANDONED", formal=dict(status=state, delivery=dict(USER_DELIVERY_SENT=marker))
    )
    assert (
        v["called_off"] == ["R"]
        and v["submitted_on_calloff"] == []
        and v["check_time"] == ["R"]
    )


def test_sent_flag_is_separate():
    v = observed(
        "ABANDONED",
        formal=dict(
            status="SIGNED_FINAL",
            delivery=dict(USER_DELIVERY_SENT=DAY + "T14:33:00+09:00"),
        ),
    )
    assert v["submitted_on_calloff"] == ["R"] and not v["receipt_flag"]


def sample(**updates):
    w = dict(
        winner_rank_static=3,
        winner_rank_krs_ssr_w=1,
        top3_capture_static=2,
        top3_capture_krs_ssr_t3=1,
    )
    w.update(updates)
    return dict(krs=w, cap=dict(mode="LIVE_R54"), revision=1)


@pytest.mark.parametrize("n,m", [(1, 0), (1, 2), (2, 1)])
def test_require_same_length(n, m):
    a = e._measurement_scope_safe([sample()] * n, [("R54", "", 60)] * m)
    assert a == {"error": "ValueError"}


@pytest.mark.parametrize(
    "key,val",
    [
        ("winner_rank_static", False),
        ("winner_rank_static", 0),
        ("winner_rank_static", "2"),
        ("top3_capture_static", 4),
        ("top3_capture_static", None),
        ("top3_capture_krs_ssr_t3", -1),
    ],
)
def test_no_invalid_direction(key, val):
    v = e._measurement_scope_safe([sample(**{key: val})], [("R54", "", 60)])
    assert (
        v["krs_direction_unscored"] == 1
        and v["krs_same_nonzero"] == v["krs_opposite"] == 0
        and v["settled_live"] == [["R54", "", 60, 1]]
    )
