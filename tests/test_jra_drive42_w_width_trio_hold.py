"""DRIVE42 recorded challenger (Drive 精読 2026-12-20, n394). NON-PRODUCTION only."""
import copy, datetime as dt, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

ARMS = list(rc.DRIVE42_ARMS)
RID = "KM-JRA-TST-20261226-R01"


def _t(kind, sel, tier="CORE"):
    return {"bet_type": kind, "selection": sel, "stake": 100, "mec_tier": tier}


OLD = [_t("EXACTA", [1, 4]), _t("TRIFECTA", [1, 4, 3]), _t("TRIFECTA", [1, 4, 5]),
       _t("TRIO", [1, 4, 5], "PROTECTION"), _t("TRIO", [1, 3, 4])]
PROD = [_t("EXACTA", [1, 4]), _t("TRIFECTA", [1, 4, 3]), _t("TRIFECTA", [1, 4, 5]), _t("EXACTA", [2, 4]), _t("EXACTA", [2, 5])]


def _final(prod=PROD, old=OLD, status="APPLIED"):
    return {"race_id": RID, "static_prediction": {"ranking": ["1", "2", "3", "4", "5", "6"]},
            "final_ticket": {"tickets": copy.deepcopy(prod)},
            "final_prediction_package": {"w_width_adoption": {"status": status, "added_head": "2", "baseline_tickets": old}}}


def _sel(tk):
    return [(t["bet_type"], t["selection"]) for t in tk]


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261226_DRIVE42.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True and p["first_eligible_card"] == "2026-12-26"
    assert [a["id"] for a in p["arms"]] == ARMS and p["arms"][0]["rollback_if"]


def test_restores_old_trios_and_keeps_the_added_head():
    f = _final()
    k, c = rc.drive42_tickets(f), rc.drive42_tickets(f, control=True)
    # CORE trio first; the last two tickets not headed by the added runner leave
    assert _sel(k) == [("EXACTA", [1, 4]), ("TRIO", [1, 3, 4]), ("TRIO", [1, 4, 5]), ("EXACTA", [2, 4]), ("EXACTA", [2, 5])]
    assert _sel(c) == [("EXACTA", [1, 4]), ("TRIO", [1, 2, 3]), ("TRIO", [1, 2, 4]), ("EXACTA", [2, 4]), ("EXACTA", [2, 5])]
    assert sum(t["stake"] for t in k) == sum(t["stake"] for t in c) == 500


def test_removal_is_limited_to_what_can_leave():
    f = _final(prod=[_t("EXACTA", [1, 4]), _t("EXACTA", [2, 4]), _t("TRIO", [1, 2, 4])])
    p = rc.drive42_plan(f)
    assert p["remove"] == [0] and len(p["restore"]) == len(p["control"]) == 1


def test_no_fire_cases():
    assert rc.drive42_plan(_final(status="NOT_APPLICABLE_W_NOT_SINGLE_HEAD")) is None
    assert rc.drive42_plan(_final(prod=OLD)) is None  # nothing was lost
    assert rc.drive42_plan(_final(prod=[_t("EXACTA", [2, 4]), _t("TRIO", [1, 2, 4])])) is None  # nothing may leave
    f = _final(); f.pop("final_prediction_package")
    assert rc.drive42_plan(f) is None


def test_arms_fire_together_and_production_final_untouched():
    g = _final(); before = copy.deepcopy(g)
    for arm in ARMS:
        f = copy.deepcopy(g)
        assert rc.CANDIDATES[arm](f) and len(f["_replace_tickets"]) == 5
        rc.drive42_tickets(g, control=arm != ARMS[0])
    assert g == before


