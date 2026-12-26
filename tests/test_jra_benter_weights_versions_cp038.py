"""Diagnostics: per-version ZAI_WIN weights are read from the provenance builder's syntax tree (Drive 精読 2026-12-27, n479).

Source: Astra HQ3_JRA_CP038 (Drive, 2026-12-27 06:43 JST) P0 / history/J38Weights.patch: weights_from_source looked for
a `zai_win = vals[...] * c + ...` assignment and returned FORMULA_SOURCE_AMBIGUOUS for the current versioned table
(ZAI_WIN_WEIGHTS v1.0 / v1.1 / v1.2). Diagnostics only: the source is parsed, never executed; no single coefficient
is reported for a mixed period; production weights unchanged."""
import ast, sys
from pathlib import Path
import pytest
sys.path[:0] = ["runtime/analysis", "runtime"]
import benter_index_diagnostics as d
import jra_index_provenance_builder as pb

ROOT = Path(__file__).resolve().parents[1]


class _Inputs:
    def __init__(self, root):
        self.root = Path(root).resolve()
        self.manifest = {}


def test_current_builder_matches_runtime_tables():
    out = d.weights_from_source(ROOT, _Inputs(ROOT))
    assert out["status"] == "READ_ONLY_AST_VERSIONED"
    assert out["weights"] is None  # mixed period: no single coefficient
    assert set(out["weights_by_version"]) == set(pb.ZAI_WIN_WEIGHTS)
    for v, w in pb.ZAI_WIN_WEIGHTS.items():
        assert out["weights_by_version"][v] == pytest.approx({k: float(x) for k, x in w.items()}, abs=0)
    assert "BVI" not in out["weights_by_version"]["v1.0"]  # absent stays absent, not 0
    assert out["effective_dates"] == {"v1.1": pb.ZAI_V11_EFFECTIVE_DATE, "v1.2": pb.ZAI_V12_EFFECTIVE_DATE}


def test_legacy_single_formula_still_read(tmp_path):
    p = tmp_path / "runtime/jra_index_provenance_builder.py"
    p.parent.mkdir(parents=True)
    p.write_text("def f(vals):\n    zai_win = vals['HPI'] * 0.6 + vals['SSI'] * 0.4\n    return zai_win\n")
    out = d.weights_from_source(tmp_path, _Inputs(tmp_path))
    assert out["status"] == "READ_ONLY_AST_VERIFIED"
    assert out["weights"]["HPI"] == 0.6 and out["weights"]["VMI"] == 0.0


@pytest.mark.parametrize("src", [
    "X = 1\n",
    "ZAI_WIN_WEIGHTS = {'v1.0': {'HPI': f()}}\n",
    "ZAI_WIN_WEIGHTS = {'v1.0': {'HPI': .5}}\nZAI_WIN_WEIGHTS['v1.2'] = {k: g()[k] for k in ZAI_WIN_WEIGHTS['v1.0']}\n",
    "ZAI_WIN_WEIGHTS = {'v1.0': {'HPI': .5}}\nZAI_WIN_WEIGHTS['v1.2'] = {k: {'SSI': .5}[k] for k in ZAI_WIN_WEIGHTS['v1.0']}\n",
])
def test_unrecognised_shapes_stay_ambiguous(tmp_path, src):
    p = tmp_path / "runtime/jra_index_provenance_builder.py"
    p.parent.mkdir(parents=True)
    p.write_text(src)
    assert d.weights_from_source(tmp_path, _Inputs(tmp_path))["status"] == "FORMULA_SOURCE_AMBIGUOUS"


def test_source_is_not_imported_by_the_reader():
    # A side effect in the builder must not run while reading it.
    tree = ast.parse("import os\nos.remove('x')\nZAI_WIN_WEIGHTS = {'v1.0': {'HPI': 1.0}}\n")
    assert d._versioned_weights_from_ast(tree)["weights_by_version"] == {"v1.0": {"HPI": 1.0}}
