import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))
sys.path.insert(0, str(ROOT / "runtime/analysis"))
import jra_zaiw_rebase_v12 as z  # noqa: E402

SRC = ROOT / "runtime/final_artifacts/KM-JRA-CHK-20261206-R05.json"
OLD = ROOT / "runtime/final_artifacts/KM-JRA-KYO-20261122-R01.json"


def _setup(tmp, src=SRC, date=None):
    reg = tmp / "runtime/jra_index_research/candidate_registry.json"
    reg.parent.mkdir(parents=True, exist_ok=True)
    reg.write_text((ROOT / "runtime/jra_index_research/candidate_registry.json").read_text())
    d = json.loads(src.read_text())
    if date:
        old = d["race_id"].split("-")[3]
        d["race_id"] = d["race_id"].replace(old, date)
    p = tmp / "runtime/final_artifacts" / (d["race_id"] + ".json")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(d))
    return p, d


def test_primary_race_is_v12_and_immutable(tmp_path):
    p, _ = _setup(tmp_path)
    a = z.freeze_one(p, tmp_path)
    assert a["era"] == "PRIMARY_V12_PRODUCTION"
    assert a["production_formula_check"] == "PRODUCTION_IS_V1_2"
    assert set(a["challenger_ranking"]) == set(a["champion_v1_2_ranking"])
    assert a["computed_after_result"] is False  # no result in tmp root
    b = z.freeze_one(p, tmp_path)
    assert a["sha256"] == b["sha256"] and a["frozen_at"] == b["frozen_at"]


def test_v11_era_is_reference_only(tmp_path):
    p, _ = _setup(tmp_path, OLD)
    a = z.freeze_one(p, tmp_path)
    assert a["era"] == "REFERENCE_V11_ERA"


def test_candidate_registered_after_freeze_is_skipped(tmp_path):
    p, d = _setup(tmp_path)
    d["final_freeze_timestamp"] = "2026-11-01T00:00:00+00:00"
    p.write_text(json.dumps(d))
    assert z.freeze_one(p, tmp_path) is None


def test_judge_applies_registered_conditions_unchanged():
    def row(c, k, s="芝"):
        return {"surface": s, "challenger": z._metrics(c, ["1", "2", "3"]),
                "champion_v1_2": z._metrics(k, ["1", "2", "3"])}
    better = [row(["1", "2", "3", "4"], ["4", "1", "2", "3"]) for _ in range(100)]
    assert z.judge(better)["verdict"] == "PROMOTION_ELIGIBLE_VS_V1_2"
    assert z.judge(better[:99])["verdict"] == "CONTINUE"  # 100R 未満は採用候補にしない
    worse = [row(k, c) for c, k in [(["1", "2", "3", "4"], ["4", "1", "2", "3"])] * 30]
    assert z.judge(worse)["verdict"] == "REJECTED_DEGRADATION"
    assert z.judge([])["verdict"] == "NO_DATA"
