"""Drive 精読 HQ3_BAN_CP026（B26ReadRed/B26Read）：reference_races の任意の読取監査 read_audit（既定の標本は不変）。
Exercise file boundary using invented cards only."""

import json
import sys
from pathlib import Path

import pytest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "runtime/banei_autopilot"))
import challengers
import ltr_nar as m


def put(p, x):
    p.write_text(json.dumps(x))


def fixture(path):
    day = path / "2026-11-21"
    day.mkdir()
    rows = [
        dict(
            no=i, load=680, name="H" + str(i), win_rank=i, place_rank=i, pop=i, x=[0.0]
        )
        for i in range(1, 6)
    ]
    put(day / "queue.json", dict(races={"01": dict(effective="rev2"), "02": {}}))
    for n in ("01", "02"):
        put(day / f"R{n}.json", dict(evaluation=dict(rows=rows), revision=1))
        put(day / f"R{n}.result.json", dict(order=[1, 2, 3]))
    put(day / "R01.rev2.json", dict(evaluation=dict(rows=rows), revision=2))
    return day, [dict(key=("20261121", n), top=[0, 1, 2], rows=rows) for n in (1, 2)]


def run(path, rc, monkeypatch, diag):
    monkeypatch.setattr(
        m, "scores", lambda r, k, b: -np.arange(len(r["rows"]), dtype=float)
    )
    return m.production_compare(
        rc, dict.fromkeys(("FUND", "MKT", "NOT3")), path, read_audit=diag
    )


@pytest.mark.parametrize(
    "f,bad,reason",
    [
        ("R01.rev2.json", [], "bad_evaluation"),
        ("R01.rev2.json", dict(evaluation="x"), "bad_evaluation"),
        ("R01.rev2.json", dict(evaluation=dict(rows=[])), "bad_evaluation"),
        ("R01.rev2.json", dict(evaluation=dict(rows=5)), "bad_evaluation"),
        ("R01.result.json", False, "bad_result"),
        ("R01.result.json", dict(order="123"), "bad_result"),
        ("R01.result.json", dict(order=[1, 2]), "bad_result"),
        ("R01.result.json", dict(order=[1, 1, 3]), "bad_result"),
        ("R01.result.json", dict(order=[True, 2, 3]), "bad_result"),
        ("R01.result.json", dict(order=[1, 2, 0]), "bad_result"),
        ("R01.result.json", dict(order=[1, 2, 11]), "bad_result"),
    ],
)
def test_malformed_file(tmp_path, monkeypatch, f, bad, reason):
    day, rc = fixture(tmp_path)
    put(day / f, bad)
    d = {}
    mtr = run(tmp_path, rc, monkeypatch, d)
    assert d == dict(enumerated=2, read=1, **{reason: 1})
    assert mtr["_pair_audit"] == dict(no_production_record=1, compared=1)
    assert mtr["PROD_WIN"]["races"] == 1


@pytest.mark.parametrize("bad", [[], {}, "q", dict(races=[]), dict(races=None)])
def test_queue(tmp_path, bad):
    day, _ = fixture(tmp_path)
    put(day / "queue.json", bad)
    d = {}
    assert not challengers.reference_races(tmp_path, read_audit=d)
    assert d == dict(bad_queue=1)


@pytest.mark.parametrize(
    "key,spec",
    [
        ("01", None),
        ("01", True),
        ("xx", {}),
        ("013", {}),
        ("00", {}),
        ("01", dict(effective="rev3")),
    ],
)
def test_bad_entries(tmp_path, key, spec):
    day, _ = fixture(tmp_path)
    put(day / "queue.json", dict(races={key: spec, "02": {}}))
    d = {}
    rows = challengers.reference_races(tmp_path, read_audit=d)
    assert [r[1] for r in rows] == ["02"]
    assert d == dict(enumerated=2, read=1, bad_entry=1)


@pytest.mark.parametrize(
    "mode,reason",
    [("absent", "file_missing"), ("directory", "read_error"), ("empty", "read_error")],
)
def test_missing_effective(tmp_path, mode, reason):
    day, _ = fixture(tmp_path)
    src = day / "R01.rev2.json"
    src.unlink()
    if mode == "directory":
        src.mkdir()
    if mode == "empty":
        src.write_text("")
    d = {}
    assert [r[1] for r in challengers.reference_races(tmp_path, read_audit=d)] == ["02"]
    assert d == dict(enumerated=2, read=1, **{reason: 1})


def test_unchanged(tmp_path):
    fixture(tmp_path)
    d = {}
    x = challengers.reference_races(tmp_path, read_audit=d)
    assert x == challengers.reference_races(tmp_path)
    assert [r[2]["revision"] for r in x] == [2, 1]
    assert d == dict(enumerated=2, read=2)


@pytest.mark.parametrize("which", ["result", "prediction"])
@pytest.mark.parametrize("bad", [False, True, 1, 0, None, "2", 2.0])
def test_explicit_mismatch(tmp_path, which, bad):
    day, _ = fixture(tmp_path)
    file, key = (
        ("R01.result.json", "effective_revision")
        if which == "result"
        else ("R01.rev2.json", "revision")
    )
    obj = json.loads((day / file).read_text())
    obj[key] = bad
    put(day / file, obj)
    d = {}
    assert [r[1] for r in challengers.reference_races(tmp_path, read_audit=d)] == ["02"]
    assert d == dict(enumerated=2, read=1, revision_conflict=1)
    assert len(challengers.reference_races(tmp_path)) == 2


def test_invalid_queue_json(tmp_path):
    day, _ = fixture(tmp_path)
    (day / "queue.json").write_text("[")
    d = {}
    assert not challengers.reference_races(tmp_path, read_audit=d)
    assert d == dict(queue_error=1)
