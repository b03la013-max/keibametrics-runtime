"""JRA independent statistical model shadow (record only): temporal guards and write-once freeze."""
import copy
import datetime as dt
import json
import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime/analysis"))
sys.path.insert(0, str(ROOT / "runtime"))
import jra_stat_model_shadow as S  # noqa: E402

RID = "KM-JRA-TKY-20261130-R12"
JST = dt.timezone(dt.timedelta(hours=9))
REG = ROOT / "runtime/jra_stat_model_shadow/models" / f"{S.REGISTERED_VERSION}.json"


def _model():
    m = json.loads(REG.read_text())
    assert m["sha256"] == S._sha({k: v for k, v in m.items() if k != "sha256"})
    return m


def _as_model_for(m, train_last, created_at="2026-11-01T00:00:00+09:00"):
    m = copy.deepcopy(m)
    m.pop("sha256")
    m.update(train_last_date=train_last, created_at=created_at, version="SM-JRA-" + train_last)
    m["sha256"] = S._sha(m)
    return m


def _root(tmp_path, with_result=True, garbage_result=False):
    for rel in (f"runtime/final_artifacts/{RID}.json", f"runtime/requests/{RID}-LIVE-R1-FORMAL.json"):
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / rel, tmp_path / rel)
    if with_result:
        rp = tmp_path / f"runtime/results/{RID}.json"
        rp.parent.mkdir(parents=True, exist_ok=True)
        if garbage_result:
            rp.write_text(json.dumps({"official_result": {"finish_order": [18, 17, 16], "top3": [18, 17, 16]}}))
        else:
            shutil.copy(ROOT / f"runtime/results/{RID}.json", rp)
    return tmp_path


def test_registered_model_is_fixed_and_named_in_prereg():
    m = _model()
    pre = json.loads((ROOT / S.PREREG).read_text())
    assert pre["registered_models"][S.REGISTERED_VERSION]["sha256"] == m["sha256"]
    assert m["train_last_date"] == "20261130" and pre["first_eligible_race_date"] == "2026-12-05"
    assert set(m["features"]).isdisjoint({"VMI", "ZAI_WIN", "ZAI_PLACE", "DCR"})


def test_post_race_values_never_enter_the_prediction(tmp_path):
    m = _model()
    final = json.loads((ROOT / f"runtime/final_artifacts/{RID}.json").read_text())
    now = dt.datetime(2026, 11, 30, 15, 30, tzinfo=JST)
    models = {"REGISTERED": _as_model_for(m, "20261123")}
    a = S.build(final, models, now, _root(tmp_path / "a", with_result=True))
    b = S.build(final, models, now, _root(tmp_path / "b", with_result=False))
    c = S.build(final, models, now, _root(tmp_path / "c", with_result=True, garbage_result=True))
    assert a["status"] == "FROZEN" and a["sha256"] == b["sha256"] == c["sha256"]


def test_market_after_cutoff_is_not_used(tmp_path):
    root = _root(tmp_path)
    rq = root / f"runtime/requests/{RID}-LIVE-R1-FORMAL.json"
    d = json.loads(rq.read_text())
    d["source_snapshot"]["jra_official_market_observation"]["captured_at"] = "2026-11-30T07:30:00+00:00"
    rq.write_text(json.dumps(d))
    final = json.loads((root / f"runtime/final_artifacts/{RID}.json").read_text())
    race = S.load_prerace(final, root)
    assert race["market"] is None and race["market_status"] == "MARKET_NOT_PASS_OR_AFTER_CUTOFF"


def test_model_used_only_for_races_after_its_training_last_day():
    m = _model()
    assert not S.model_usable(m, "20261130")
    assert not S.model_usable(m, "20261129")
    assert S.model_usable(m, "20261205")
    # a version that did not yet exist at freeze time is not usable
    assert not S.model_usable(m, "20261205", now=dt.datetime(2026, 12, 1, tzinfo=JST))
    bad = copy.deepcopy(m); bad["A"]["coef"][0] += 1.0
    assert not S.model_usable(bad, "20261205")


def test_training_refuses_races_after_train_last():
    with pytest.raises(ValueError, match="TRAIN_RACE_AFTER_TRAIN_LAST"):
        S.fit_version([{"date": "20261205", "race_id": "x", "final_sha256": "y"}], "20261130", "v", "t")


def test_freeze_is_write_once_and_only_before_post(tmp_path, monkeypatch):
    root = _root(tmp_path, with_result=False)
    md = root / "runtime/jra_stat_model_shadow/models"
    md.mkdir(parents=True)
    m = _as_model_for(_model(), "20261123")
    m.pop("sha256"); m["version"] = S.REGISTERED_VERSION; m["sha256"] = S._sha(m)
    (md / f"{S.REGISTERED_VERSION}.json").write_text(json.dumps(m))
    late = S.freeze("2026-11-30", dt.datetime(2026, 11, 30, 15, 59, 30, tzinfo=JST), root)
    assert late == []  # inside the last minute: never frozen
    first = S.freeze("2026-11-30", dt.datetime(2026, 11, 30, 15, 30, tzinfo=JST), root)
    assert first == [{"race_id": RID, "status": "FROZEN"}]
    p = root / "runtime/jra_stat_model_shadow/2026-11-30" / f"{RID}.json"
    before = p.read_bytes()
    again = S.freeze("2026-11-30", dt.datetime(2026, 11, 30, 15, 40, tzinfo=JST), root)
    assert again == [] and p.read_bytes() == before
    rec = json.loads(before)
    v = rec["versions"]["REGISTERED"]
    for arm in v["arms"].values():
        assert arm["status"] == "BUILT" and arm["investment"] == rec["budget"]
        assert {t["bet_type"] for t in arm["tickets"]} <= {"EXACTA", "TRIO", "TRIFECTA"}
    assert rec["production_effect"] == "NONE" and rec["record_only"] is True


def test_harville_probabilities_are_consistent():
    p = {"1": 0.5, "2": 0.3, "3": 0.15, "4": 0.05}
    for lam in (1.0, 0.8):
        o = S.order_probs(p, lam, lam)
        assert abs(sum(o["trifecta"].values()) - 1) < 1e-9
        assert abs(sum(o["Ptop3"].values()) - 3) < 1e-9
        assert abs(sum(o["Ptop2"].values()) - 2) < 1e-9
