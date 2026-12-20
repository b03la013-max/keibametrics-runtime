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


# ---- evaluation: separate counts, ex-max definitions, forward eligibility (PR #789 review) ----
RID = "KM-JRA-TST-20261226-R0%d"


def _write(root, rel, body):
    p = root / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(json.dumps(body)); return p


def _fake_settle(f, official):
    if official.get("bad"):
        raise ValueError("OFFICIAL_PAYOUT_INVALID")
    tk = f["final_ticket"]["tickets"]
    hit = any([str(x) for x in t["selection"]] == official["finish_order"][:2] for t in tk)
    return 100 * len(tk), 1000 if hit else 0


def _result(i, official):
    return {"race_id": RID % i, "result_lane": "PRODUCTION", "settlement": {"status": "SETTLED"},
            "frozen_prediction_ref": {"immutable_final_sha256": "s%d" % i, "final_receipt_sha256": "r%d" % i},
            "official_result": {"status": "OFFICIAL", **official}}


def _race(root, i, result=None, status="APPLIED"):
    f = _final(status=status); f["race_id"] = RID % i; f["sha256"] = "s%d" % i; f["final_receipt_sha256"] = "r%d" % i
    f["scheduled_post_at"] = "2026-12-26T10:00:00+09:00"
    _write(root, f"runtime/final_artifacts/{RID % i}.json", f)
    if result is not None:
        _write(root, f"runtime/results/{RID % i}.json", _result(i, result))
    return f


OK = {"finish_order": ["2", "4", "3"], "captured_at": "2026-12-26T01:30:00+00:00"}


def test_review_counts_are_fixed_before_results(tmp_path, monkeypatch):
    monkeypatch.setattr(rc, "_settle", _fake_settle)
    _race(tmp_path, 1, OK); _race(tmp_path, 2); _race(tmp_path, 3, {**OK, "bad": True})
    _race(tmp_path, 4, OK, status="NOT_APPLICABLE_W_NOT_SINGLE_HEAD")
    s = rc.drive41_review(["20261226"], root=tmp_path)["summary"]
    assert [s[k] for k in ("width_applied_races", "both_arms_fired_races", "result_missing_races",
                           "unsettleable_races", "comparable_races")] == [3, 3, 1, 1, 1]
    assert s["W_WIDTH_HEAD_FLOOR1"]["payout"] == 1000 and s["baseline"]["payout"] == 0


def test_ex_max_definitions_and_tie():
    def r(rid, inv, pay):
        x = {"investment": inv, "payout": pay}
        return {"race_id": rid, "baseline": x, **{a: x for a in ARMS}, "added_head_won": False, "control_head_won": False}
    a = rc._d41_agg([r("b", 1000, 900), r("a", 200, 900), r("c", 800, 400)])["baseline"]
    assert (a["pfs_ex_max"], a["pfs_ex_max_race"]) == (65.0, 72.2)  # tie: only the 200-yen race is removed


def test_forward_counts_only_verified_races(tmp_path, monkeypatch):
    import datetime as dt
    monkeypatch.setattr(rc, "_settle", _fake_settle)
    early, saved = "2026-12-26T00:50:00+00:00", {}
    def pre(i, **kw):
        f = _race(tmp_path, i, kw.pop("result", OK))
        body = {"race_id": RID % i, "final_sha256": f["sha256"], "scheduled_post_at": "2026-12-26T10:00:00+09:00", "frozen_at": early,
                "arms": {a: {"tickets": rc.drive41_tickets(f, control=a != ARMS[0])} for a in ARMS}}
        at = kw.pop("saved", "2026-12-26T00:55:00+00:00"); body.update(kw)
        p = _write(tmp_path, f"{rc.FWD}/{RID % i}/pre_result.json", body)
        saved[p] = dt.datetime.fromisoformat(at) if at else None
    pre(1); pre(2, saved="2026-12-26T10:00:01+09:00"); pre(3, saved=None); pre(4, final_sha256="other")
    pre(5, frozen_at="2026-12-26T09:50:00"); pre(6, result=None)
    # text order would call this one late (10:55 > 01:30) although it is 00:55 UTC
    pre(7, frozen_at="2026-12-26T10:55:00+10:00")
    pre(8, arms={ARMS[0]: {"tickets": [_t("EXACTA", [2, 4])]}, ARMS[1]: None})
    out = rc.evaluate_drive41_forward(root=tmp_path, saved_at=saved.get)
    s = out["summary"]
    assert [s[k] for k in ("both_arms_fired_races", "verified_races", "result_missing_races", "comparable_races")] == [7, 3, 1, 2]
    assert {x["race_id"][-1]: x["reason"] for x in out["excluded"]} == {
        "2": "SAVED_NOT_BEFORE_POST", "3": "SAVED_AT_UNKNOWN", "4": "FINAL_NOT_IDENTICAL", "5": "TIME_UNKNOWN"}


def test_forward_excludes_cards_before_the_first_eligible_day():
    f = {**_final(), "sha256": "s", "scheduled_post_at": "2026-12-20T10:00:00+09:00"}
    pre = {"race_id": "KM-JRA-TST-20261220-R01", "final_sha256": "s", "scheduled_post_at": "2026-12-26T10:00:00+09:00", "frozen_at": "2026-12-20T00:00:00+00:00"}
    assert rc.drive41_forward_exclusion(pre, f, None, None) == "BEFORE_FIRST_ELIGIBLE_CARD"


