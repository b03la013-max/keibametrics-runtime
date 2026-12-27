"""Counterexamples to accepting a partial expression as the complete diagnostic source."""

import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path[:0] = ["runtime/analysis", "runtime"]
import benter_index_diagnostics as d

SRC = "runtime/jra_index_provenance_builder.py"
ROOT = Path(__file__).resolve().parents[2]
MODERN = (ROOT / SRC).read_text()
LEGACY = "zai_win = vals['HPI'] * .6 + vals['SSI'] * .4\n"


def parse(path, s):
    p = path / SRC
    p.parent.mkdir(parents=True)
    p.write_text(s)
    return d.weights_from_source(path, SimpleNamespace(root=path, manifest={}))


@pytest.mark.parametrize(
    "a,b",
    [
        ("round(w *", "other(w *"),
        ("round(w *", "round(q *"),
        (".items()", ".items() if w > 0"),
        ("{k: round(w", "{'X': round(w"),
        ("0.80, 6", "0.80, 6, 2"),
        ("0.80, 6", "0.80, True"),
        ("0.80, 6", "True, 6"),
        (".items()", ".other()"),
        ("0.099672}[k]", "0.099672}['HPI']"),
        (
            'for k in ZAI_WIN_WEIGHTS["v1.1"]}',
            'for k in ZAI_WIN_WEIGHTS["v1.1"] if k != "VMI"}',
        ),
        ("0.099672}", '0.099672, "ZZZ": .9}'),
        ("0.099672}", '0.099672, "VMI": .099672}'),
        ('"HPI": .20', '"HPI": True'),
        ('"HPI": .20', '"HPI": 1e999'),
        ('"HPI": .20', '"HPI": 20'),
        ("20261130", "20261232"),
        ("20261130", "20261101"),
        ('"HPI": .20', '"HPI": .20, "HPI": .20'),
    ],
)
def test_changed_table_shape_is_not_a_proof(tmp_path, a, b):
    changed = MODERN.replace(a, b, 1)
    assert changed != MODERN
    assert parse(tmp_path, changed)["status"] == "FORMULA_SOURCE_AMBIGUOUS"


@pytest.mark.parametrize(
    "line",
    [
        'ZAI_WIN_WEIGHTS["v1.2"]["HPI"] = 0',
        'ZAI_WIN_WEIGHTS["v1.2"].update({"HPI": 0})',
        'ZAI_V11_EFFECTIVE_DATE = "20261101"',
        'ZAI_WIN_WEIGHTS = {"v1.0": {"HPI": 1}}',
        "copy_ref = ZAI_WIN_WEIGHTS",
        'ZAI_WIN_WEIGHTS["v1.3"] = unknown',
        'del ZAI_WIN_WEIGHTS["v1.2"]',
        'zai_win = vals["HPI"] * .5 + vals["SSI"] * .5',
    ],
)
def test_unresolved_reassignment(tmp_path, line):
    assert (
        parse(tmp_path, MODERN + "\n" + line + "\n")["status"]
        == "FORMULA_SOURCE_AMBIGUOUS"
    )


@pytest.mark.parametrize(
    "s",
    [
        LEGACY.strip() + " + extra",
        LEGACY.strip() + " + vals['TRI'] * 0.1",
        LEGACY.strip() + " - vals['HPI'] * 0.0",
        LEGACY.strip() + " + vals['HPI'] * .6",
        LEGACY.replace("HPI", "OTHER"),
        LEGACY.replace(".4", "True"),
        LEGACY.replace(".6", "False"),
        LEGACY.replace(".6", "'bad'"),
        LEGACY.replace(".6", "1e999"),
        LEGACY.replace(".6", ".5"),
        LEGACY.replace(" + ", " - "),
        LEGACY.replace("zai_win =", "zai_win = second ="),
        LEGACY + "zai_win += .1\n",
        "zai_win = (",
        LEGACY.replace("vals['HPI']", "other['HPI']"),
    ],
)
def test_incomplete_or_mixed_old_assignment(tmp_path, s):
    assert parse(tmp_path, s)["status"] == "FORMULA_SOURCE_AMBIGUOUS"


def test_legacy_and_missing_are_distinct(tmp_path):
    v = parse(tmp_path, LEGACY)
    assert v["weights"]["HPI"] == 0.6 and v["weights"]["SSI"] == 0.4
    assert v["status"] == "READ_ONLY_AST_VERIFIED" and not v["supplied_weights_match"]
    assert parse(tmp_path / "different", MODERN)["weights"] is None


def test_explicit_rollback_indicator(tmp_path):
    r = parse(
        tmp_path,
        MODERN.replace(
            'ZAI_V12_EFFECTIVE_DATE = "20261130"', "ZAI_V12_EFFECTIVE_DATE = None"
        ),
    )
    assert r["effective_dates"]["v1.2"] is None and "v1.2" in r["weights_by_version"]


def test_alternate_constants_not_hardcoded(tmp_path):
    v = parse(
        tmp_path,
        MODERN.replace("0.80, 6", "0.75, 6").replace('"BVI": 0.15', '"BVI": 0.20'),
    )
    assert v["weights_by_version"]["v1.1"]["BVI"] == 0.2
    assert v["weights_by_version"]["v1.1"]["HPI"] == 0.15


def test_unknown_bytes_return_diagnostic(tmp_path):
    p = tmp_path / SRC
    p.parent.mkdir(parents=True)
    p.write_bytes(b"\xff")
    assert (
        d.weights_from_source(tmp_path, SimpleNamespace(root=tmp_path, manifest={}))[
            "status"
        ]
        == "FORMULA_SOURCE_AMBIGUOUS"
    )