def test_forward_uses_the_same_checks_as_drive41(tmp_path, monkeypatch):
    monkeypatch.setattr(rc, "_settle", lambda f, o: (100 * len(f["final_ticket"]["tickets"]), 0))
    f = {**_final(), "sha256": "s", "final_receipt_sha256": "r", "scheduled_post_at": "2026-12-26T10:00:00+09:00"}
    res = {"race_id": RID, "result_lane": "PRODUCTION", "settlement": {"status": "SETTLED"},
           "frozen_prediction_ref": {"immutable_final_sha256": "s", "final_receipt_sha256": "r"},
           "official_result": {"status": "OFFICIAL", "finish_order": ["1", "4", "3"], "captured_at": "2026-12-26T01:30:00+00:00"}}
    pre = {"race_id": RID, "final_sha256": "s", "frozen_at": "2026-12-26T00:50:00+00:00",
           "scheduled_post_at": "2026-12-26T01:00:00+00:00", "code_sha256": "c",
           "arms": {a: {"tickets": rc.drive42_tickets(f, control=a != ARMS[0])} for a in ARMS}}

    def run(pre):
        for rel, body in ((f"runtime/final_artifacts/{RID}.json", f), (f"runtime/results/{RID}.json", res),
                          (f"{rc.FWD}/{RID}/pre_result.json", pre)):
            p = tmp_path / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(json.dumps(body))
        return rc.evaluate_drive42_forward(tmp_path, lambda p: dt.datetime.fromisoformat("2026-12-26T00:55:00+00:00"))
    out = run(pre)
    assert out["summary"]["comparable_races"] == 1 and set(ARMS) <= set(out["summary"])
    assert out["first_eligible"] == "20261226" and out["race_gate"].startswith("60") and out["code_sha256_races"] == {"c": 1}
    assert out["equal_effective_investment"]["races"] == 1
    # a different post time is held, the same instant in another offset (above) is not
    late = {**pre, "scheduled_post_at": "2026-12-26T09:50:00+09:00"}
    assert run(late)["excluded"] == [{"race_id": RID, "reason": "POST_TIME_MISMATCH"}]
    assert run({**pre, "scheduled_post_at": None})["excluded"][0]["reason"] == "FROZEN_POST_TIME_UNKNOWN"
    # refunds that leave unequal effective investments stay in the main count and leave the supplementary one
    monkeypatch.setattr(rc, "_settle", lambda f, o: (100 * sum(t["bet_type"] != "TRIO" for t in f["final_ticket"]["tickets"]), 0))
    uneven = run(pre)
    assert uneven["summary"]["comparable_races"] == 1 and uneven["equal_effective_investment"]["races"] == 0
    pre["arms"][ARMS[0]]["tickets"][0]["stake"] = 200
    assert run(pre)["excluded"] == [{"race_id": RID, "reason": "TICKETS_NOT_REPRODUCED"}]


def test_post_on_another_jst_day_than_the_race_id_is_held():
    f = {**_final(), "sha256": "s"}
    pre = {"race_id": RID, "final_sha256": "s",
           "arms": {a: {"tickets": rc.drive42_tickets(f, control=a != ARMS[0])} for a in ARMS}}
    saved = dt.datetime.fromisoformat("2026-12-26T00:55:00+00:00")
    def reason(post, saved_at=None):
        frozen = (dt.datetime.fromisoformat(post) - dt.timedelta(minutes=7)).isoformat()
        g = {**f, "scheduled_post_at": post}
        s = saved_at or dt.datetime.fromisoformat(post) - dt.timedelta(minutes=5)
        return rc.drive41_forward_exclusion({**pre, "scheduled_post_at": post, "frozen_at": frozen}, g, None, s,
                                            rc.DRIVE42_ARMS, rc.drive42_tickets, rc.DRIVE42_FIRST_ELIGIBLE)
    assert reason("2026-12-25T10:00:00+09:00") == "RACE_DATE_MISMATCH"
    assert reason("2026-12-27T10:00:00+09:00") == "RACE_DATE_MISMATCH"
    # same JST day kept, even when the UTC date is the day before
    for ok in ("2026-12-26T10:00:00+09:00", "2026-12-26T00:30:00+09:00", "2026-12-25T15:30:00+00:00"):
        assert reason(ok) is None
