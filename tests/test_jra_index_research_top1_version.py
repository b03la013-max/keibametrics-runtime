"""Drive HQ3_JRA_CP071 (2026-12-29): record-only diagnostics, no decision change."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))
sys.path.insert(0, str(ROOT / "runtime/analysis"))
import jra_index_research as R  # noqa: E402


def _vals(lead):
    v = {str(h): {i: 50.0 for i in R.BASE} for h in (1, 2, 3)}
    for i in R.BASE:
        v[lead][i] = 80.0
    return v


def test_top1_by_version_counts_and_holds_unknown():
    rows = [{"production": {"zai_version": "v1.2"}, "frozen_base_values": _vals("2")},
            {"production": {"zai_version": "v9"}, "frozen_base_values": _vals("1")},
            {"production": {}, "frozen_base_values": {"1": {}}}]
    out = R.top1_agreement_by_version(rows)
    assert out["eligible"] == 1 and out["held"] == {"unknown_version": 2}
    assert out["at_time_versions"] == {"v1.2": 1}
    for c in out["counts"].values():
        assert c == {"reference_v11": 1, "at_time_version": 1, "replay_v12": 1}
    assert out["production_effect"] == "NONE"


def test_ties_break_by_lower_bib():
    v = {str(h): {i: 50.0 for i in R.BASE} for h in (1, 2)}
    out = R.top1_agreement_by_version([{"production": {"zai_version": "v1.1"}, "frozen_base_values": v}])
    assert all(c["reference_v11"] == 1 for c in out["counts"].values())
    assert out["leader_changed_vs_v11"] == {"v1.1": 0}


def test_review_decision_is_shown_without_rewriting_status():
    c = {"status": "PROMOTION_ELIGIBLE",
         "adoption_review_20261223": {"races": 155, "decision": "NOT_ADOPTED: reason",
                                      "production_version_check": {"races": 134, "ci95": [-0.022, 0.017],
                                                                   "ready": False}}}
    d = R.review_decision(c)
    assert d["decision"] == "NOT_ADOPTED" and d["production_recheck_races"] == 134
    assert d["production_recheck_ready"] is False and c["status"] == "PROMOTION_ELIGIBLE"
    assert R.review_decision({"status": "SHADOW"}) is None
