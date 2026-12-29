"""Drive 精読 HQ3_BAN_CP026（B26Red/B26Shape）：辞書化の前に名簿構造と順位の全単射を検査（記録のみ）。
Fault injection at the real caller, without external files."""

import copy
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "runtime/banei_autopilot"))
import challengers
import ltr_nar as m


def pair():
    rows = [
        dict(
            no=i,
            load=680,
            name="A" + str(i),
            win_rank=6 - i,
            place_rank=i,
            pop=i,
            x=[0.0],
        )
        for i in range(1, 6)
    ]
    return dict(key=("20261121", 1), top=[0, 1, 2], rows=copy.deepcopy(rows)), dict(
        evaluation=dict(rows=rows)
    )


def measure(monkeypatch, r, p):
    r2, p2 = pair()
    r2["key"] = ("20261122", 1)
    records = [("2026-11-21", "1", p, {}), ("2026-11-22", "1", p2, {})]
    monkeypatch.setattr(challengers, "reference_races", lambda root: records)
    monkeypatch.setattr(
        m, "scores", lambda rc, k, b: -np.arange(len(rc["rows"]), dtype=float)
    )
    return m.production_compare([r, r2], dict.fromkeys(("FUND", "MKT", "NOT3")), None)


@pytest.mark.parametrize("side", ["nar", "prediction"])
@pytest.mark.parametrize("bad", [None, [], {}, [None], [123], [[]], 0, True, "x", [{}]])
def test_bad_field(monkeypatch, side, bad):
    r, p = pair()
    if side == "nar":
        r["rows"] = bad
    else:
        p["evaluation"]["rows"] = bad
    assert m.pair_audit_reasons(r, p)
    metrics = measure(monkeypatch, r, p)
    assert metrics["PROD_WIN"]["races"] == 1
    assert metrics["PROD_WIN"]["winner_rank"] == 5
    assert metrics["_pair_audit"]["held_malformed"] == 1


@pytest.mark.parametrize("bad", [None, [], {}, [1], 1, "no"])
def test_bad_evaluation(monkeypatch, bad):
    r, p = pair()
    p["evaluation"] = bad
    assert "malformed_prediction" in m.pair_audit_reasons(r, p)
    assert measure(monkeypatch, r, p)["_pair_audit"]["held_malformed"] == 1


@pytest.mark.parametrize("bad", [None, {}, [], 1, "no"])
def test_direct_bad(bad):
    r, p = pair()
    for left, right in [(r, bad), (bad, p), (bad, bad)]:
        assert m.pair_audit_reasons(left, right)


@pytest.mark.parametrize("side", ["nar", "prediction"])
@pytest.mark.parametrize("bad", [[], {}, True, 0, "1", 1.0, 11])
def test_bad_identity(monkeypatch, side, bad):
    r, p = pair()
    (r if side == "nar" else p["evaluation"])["rows"][0]["no"] = bad
    assert "invalid_no" in m.pair_audit_reasons(r, p)
    assert measure(monkeypatch, r, p)["_pair_audit"]["held_malformed"] == 1


@pytest.mark.parametrize("field", ["win_rank", "place_rank"])
@pytest.mark.parametrize(
    "bad", [None, [], True, 0, -1, 2.1, "2", 6, float("nan"), float("inf"), 2]
)
def test_bad_rank(monkeypatch, field, bad):
    r, p = pair()
    p["evaluation"]["rows"][0][field] = bad
    met = measure(monkeypatch, r, p)
    assert met["PROD_WIN"]["races"] == 1
    assert met["_pair_audit"]["invalid_" + field] == 1
    assert met["_pair_audit"]["held_malformed"] == 1


def test_both_empty():
    assert set(m.pair_audit_reasons(dict(rows=[]), dict(evaluation=dict(rows=[])))) == {
        "malformed_nar",
        "malformed_prediction",
    }


def test_same_values_untouched(monkeypatch):
    r, p = pair()
    p["evaluation"]["rows"].reverse()
    old = copy.deepcopy((r, p))
    result = measure(monkeypatch, r, p)
    assert result["_pair_audit"] == dict(compared=2)
    assert result["PROD_WIN"]["winner_rank"] == 5
    assert result["PROD_PLACE"]["winner_rank"] == 1
    assert (r, p) == old


def test_prev_flags_same(monkeypatch):
    r, p = pair()
    p["evaluation"]["rows"][1]["name"] = ""
    result = measure(monkeypatch, r, p)
    assert result["_pair_audit"] == dict(
        compared=2, compared_with_flags=1, missing_name=1
    )
