"""Drive HQ3_JRA_CP073 (2026-12-29): malformed rows are held from the PR #907 displays (record-only)."""
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))
sys.path.insert(0, str(ROOT / "runtime/analysis"))
import jra_index_research as R  # noqa: E402


def _vals(lead="2"):
    v = {str(h): {i: 50.0 for i in R.BASE} for h in (1, 2, 3)}
    for i in R.BASE:
        v[lead][i] = 80.0
    return v


def _bad_variants():
    out = {}
    v = _vals(); v["01"] = v.pop("1"); out["alias"] = v
    v = _vals(); v["0"] = v.pop("1"); out["zero"] = v
    v = _vals(); v["19"] = v.pop("1"); out["max"] = v
    v = _vals(); v["١"] = v.pop("1"); out["script"] = v
    v = _vals(); v["1"][R.BASE[0]] = True; out["boolean"] = v
    v = _vals(); v["1"][R.BASE[0]] = None; out["null"] = v
    v = _vals(); v["1"][R.BASE[0]] = 150.0; out["range"] = v
    v = _vals(); v["1"][R.BASE[0]] = math.inf; out["infinite"] = v
    v = _vals(); v["1"][R.BASE[0]] = math.nan; out["nan"] = v
    v = _vals(); v["1"][R.BASE[0]] = "50"; out["string"] = v
    v = _vals(); del v["1"][R.BASE[0]]; out["missing_index"] = v
    return out


def test_all_malformed_variants_are_held_without_exception():
    for name, v in _bad_variants().items():
        out = R.top1_agreement_by_version([{"production": {"zai_version": "v1.1"}, "frozen_base_values": v}])
        assert out["eligible"] == 0 and out["held"] == {"incomplete_field": 1}, name
    wrong = {"production": {"zai_version": "v1.1"}, "frozen_base_values": _vals(), "field_size": 4}
    assert R.top1_agreement_by_version([wrong])["held"] == {"incomplete_field": 1}


def test_valid_rows_are_unchanged():
    out = R.top1_agreement_by_version([{"production": {"zai_version": "v1.2"}, "frozen_base_values": _vals(),
                                        "field_size": 3}])
    assert out["eligible"] == 1 and out["held"] == {}


def _row(v):
    return {"per_index": {}, "conditions": {}, "production": {"zai_version": "v1.1"},
            "base_missing_rate": {}, "frozen_base_values": v}


def test_analyze_legacy_share_uses_only_eligible_rows():
    rows = [_row(_vals()), _row(_bad_variants()["null"]), _row(_bad_variants()["string"])]
    out = R.analyze(rows)
    assert out["legacy_agreement_support"] == {"eligible": 1, "held": 2}
    assert all(x == 1.0 for x in out["correlation_with_zai"].values())
    out = R.analyze([_row(_vals())])
    assert "legacy_agreement_support" not in out


def test_review_decision_ignores_memos_and_invalid_dates():
    good = {"races": 155, "decision": "NOT_ADOPTED: x", "production_version_check": {"races": 134, "ready": False}}
    c = {"adoption_review_20261223": good,
         "adoption_review_note": {"decision": "ADOPTED"},
         "adoption_review_20261399": {"decision": "ADOPTED"},
         "adoption_review_2026122": {"decision": "ADOPTED"}}
    d = R.review_decision(c)
    assert d["review"] == "adoption_review_20261223" and d["decision"] == "NOT_ADOPTED"
    assert R.review_decision({"adoption_review_memo": {"decision": "ADOPTED"}}) is None


def test_broken_latest_review_is_held_not_guessed():
    good = {"decision": "NOT_ADOPTED: x"}
    for bad in ("text", {"decision": None}, {"decision": ": x"}, {"decision": "ADOPTED", "production_version_check": [1]}):
        d = R.review_decision({"adoption_review_20261201": good, "adoption_review_20261223": bad})
        assert d == {"review": "adoption_review_20261223", "decision": None, "display_hold": "invalid_review"}
