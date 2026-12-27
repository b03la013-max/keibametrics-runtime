"""BAN025 P0（Drive q-2255、2026-12-27）の接続：ltr_nar.pair_audit_reasons の重量・馬名・馬番の異常を記録（架空データのみ、比較・推論・昇格は不変）。"""

from pathlib import Path
import sys
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "runtime/banei_autopilot"))
import ltr_nar as m


def sample():
    rows = [dict(no=i, name=f"H{i}", load=700) for i in (1, 2, 3, 4, 5)]
    out = [dict(r, win_rank=r["no"], place_rank=r["no"]) for r in rows]
    return dict(rows=rows), dict(evaluation={"rows": out})


@pytest.mark.parametrize("where", ("input", "stored"))
@pytest.mark.parametrize(
    "val",
    [True, "700.5", 700.01, "700kg", "NaN", float("inf"), 0, -4, None, "", {}, []],
)
def test_invalid_weight_does_not_crash_audit(where, val):
    a, b = sample()
    (a["rows"] if where == "input" else b["evaluation"]["rows"])[0]["load"] = val
    assert "invalid_load" in m.pair_audit_reasons(a, b)


@pytest.mark.parametrize("val", ["700", "700.0", 700, 700.0])
def test_equivalent_integer_forms(val):
    a, b = sample()
    b["evaluation"]["rows"][0]["load"] = val
    assert m.pair_audit_reasons(a, b) == []


@pytest.mark.parametrize("val", [True, 1.0, 0, -2, "1", None])
def test_identity_not_python_equivalence(val):
    a, b = sample()
    b["evaluation"]["rows"][0]["no"] = val
    assert "invalid_no" in m.pair_audit_reasons(a, b)


@pytest.mark.parametrize("val", [None, 1, True, "", "  ", ["H1"]])
def test_identity_not_empty(val):
    a, b = sample()
    a["rows"][0]["name"] = val
    assert "missing_name" in m.pair_audit_reasons(a, b)


def test_same_name_two_numbers():
    a, b = sample()
    a["rows"][0]["name"] = b["evaluation"]["rows"][0]["name"] = "H2"
    assert "ambiguous_name" in m.pair_audit_reasons(a, b)


def test_real_weight_change_not_silent():
    a, b = sample()
    for r in b["evaluation"]["rows"]:
        r["load"] = 690
    assert m.pair_audit_reasons(a, b) == ["load_mismatch"]
