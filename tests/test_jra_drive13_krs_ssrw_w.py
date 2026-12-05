"""DRIVE13 recorded challenger (中央版 Drive 精読 2026-12-05, 12/05 全36R 個別反省). NON-PRODUCTION shadow candidate only."""
import copy, glob, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

ARMS = ["W_PLUS_KRS_SSRW_TOP", "W_PLUS_KRS_STATIC_SAME_COUNT_CONTROL"]


def _final(ssrw, w=(5,), static=(5, 6, 7, 8, 9, 3, 1, 2, 4, 10)):
    reg = []
    for col, live in (("W", list(w)), ("P2", [6, 7]), ("P3", [8, 9])):
        for r in range(1, 11):
            reg.append({"column": col, "runner_id": r, "status": "CORE" if r in live else "EXCLUDED"})
    return {"race_id": "KM-JRA-NKY-20261206-R01", "static_prediction": {"ranking": list(static)},
            "role_registry": reg, "pair_dispositions": [{"head": w[0], "second": 6, "status": "CORE"}],
            "third_dispositions": [],
            "krs_prediction_utility": {"summary": [{"horse_no": h, "SSR-W": v} for h, v in ssrw.items()]}}


def _w(g):
    return sorted(x["runner_id"] for x in g["role_registry"] if x["column"] == "W" and x["status"] in rc.LIVE)


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261206_DRIVE13.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-06"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])


def test_krs_top_and_ties():
    assert rc.krs_ssrw_top(_final({1: 0.1, 4: 0.3, 2: 0.2})) == "4"
    assert rc.krs_ssrw_top(_final({7: 0.3, 4: 0.3})) == "4"   # tie -> lower horse_no
    assert rc.krs_ssrw_top({"krs_prediction_utility": {}}) is None
    assert rc.krs_ssrw_top({}) is None


def test_candidate_adds_krs_top_and_control_adds_best_static_other():
    a, b = _final({3: 0.4, 5: 0.2}), _final({3: 0.4, 5: 0.2})
    assert rc.w_plus_krs_ssrw_top(a) and rc.w_plus_krs_static_same_count_control(b)
    assert _w(a) == [3, 5]
    assert _w(b) == [5, 6]          # best Static not in W and not the KRS top
    assert len(_w(a)) == len(_w(b))


def test_control_skips_krs_top_when_it_is_static_next():
    b = _final({6: 0.5}, static=(5, 6, 7, 8))
    assert rc.w_plus_krs_static_same_count_control(b) and _w(b) == [5, 7]


def test_no_fire_when_krs_top_already_in_w_or_no_krs():
    for fn in (rc.w_plus_krs_ssrw_top, rc.w_plus_krs_static_same_count_control):
        assert not fn(_final({5: 0.9, 3: 0.1}))
        assert not fn(_final({}))


def test_real_finals_both_arms_fire_on_same_races():
    for p in sorted(glob.glob("runtime/final_artifacts/KM-JRA-*-2026120*-R*.json"))[:40]:
        f = json.loads(Path(p).read_text())
        a = rc.CANDIDATES[ARMS[0]](copy.deepcopy(f))
        b = rc.CANDIDATES[ARMS[1]](copy.deepcopy(f))
        assert a == b, p
