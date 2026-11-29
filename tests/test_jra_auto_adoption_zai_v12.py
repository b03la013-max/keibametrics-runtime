import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "runtime"))
sys.path.insert(0, str(REPO / "runtime/analysis"))

import jra_index_provenance_builder as B  # noqa: E402
import jra_auto_adoption_monitor as M  # noqa: E402


def test_v12_only_from_next_meeting_and_earlier_versions_untouched():
    assert B.zai_formula_version("KM-JRA-TKY-20261129-R12") == "v1.1"
    assert B.zai_formula_version("KM-JRA-TKY-20261114-R01") == "v1.0"
    assert B.zai_formula_version("KM-JRA-NKA-20261205-R01") == "v1.2"
    assert B.ZAI_WIN_WEIGHTS["v1.1"]["BVI"] == 0.15 and B.ZAI_WIN_WEIGHTS["v1.1"]["VMI"] == 0.05
    assert B.ZAI_PLACE_WEIGHTS["v1.2"] == B.ZAI_PLACE_WEIGHTS["v1.1"]
    # same index names, same left-to-right order (index internals unchanged)
    assert list(B.ZAI_WIN_WEIGHTS["v1.2"]) == list(B.ZAI_WIN_WEIGHTS["v1.1"])
    assert abs(sum(B.ZAI_WIN_WEIGHTS["v1.2"].values()) - 1) < 1e-5


def test_v12_matches_ledger_and_promotion_packet():
    led = json.loads((REPO / "profiles/KM_JRA_AUTO_ADOPTION_LEDGER.json").read_text())
    e = [x for x in led["entries"] if x["adoption_id"] == "ADOPT-20261129-ZAIW-01"][0]
    assert e["new_weights"] == B.ZAI_WIN_WEIGHTS["v1.2"]
    assert e["previous_weights"] == B.ZAI_WIN_WEIGHTS["v1.1"]
    assert e["effective_from_race_date"] == B.ZAI_V12_EFFECTIVE_DATE
    pk = json.loads((REPO / "runtime/jra_index_research/promotion_packets/CAND-ZAIW-833492fdec.json").read_text())
    assert pk["eligible"] is True and pk["worse_strata"] == []
    assert {k: round(v, 6) for k, v in pk["what_changes"]["weights"].items()} == B.ZAI_WIN_WEIGHTS["v1.2"]


def _fake(root, rid, vals, top3):
    (root / "runtime/final_artifacts").mkdir(parents=True, exist_ok=True)
    (root / "runtime/results").mkdir(parents=True, exist_ok=True)
    runners = {k: {"base_final_values": v} for k, v in vals.items()}
    (root / f"runtime/final_artifacts/{rid}.json").write_text(json.dumps(
        {"race_id": rid, "final_prediction_package": {"index_provenance_replay": {"runners": runners}}}))
    (root / f"runtime/results/{rid}.json").write_text(json.dumps({"official_result": {"top3": top3}}))


def test_monitor_flags_rollback_only_with_enough_races_and_clear_worsening(tmp_path):
    keys = list(B.ZAI_WIN_WEIGHTS["v1.1"])
    new_w = {k: (1.0 if k == "TRI" else 0.0) for k in keys}  # deliberately bad new version
    old_w = {k: (1.0 if k == "HPI" else 0.0) for k in keys}
    (tmp_path / "profiles").mkdir()
    (tmp_path / M.LEDGER).write_text(json.dumps({"entries": [{
        "adoption_id": "T1", "status": "ACTIVE", "effective_from_race_date": "20261205",
        "new_weights": new_w, "previous_weights": old_w}]}))
    def vals(n=8):
        # horse 1..3 strong on HPI, weak on TRI; the rest the opposite
        return {str(h): {k: (90.0 if (k == "HPI") == (h <= 3) else 10.0) for k in keys} for h in range(1, n + 1)}
    for i in range(1, 10):
        _fake(tmp_path, f"KM-JRA-TKY-20261205-R{i:02d}", vals(), ["1", "2", "3"])
    _fake(tmp_path, "KM-JRA-TKY-20261129-R01", vals(), ["1", "2", "3"])  # before effective date: ignored
    r = M.evaluate(tmp_path)["entries"][0]
    assert r["races"] == 9 and r["verdict"] == "MONITORING"
    for i in range(10, 13):
        for v in ("NKA", "HSN", "CKO"):
            _fake(tmp_path, f"KM-JRA-{v}-20261206-R{i:02d}", vals(), ["1", "2", "3"])
    for i in range(1, 13):
        _fake(tmp_path, f"KM-JRA-KYO-20261206-R{i:02d}", vals(), ["1", "2", "3"])
    r = M.evaluate(tmp_path)["entries"][0]
    assert r["races"] >= 30 and r["verdict"] == "ROLLBACK_DUE" and r["ci95"][0] > 0
    assert r["pfs_excl_top1_rule"].startswith("NOT_COMPUTABLE")
