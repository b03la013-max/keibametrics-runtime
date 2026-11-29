"""DRIVE06 recorded challengers (地方/ばんえい Drive 精読 J1, 2026-11-30). NON-PRODUCTION shadow candidates only."""
import copy, glob, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

ARMS = ["W_SECOND_SAME_COND", "W_SECOND_SAME_COND_STATIC_CONTROL", "P2_CONDITION_RETURN", "P2_CONDITION_RETURN_STATIC_CONTROL"]


def run(s, d, fin, mg=None):
    return {"surface": s, "distance_m": d, "finish": fin, "margin": mg}


def test_registered_with_controls_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_DRIVE06.json").read_text())
    assert p["production_effect"] == "NONE" and {a["id"] for a in p["arms"]} == set(ARMS)


def test_second_same_cond_rule():
    ctx = {"surface": "ダ", "distance_m": 1400}
    assert rc.second_same_cond(ctx, {"recent_runs": [run("ダ", 1400, 5, 0.4), run("芝", 1400, 9, 1.5)]})
    assert rc.second_same_cond(ctx, {"recent_runs": [run("ダ", 1500, 2, 0.1), run("ダ", 2000, 4, 0.6)]})
    assert not rc.second_same_cond(ctx, {"recent_runs": [run("ダ", 1400, 8, 1.2), run("芝", 1400, 9)]})  # no aptitude
    assert not rc.second_same_cond(ctx, {"recent_runs": [run("ダ", 1400, 1, 0.2), run("ダ", 1300, 4)]})  # no change
    assert not rc.second_same_cond(ctx, {"recent_runs": [run("芝", 1400, 1), run("ダ", 1400, 4)]})       # today differs
    assert not rc.second_same_cond(ctx, {"recent_runs": [run("ダ", 1400, 1)]})


def test_condition_return_rule():
    ctx = {"surface": "芝", "distance_m": 1600}
    assert rc.condition_return(ctx, {"recent_runs": [run("ダ", 1600, 11, 2.0), run("芝", 1600, 2)]})
    assert rc.condition_return(ctx, {"recent_runs": [run("芝", 2200, 4, 1.1), run("芝", 1800, 3)]})
    assert not rc.condition_return(ctx, {"recent_runs": [run("ダ", 1600, 3, 0.2), run("芝", 1600, 2)]})   # not beaten
    assert not rc.condition_return(ctx, {"recent_runs": [run("芝", 1600, 12, 2.0), run("芝", 1600, 1)]})  # last on-condition
    assert not rc.condition_return(ctx, {"recent_runs": [run("ダ", 1600, 11, 2.0), run("ダ", 1600, 1)]})  # no on-condition top3


def test_candidates_and_controls_fire_together_on_real_finals():
    seen = 0
    for p in sorted(glob.glob("runtime/final_artifacts/KM-JRA-*-2026112[89]-R*.json"))[:24]:
        raw = Path(p).read_text()
        f = json.loads(raw)
        if not (f.get("final_ticket") or {}).get("tickets"):
            continue
        for cand, ctl, col in ((ARMS[0], ARMS[1], "W"), (ARMS[2], ARMS[3], "P2")):
            a, b = copy.deepcopy(f), copy.deepcopy(f)
            fa, fb = rc.CANDIDATES[cand](a), rc.CANDIDATES[ctl](b)
            assert fa == fb
            if fa:
                seen += 1
                assert len(rc._live(a, col)) == len(rc._live(b, col)) > len(rc._live(f, col))
        assert json.loads(raw)["final_ticket"] == f["final_ticket"]  # Production untouched
    assert seen > 0
