"""DRIVE41・42 の母体（W幅 v1.0）が 2026-12-27 から戻されたことの記録（中央版 Drive 精読タスク、2026-12-26）。記録のみ。"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load(name):
    return json.loads((ROOT / "profiles" / name).read_text())


import pytest


@pytest.mark.parametrize("name", ["KM_JRA_FORWARD_OOS_PREREG_20261226_DRIVE41.json", "KM_JRA_FORWARD_OOS_PREREG_20261226_DRIVE42.json"])
def test_drive41_42_base_status_matches_w_width_profile(name):
    d = _load(name)
    base = _load("KM_JRA_W_WIDTH_ADOPTION_20261207.json")
    st = d["base_rule_status"]
    assert st["base_profile"] == "profiles/KM_JRA_W_WIDTH_ADOPTION_20261207.json"
    assert st["base_status"] == base["status"] == "ROLLED_BACK"
    assert st["base_effective_until"] == base["effective_until"]
    assert st["status"] == "DORMANT_BASE_ROLLED_BACK"
    assert "NOT_EVALUABLE" in st["close_rule"]


def test_drive41_rules_unchanged_by_status_note():
    d41 = _load("KM_JRA_FORWARD_OOS_PREREG_20261226_DRIVE41.json")
    assert d41["first_eligible_card"] == "2026-12-26"
    assert [a["id"] for a in d41["arms"]] == ["W_WIDTH_HEAD_FLOOR1", "W_WIDTH_HEAD_FLOOR1_STATIC_NEXT_CONTROL"]
    assert "APPLIED" in d41["scope"]["note"]


def test_drive42_plan_does_not_fire_when_w_width_not_applied():
    from runtime.analysis import jra_role_candidate_replay as rc
    f = {"w_width_adoption": {"status": "ROLLED_BACK", "added_head": "5", "baseline_tickets": []}, "final_ticket": {"tickets": []}}
    assert rc.drive42_plan(f) is None
