"""n507（Drive HQ3_LOCAL_CP061 L76、Astra local76_cases を移植）：B10 の組合せ版 Recoverability Q は、
保存した odds/<key>.combo.json が当該レース（key・rid）・現在の発走時刻・要求→受信の時刻順と一致し、
オッズの組番と値が正しい券種だけを使う。証拠のみ（券面・点数・署名に影響しない）。"""

import ast
import inspect
from pathlib import Path

import pytest
from runtime.local_autopilot import review, robustness

AT = "2026-12-28T10:30:00+09:00"
KEY = "TST_01"
RID = "test-race-one"
EXPECTED = dict(rid=RID, post_current=AT)


def fixture():
    return dict(
        race=KEY,
        rid=RID,
        post=AT,
        kinds={"sanrenfuku": "OK", "umatan": "PARTIAL"},
        audit={
            k: dict(
                requested_at="2026-12-28T10:26:50+09:00",
                received_at="2026-12-28T10:27:00+09:00",
                fetched_at="2026-12-28T10:27:00+09:00",
            )
            for k in ["sanrenfuku", "umatan"]
        },
        odds={"sanrenfuku": {"1-2-3": 9.5}, "umatan": {"1-2": 6.2}},
    )


def actual(c, record=EXPECTED):
    path = Path("sandbox")

    def get(p):
        assert p == path / "odds" / (KEY + ".combo.json")
        return c

    (node,) = [
        t
        for t in ast.walk(ast.parse(inspect.getsource(review.build)))
        if isinstance(t, ast.Call)
        and getattr(t.func, "attr", "") == "combo_recover_odds"
    ]
    params = dict(key=KEY, r=record, day_dir=path, _load=get, robustness=robustness)
    return eval(
        compile(ast.Expression(node), "review-integration", "eval"),
        {"__builtins__": {}},
        params,
    )


def mark(odds):
    return robustness.recoverability(
        [dict(bet_type="TRIO", selection=[1, 2, 3], stake=100)], [1, 2, 3], odds=odds
    )


def test_no_records():
    assert actual(None) == (None, None)


def test_valid_offset_and_partial():
    c = fixture()
    c.update(post="2026-12-28T01:30:00Z")
    ods, why = actual(c)
    assert why["EXACTA"]["used"] and why["TRIO"]["used"]
    assert mark(ods)["q_min"] == 9.5 and mark(ods)["evidence_only"]


@pytest.mark.parametrize(
    "change",
    [
        {"race": "TST_02"},
        {"rid": "wrong"},
        {"rid": None},
        {"post": "2026-12-28T12:30:00+09:00"},
    ],
)
def test_wrong_queue_cannot_rescue(change):
    c = fixture()
    c.update(change)
    ods, why = actual(c)
    assert mark(ods)["status"] == "UNKNOWN"
    assert all(not r["used"] for r in why.values())


def test_after_authoritative_post():
    c = fixture()
    c["post"] = "2026-12-28T10:35:00+09:00"
    for v in c["audit"].values():
        v["received_at"] = v["fetched_at"] = "2026-12-28T10:32:00+09:00"
    ods, why = actual(c)
    assert mark(ods)["status"] == "UNKNOWN" and not why["TRIO"]["used"]


@pytest.mark.parametrize("bad", [{}, dict(rid=RID), dict(post_current=AT)])
def test_incomplete_origin(bad):
    assert not actual(fixture(), bad)[0]


@pytest.mark.parametrize(
    "key,stamp",
    [
        ("requested_at", "2026-12-28T10:29:00+09:00"),
        ("requested_at", None),
        ("requested_at", "2026-12-28T10:25:00"),
        ("fetched_at", "2026-12-28T10:27:10+09:00"),
        ("received_at", "2026-12-28T10:30:00+09:00"),
    ],
)
def test_broken_clock_only_affects_own_bet(key, stamp):
    c = fixture()
    c["audit"]["sanrenfuku"][key] = stamp
    ods, why = actual(c)
    assert not why["TRIO"]["used"] and why["EXACTA"]["used"] and not ods.get("TRIO")


@pytest.mark.parametrize(
    "key,value",
    [
        ("1-2-3", True),
        ("1-2-3", -1),
        ("1-2-3", float("nan")),
        ("1-2-3", float("inf")),
        ("1-2-3", "nan"),
        ("1-2-3", 0.0),
        ("1-1-2", 8.0),
        ("0-1-2", 9.0),
        ("1-2", 8.0),
        ("3-2-1", 9.0),
        ("1-2-03", 9.0),
        ("1-2-3", None),
    ],
)
def test_no_malformed_odds(key, value):
    c = fixture()
    c["odds"]["sanrenfuku"] = {key: value}
    ods, why = actual(c)
    assert not why["TRIO"]["used"] and why["EXACTA"]["used"] and not ods.get("TRIO")
