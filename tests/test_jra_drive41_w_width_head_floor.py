"""DRIVE41 recorded challenger (Drive 精読 2026-12-19, n376 H-WWIDTH-HEAD). NON-PRODUCTION only."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

ARMS = list(rc.DRIVE41_ARMS)


def _t(kind, sel, tier="CORE"):
    return {"bet_type": kind, "selection": sel, "stake": 100, "mec_tier": tier}


def _final(tickets=None, status="APPLIED", ranking=("1", "2", "3", "4", "5")):
    rows = [(1, "W", "CORE"), (2, "W", "PROTECTED"), (3, "W", "EXCLUDED"), (1, "P2", "CORE"), (4, "P2", "CORE"),
            (5, "P2", "PROTECTED"), (3, "P3", "CORE")]
    if tickets is None:
        tickets = [_t("EXACTA", [1, 4]), _t("TRIO", [1, 2, 4], "PROTECTION"), _t("TRIFECTA", [1, 4, 3])]
    mec = tickets + [_t("EXACTA", [2, 5], "PROTECTION"), _t("EXACTA", [2, 4], "PROTECTION")]
    return {"race_id": "KM-JRA-TST-20261226-R01",
            "role_registry": [{"runner_id": str(r), "column": c, "status": s} for r, c, s in rows],
            "static_prediction": {"ranking": list(ranking)}, "final_ticket": {"tickets": tickets},
            "minimum_efficient_coverage": {"tickets": mec},
            "final_prediction_package": {"w_width_adoption": {"status": status, "added_head": "2"}}}


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261226_DRIVE41.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert [a["id"] for a in p["arms"]] == ARMS
    assert p["first_eligible_card"] == "2026-12-26"
    assert p["arms"][0]["rollback_if"] and all(a["promote_if"] and a["reject_if"] for a in p["arms"])


def test_replaces_last_ticket_in_cut_back_order_at_same_cost():
    f = _final()
    k, c = rc.drive41_tickets(f), rc.drive41_tickets(f, control=True)
    # the PROTECTION trio goes before any CORE ticket even though it is not last in the list
    assert [str(x) for x in k[1]["selection"]] == ["2", "4"] and [str(x) for x in c[1]["selection"]] == ["3", "4"]
    for new in (k, c):
        assert new[0] == f["final_ticket"]["tickets"][0] and new[2] == f["final_ticket"]["tickets"][2]
        assert len(new) == 3 and sum(t["stake"] for t in new) == 300


def test_second_follows_mec_exclusions():
    f = _final()
    f["minimum_efficient_coverage"]["tickets"] = [_t("EXACTA", [2, 5], "PROTECTION")]
    assert rc.drive41_plan(f)["second"] == "5"
    f["minimum_efficient_coverage"]["tickets"] = []
    assert rc.drive41_plan(f) is None


def test_no_fire_cases():
    assert rc.drive41_plan(_final(status="NOT_APPLICABLE_W_NOT_SINGLE_HEAD")) is None
    assert rc.drive41_plan(_final([_t("EXACTA", [1, 4]), _t("TRIFECTA", [2, 1, 4])])) is None  # head already bought
    assert rc.drive41_plan(_final([_t("EXACTA", [1, 4])])) is None
    assert rc.drive41_plan(_final([_t("EXACTA", [1, 4]), _t("EXACTA", [3, 4])])) is None  # control would duplicate
    f = _final(); f.pop("final_prediction_package")
    assert rc.drive41_plan(f) is None


def test_control_second_moves_on_when_it_is_the_control_head():
    p = rc.drive41_plan(_final(ranking=("1", "2", "4", "5", "3")))
    assert (p["second"], p["control_head"], p["control_second"]) == ("4", "4", "1")


def test_arms_fire_together_and_production_final_untouched():
    g = _final(); before = copy.deepcopy(g)
    for arm in ARMS:
        f = copy.deepcopy(g)
        assert rc.CANDIDATES[arm](f) and len(f["_replace_tickets"]) == 3
        rc.drive41_tickets(g, control=arm != ARMS[0])
    assert g == before
