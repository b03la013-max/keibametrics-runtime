import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime/analysis"))
import jra_rev2_recompute as RC

ENV = {"receipt_sha256": "r", "artifact": {
    "race_id": "KM-JRA-TKY-20261206-R01", "prediction_cutoff": "2026-12-06T00:35:00+00:00",
    "source_freeze_at": "2026-12-06T00:34:00+00:00", "source_snapshot_sha256": "old",
    "jra_official_race_card_detail": {"runners": [
        {"horse_no": 1, "win_odds": 2.0, "popularity_rank": 1, "current_body_weight": 480, "current_body_weight_change": 0},
        {"horse_no": 2, "win_odds": 5.0, "popularity_rank": 2, "current_body_weight": 500, "current_body_weight_change": 2}]},
    "jra_official_market_observation": {"runners": [{"horse_no": 1, "win_odds": 2.0, "popularity_rank": 1},
                                                    {"horse_no": 2, "win_odds": 5.0, "popularity_rank": 2}]},
    "aki_external_observations": [
        {"observed_at": "2026-12-06T00:33:00+00:00", "win_odds": {"1": 2.0, "2": 5.0}, "going": "良", "evidence_refs": ["a"]},
        {"observed_at": "2026-12-06T00:34:16+00:00", "win_odds": {"1": 2.1, "2": 4.9}, "going": "良", "evidence_refs": ["b"]}],
    "jra_race_context": {"going": "良"}}}
OBS = {"status": "OBSERVED", "observed_at": "2026-12-06T01:20:00+00:00", "post": "2026-12-06T10:30:00+09:00",
       "snapshot_sha256": "s", "going": "稍重", "sha256": "o", "runners": [
           {"horse_no": 1, "win_odds": 3.0, "popularity_rank": 2, "current_body_weight": 480, "current_body_weight_change": 0, "status": "ACTIVE"},
           {"horse_no": 2, "win_odds": 2.5, "popularity_rank": 1, "current_body_weight": 508, "current_body_weight_change": 10, "status": "ACTIVE"}]}


def test_drift_bands():
    ch = {"1": {"win_odds": {"rev1": 2.0, "t10": 3.0}}, "2": {"current_body_weight": {"rev1": 500, "t10": 508}}}
    dr = RC.drift({"changes": ch})
    assert dr["odds_band"] == "30%+" and dr["max_body_weight_change_vs_rev1"] == 8 and dr["body_weight_band"] == "6kg+"
    assert RC.drift({"changes": {}})["odds_band"] == "<10%"


def _setup(tmp_path, monkeypatch, obs, final_ranking=("1", "2")):
    rid = "KM-JRA-TKY-20261206-R01"
    monkeypatch.setattr(RC, "OUT", tmp_path / "out")
    (tmp_path / "out/2026-12-06/obs").mkdir(parents=True)
    (tmp_path / f"out/2026-12-06/obs/{rid}.json").write_text(json.dumps(obs))
    final = {"sha256": "f", "final_prediction_package": {"ranking": list(final_ranking)},
             "final_ticket": {"no_bet": False, "total_investment": 1000}}
    files = {f"runtime/final_artifacts/{rid}.json": final,
             f"runtime/jra_formal_intents/{rid}-LIVE-R1.json": {"prediction_cutoff": "2026-12-06T00:35:00+00:00"}}
    for k, v in files.items():
        (tmp_path / k).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / k).write_text(json.dumps(v))
    monkeypatch.setattr(RC, "source_envelope", lambda r, root=None: copy.deepcopy(ENV))
    calls = []
    def fake(intent, env, final, frozen_at):
        calls.append(intent["prediction_cutoff"])
        r = ["1", "2"] if len(calls) == 1 else ["2", "1"]
        return {"ranking": r, "active_columns": {"W": [r[0]]}, "tickets": [{"bet_type": "EXACTA", "selection": r}], "investment": 1000}
    monkeypatch.setattr(RC, "static_and_tickets", fake)
    (tmp_path / f"out/2026-12-06/obs/{rid}.snap.json").write_text("{\"first\": {}}")
    monkeypatch.setattr(RC, "patch_source", lambda env, o, snaps: (env, "2026-12-06T01:20:01+00:00", {}))
    return rid, calls


def test_recompute_runs_parity_then_rev2_and_writes_once(tmp_path, monkeypatch):
    rid, calls = _setup(tmp_path, monkeypatch, OBS)
    assert RC.run("2026-12-06", root=tmp_path) == [{"race_id": rid, "status": "RECOMPUTED"}]
    rec = json.loads((tmp_path / f"out/2026-12-06/full/{rid}.json").read_text())
    assert calls == ["2026-12-06T00:35:00+00:00", "2026-12-06T01:20:01+00:00"]
    assert rec["parity"]["ranking_equal"] and rec["rev2"]["ranking"] == ["2", "1"] and rec["production_effect"] == "NONE"
    assert RC.run("2026-12-06", root=tmp_path) == []
    a = RC.audit("2026-12-06", root=tmp_path)
    assert a["summary"]["ranking_changed"] == 1 and a["races"][0]["w_in"] == ["2"] and a["races"][0]["w_out"] == ["1"]


def test_parity_failure_excludes_the_race(tmp_path, monkeypatch):
    rid, calls = _setup(tmp_path, monkeypatch, OBS, final_ranking=("2", "1"))
    assert RC.run("2026-12-06", root=tmp_path) == [{"race_id": rid, "status": "PARITY_FAILED"}]
    assert len(calls) == 1


def test_post_observation_and_withdrawal_are_not_recomputed(tmp_path, monkeypatch):
    late = dict(OBS, observed_at="2026-12-06T01:31:00+00:00")
    rid, calls = _setup(tmp_path, monkeypatch, late)
    assert RC.run("2026-12-06", root=tmp_path)[0]["status"] == "OBSERVATION_AFTER_POST_EXCLUDED" and not calls
    w = copy.deepcopy(OBS); w["runners"][1]["status"] = "出走取消"
    (tmp_path / f"out/2026-12-06/full/{rid}.json").unlink()
    (tmp_path / f"out/2026-12-06/obs/{rid}.json").write_text(json.dumps(w))
    assert RC.run("2026-12-06", root=tmp_path)[0]["status"] == "WITHDRAWAL_V1_ONLY" and not calls


def test_failed_observation_keeps_rev1(tmp_path, monkeypatch):
    rid, calls = _setup(tmp_path, monkeypatch, {"status": "FETCH_FAILED", "post": OBS["post"]})
    assert RC.run("2026-12-06", root=tmp_path)[0]["status"] == "NO_T10_OBSERVATION" and not calls


def test_settle_uses_the_replayed_ticket_set_total(monkeypatch):
    import jra_production_postresult as P
    seen = {}

    def fake_settle(f, official):
        seen["total"] = f["final_ticket"]["total_investment"]
        return {"total_investment": f["final_ticket"]["total_investment"], "total_payout": 0,
                "refund": 0, "profit_loss": -seen["total"], "pfs": 0.0}

    monkeypatch.setattr(P, "settle_final", fake_settle)
    final = {"final_ticket": {"tickets": [{"bet_type": "TRIO", "selection": ["1", "2", "3"], "stake": 100}],
                              "total_investment": 100}}
    rev2 = [{"bet_type": "TRIO", "selection": ["1", "2", "3"], "stake": 100},
            {"bet_type": "TRIO", "selection": ["1", "2", "4"], "stake": 200}]
    out = RC._settle(final, rev2, {})
    assert seen["total"] == 300 and out["total_investment"] == 300
    assert final["final_ticket"]["total_investment"] == 100  # Rev1 FINAL is never touched
