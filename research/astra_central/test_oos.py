import json
import pytest
import lab as L
import bridge
import flow
from analysis import jra_krs_calibration as cal
import jra_static_owner_forward_oos as static_oos
import krs_oos_promotion_gate as gate
import oos_audit as audit
from formal_oos_policy import request_oos_policy


def test_replay_reader_is_not_certification(tmp_path, monkeypatch):
    monkeypatch.setattr(cal, "ROOT", tmp_path)
    final = dict(
        race_id=L.RACE,
        temporal_mode="REPLAY",
        acceptance_only=True,
        krs_prediction_utility=dict(summary=[{"horse_no": 1, "SSR-W": 1.0}]),
    )
    result = dict(race_id=L.RACE, official_result=dict(top3=[1, 2, 3]))
    for where, row in (("final_artifacts", final), ("results", result)):
        path = tmp_path / "runtime" / where / (L.RACE + ".json")
        path.parent.mkdir(parents=True)
        path.write_text(json.dumps(row))
    selected = [row for row in cal.races(since=cal.FIRST_ELIGIBLE) if cal.engine_ok(row)]
    assert len(selected) == 1
    assert {
        "ENGINE_NOT_CONFIRMED",
        "NOT_PRE_RACE",
        "OPT_OUT_OR_ACCEPTANCE",
        "RECEIPT_BINDING",
        "INCOMPLETE_ORDER_OR_SUMMARY",
    } <= set(audit.reasons(final, result))


def test_eligibility_optout_and_count():
    final = dict(
        krs_prediction_utility=dict(utility_revision="SYNTHETIC"),
        race_id=L.RACE,
        scheduled_post_at="2099-01-01T15:30:00+09:00",
        temporal_mode="FORMAL-PRE-RACE",
        final_receipt=dict(receipt=dict(timestamp=L.CUTOFF)),
    )
    review = dict(race_id=L.RACE, official_top3=[1, 2, 3])
    result = dict(race_id=L.RACE, oos_eligible=False)
    assert not request_oos_policy(result)["oos_allowed"]
    measurement = gate.build_oos_measurement(review, final, result)
    assert measurement["eligible"]
    assert "OPT_OUT_OR_ACCEPTANCE" in audit.reasons(final, result)
    assert gate.evaluate_r30([measurement] * 30)["eligible_races"] == 30
    assert gate.evaluate_r30(audit.unique_records([measurement] * 30))["status"] == "WAITING_R30"
    with pytest.raises(ValueError, match="CONFLICTING"):
        audit.unique_records([measurement, dict(measurement, eligible=False)])
    assert not gate.build_oos_measurement(review, final, dict(acceptance_only=True))["eligible"]


def test_scratched_declared_market_superset():
    b = flow.sample()
    b["records"]["AV"] = flow.f.ent([flow.f.av(3)])
    i, e, r = bridge.prepare(b)
    assert audit.active_market(e["artifact"]) == ["1", "2"]
    # A unit test of the independent Static filter. Never save or enroll this object.
    fake_intent = dict(i, acceptance_only=False, jra_source=dict(jra_meeting_key="0101010101"))
    with pytest.raises(ValueError, match="STATIC_OWNER_MARKET_BASELINE_INCOMPLETE"):
        static_oos.freeze(fake_intent, e, r, source_verified=True, created_at=L.FREEZE, root=L.ROOT)
    e["artifact"]["jra_official_race_card_detail"]["runners"][1]["popularity_rank"] = 3
    with pytest.raises(ValueError, match="MARKET_INCOMPLETE"):
        audit.active_market(e["artifact"])


def test_acceptance_never_static_oos():
    i, e, r = bridge.prepare(flow.sample())
    with pytest.raises(ValueError, match="REPLAY_OR_ACCEPTANCE_FORBIDDEN"):
        static_oos.freeze(i, e, r, source_verified=True, created_at=L.FREEZE, root=L.ROOT)