def test_forward_rejects_copies_swapped_arms_and_broken_time_order(tmp_path, monkeypatch):
    import datetime as dt
    monkeypatch.setattr(rc, "_settle", _fake_settle)
    saved = lambda p: dt.datetime.fromisoformat("2026-12-26T00:55:00+00:00")
    def body(f, i, **kw):
        k, c = rc.drive41_tickets(f), rc.drive41_tickets(f, control=True)
        return {"race_id": RID % i, "final_sha256": f["sha256"], "scheduled_post_at": "2026-12-26T10:00:00+09:00", "frozen_at": "2026-12-26T00:50:00+00:00",
                "arms": {ARMS[0]: {"tickets": k}, ARMS[1]: {"tickets": c}}, **kw}
    def put(i, b):
        _write(tmp_path, f"{rc.FWD}/{RID % i}/pre_result.json", b)
    b1 = body(_race(tmp_path, 1, OK), 1)
    put(1, b1); _race(tmp_path, 2, OK); put(2, b1)  # copy of race 1 under race 2
    b3 = body(_race(tmp_path, 3, OK), 3); b3["arms"] = {ARMS[0]: b3["arms"][ARMS[1]], ARMS[1]: b3["arms"][ARMS[0]]}; put(3, b3)
    b4 = body(_race(tmp_path, 4, OK), 4); b4["arms"][ARMS[0]]["tickets"][1]["stake"] = 200; put(4, b4)
    put(5, body(_race(tmp_path, 5, OK), 5, frozen_at="2026-12-26T00:55:01+00:00"))
    put(6, body(_race(tmp_path, 6, {**OK, "captured_at": "2026-12-26T00:59:59+00:00"}), 6))
    put(7, body(_race(tmp_path, 7, OK), 7, frozen_at="2026-12-26T00:55:00.900000+00:00"))  # same second as the commit
    out = rc.evaluate_drive41_forward(root=tmp_path, saved_at=saved)
    assert out["summary"]["comparable_races"] == 2 and [x["race_id"][-1] for x in out["rows"]] == ["1", "7"]
    assert {x["race_id"][-1]: x["reason"] for x in out["excluded"]} == {
        "2": "RACE_ID_MISMATCH", "3": "TICKETS_NOT_REPRODUCED", "4": "TICKETS_NOT_REPRODUCED",
        "5": "SAVED_BEFORE_FROZEN", "6": "RESULT_BEFORE_POST"}


def test_git_saved_at_reads_a_committed_file_and_rejects_unknown():
    assert rc._d41_git_saved_at(rc.ROOT / "profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE40.json").tzinfo
    assert rc._d41_git_saved_at(rc.ROOT / "no/such/file.json") is None


def test_forward_uses_only_results_bound_to_the_race_and_final(tmp_path, monkeypatch):
    import datetime as dt
    monkeypatch.setattr(rc, "_settle", _fake_settle)
    good = _result(1, OK)
    broken = [_result(2, OK), {**good, "result_lane": "SHADOW"}, {**good, "settlement": {"status": "PENDING"}},
              {**good, "official_result": {**good["official_result"], "status": "PROVISIONAL"}},
              {**good, "frozen_prediction_ref": {**good["frozen_prediction_ref"], "final_receipt_sha256": "x"}},
              {**good, "frozen_prediction_ref": {**good["frozen_prediction_ref"], "immutable_final_sha256": "x"}},
              {"official_result": good["official_result"]}]
    f = _race(tmp_path, 1, OK)
    _write(tmp_path, f"{rc.FWD}/{RID % 1}/pre_result.json",
           {"race_id": RID % 1, "final_sha256": "s1", "scheduled_post_at": "2026-12-26T10:00:00+09:00", "frozen_at": "2026-12-26T00:50:00+00:00",
            "arms": {a: {"tickets": rc.drive41_tickets(f, control=a != ARMS[0])} for a in ARMS}})
    run = lambda: rc.evaluate_drive41_forward(
        root=tmp_path, saved_at=lambda p: dt.datetime.fromisoformat("2026-12-26T00:55:00+00:00"))["summary"]
    keys = ("verified_races", "result_missing_races", "result_unbound_races", "comparable_races")
    for bad in broken:
        _write(tmp_path, f"runtime/results/{RID % 1}.json", bad)
        assert [run()[k] for k in keys] == [1, 0, 1, 0]
    _write(tmp_path, f"runtime/results/{RID % 1}.json", good)
    assert [run()[k] for k in keys] == [1, 0, 0, 1]


def test_git_saved_at_requires_the_same_bytes_in_head(tmp_path, monkeypatch):
    import subprocess
    git = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false",
                                     *a], cwd=tmp_path, check=True, capture_output=True)
    monkeypatch.setattr(rc, "ROOT", tmp_path)
    p = tmp_path / "a.json"
    git("init"); p.write_text("1"); git("add", "a.json"); git("commit", "-m", "a")
    assert rc._d41_git_saved_at(p) is not None
    p.write_text("2"); assert rc._d41_git_saved_at(p) is None
    git("rm", "-f", "a.json"); git("commit", "-m", "d"); p.write_text("1")
    assert rc._d41_git_saved_at(p) is None  # untracked file at a path whose last commit is a deletion
