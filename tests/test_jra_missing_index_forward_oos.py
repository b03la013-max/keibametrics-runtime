import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))
sys.path.insert(0, str(ROOT / "runtime/analysis"))

import jra_missing_index_forward_oos as M  # noqa: E402
from jra_index_provenance_builder import zai_formula_version, zai_place_value, zai_win_value  # noqa: E402

BASE = ["HPI", "SSI", "CFI", "RFI", "JTI", "CSI", "TRI", "BWI", "GCI", "PRI", "KGI", "BVI", "VMI"]
RID = "KM-JRA-NKY-20261212-R05"


def _runner(vals, insufficient=None, dcr_factor=0.9):
    insufficient = insufficient or {}
    trace = {}
    for k in BASE:
        t = {"value": vals[k]}
        if k in insufficient:
            t.update(information_status=M.INSUFFICIENT, dcr=insufficient[k])
        trace[k] = t
    v = vals
    weak_pool = sorted(v[x] for x in M.MAJOR)
    weak = 0.40 * max(0, 60 - weak_pool[0]) + 0.20 * max(0, 65 - weak_pool[1])
    tpi_base = (v["HPI"]*.15 + v["SSI"]*.14 + v["CFI"]*.10 + v["RFI"]*.10 + v["BVI"]*.05 + v["JTI"]*.06 +
                v["CSI"]*.05 + v["TRI"]*.07 + v["BWI"]*.06 + v["GCI"]*.08 + v["PRI"]*.08 + v["KGI"]*.06)
    tpi = 50 + (tpi_base - weak - 50) * dcr_factor
    ver = zai_formula_version(RID)
    zp = zai_place_value(v, ver)
    t3i = zp*.35 + tpi*.20 + v["RFI"]*.15 + v["PRI"]*.10 + v["GCI"]*.08 + v["CFI"]*.07 + v["VMI"]*.05
    return {"base_final_values": dict(vals), "base_index_trace": trace, "dcr_factor": dcr_factor,
            "zai_win": zai_win_value(v, ver), "t3i": t3i, "tpi_final": tpi}


def _race():
    def vals(x):
        return {k: x for k in BASE}
    r1 = vals(70.0)
    r2 = vals(65.0)
    r3 = vals(60.0)
    # runner 4: GCI and PRI information-insufficient, raw 80 with DCR 0.5 -> production value 65
    r4 = vals(62.0)
    r4["GCI"] = 65.0
    r4["PRI"] = 65.0
    r5 = vals(55.0)
    r5["CFI"] = 50.0  # DCR 0 -> value 50, raw unknown
    return {"1": _runner(r1), "2": _runner(r2), "3": _runner(r3),
            "4": _runner(r4, {"GCI": 0.5, "PRI": 0.5}), "5": _runner(r5, {"CFI": 0.0})}


def test_production_parity_and_production_unchanged():
    runners = _race()
    prod = M.derived(RID, runners, "PRODUCTION")
    assert M.parity(runners, prod) == []
    assert M.arm_values(runners, "PRODUCTION")["4"]["GCI"] == 65.0
    assert M.arm_values(runners, "MISSING_B")["4"]["GCI"] == 65.0


def test_missing_a_shrinks_to_informed_field_mean():
    runners = _race()
    a = M.arm_values(runners, "MISSING_A")
    informed_gci = [70.0, 65.0, 60.0, 55.0]  # runners 1,2,3,5
    mean = sum(informed_gci) / 4
    assert abs(a["4"]["GCI"] - (mean + (80.0 - mean) * 0.5)) < 1e-9
    informed_cfi = [70.0, 65.0, 60.0, 62.0]
    assert abs(a["5"]["CFI"] - sum(informed_cfi) / 4) < 1e-9  # DCR 0 -> the mean itself
    assert a["1"] == runners["1"]["base_final_values"]  # informed runners untouched


def test_missing_b_excludes_insufficient_from_weak_penalty():
    runners = _race()
    p = M.derived(RID, runners, "PRODUCTION")
    b = M.derived(RID, runners, "MISSING_B")
    # runner 5: CFI 50 (insufficient) was l1 in production; B ignores it
    assert b["5"]["weak"] < p["5"]["weak"]
    assert b["5"]["ZAI_WIN"] == p["5"]["ZAI_WIN"]
    assert b["1"]["weak"] == p["1"]["weak"]


def test_weak_penalty_with_fewer_than_two_left():
    v = {k: 40.0 for k in M.MAJOR}
    assert M.weak_penalty(v, excluded=M.MAJOR) == 0.0
    assert abs(M.weak_penalty(v, excluded=M.MAJOR[1:]) - 0.40 * 20) < 1e-9


def test_parity_failure_is_detected():
    runners = _race()
    runners["2"]["zai_win"] += 1.0
    assert M.parity(runners, M.derived(RID, runners, "PRODUCTION")) == ["2:ZAI_WIN"]


def _write_final(root, runners, rid=RID):
    p = root / "runtime/final_artifacts" / f"{rid}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"race_id": rid, "final_freeze_timestamp": "2026-12-12T01:00:00+00:00",
                             "scheduled_post_at": "2026-12-12T02:00:00+00:00",
                             "static_prediction": {"ranking": ["1", "2", "4", "3", "5"]},
                             "final_ticket": {"no_bet": False},
                             "final_prediction_package": {"index_provenance_replay": {"runners": runners}}}))


def test_freeze_evaluate_summary_roundtrip(tmp_path):
    _write_final(tmp_path, _race())
    res = tmp_path / "runtime/results" / f"{RID}.json"
    res.parent.mkdir(parents=True, exist_ok=True)
    res.write_text(json.dumps({"official_result": {
        "captured_at": "2026-12-12T03:00:00+00:00", "finish_order": [4, 1, 2, 3, 5], "raw_sha256": "x",
        "payouts": {"EXACTA": {"per_100_yen": 900, "selection": [4, 1]},
                    "TRIO": [{"per_100_yen": 500, "selection": [1, 2, 4]}]}}}))
    assert M.main(["freeze", "--date", "2026-12-12", "--root", str(tmp_path)]) == 0
    pre_path = tmp_path / M.OUT / RID / "pre_result.json"
    pre = json.loads(pre_path.read_text())
    assert pre["status"] == "OK" and pre["production_effect"] == "NONE"
    assert pre["uncertainty"]["insufficient_index_count"]["4"] == 2
    before = pre_path.read_text()
    M.main(["freeze", "--date", "2026-12-12", "--root", str(tmp_path)])
    assert pre_path.read_text() == before  # never rewritten
    assert M.main(["evaluate", "--root", str(tmp_path)]) == 0
    ev = json.loads((tmp_path / M.OUT / RID / "result_evaluation.json").read_text())
    assert ev["freeze_before_result"] is True
    for arm in M.ARMS:
        assert ev["arms"][arm]["investment"] == 200
    s = M.summary(tmp_path)
    assert s["races"] == 1 and set(s["arms"]) == set(M.ARMS)
    assert "paired_vs_production" in s["arms"]["MISSING_A"]


def test_freeze_skips_dates_before_first_eligible(tmp_path, capsys):
    rid = "KM-JRA-NKY-20261206-R05"
    _write_final(tmp_path, _race(), rid)
    M.main(["freeze", "--date", "2026-12-06", "--root", str(tmp_path)])
    assert not (tmp_path / M.OUT / rid).exists()
