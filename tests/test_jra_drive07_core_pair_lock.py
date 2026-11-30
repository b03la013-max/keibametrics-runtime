"""DRIVE07 recorded challenger (地方/ばんえい Drive 精読 J1, 2026-11-30). NON-PRODUCTION shadow candidate only."""
import copy, glob, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

ARMS = ["CORE_PAIR_LOCK_RELIEF", "CORE_PAIR_LOCK_HALF_CONTROL"]


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_DRIVE07.json").read_text())
    assert p["production_effect"] == "NONE" and {a["id"] for a in p["arms"]} == set(ARMS)


def _final(sels, ranking):
    tk = [{"bet_type": "TRIFECTA" if len(s) == 3 else "EXACTA", "selection": s, "stake": 100,
           "mec_tier": "CORE" if i < 3 else "TAIL"} for i, s in enumerate(sels)]
    return {"final_ticket": {"tickets": tk}, "static_prediction": {"ranking": ranking}}


def test_lock_detection_and_same_count_rebuild():
    sels = [[3, 5], [5, 3], [3, 5, 7], [3, 5, 8], [5, 3, 7], [3, 5, 9]]
    rank = [5, 3, 7, 8, 9, 1, 2, 4]
    f = _final(sels, rank)
    assert rc.core_pair_lock(f) == ["5", "3"]
    a, b = copy.deepcopy(f), copy.deepcopy(f)
    assert rc.core_pair_lock_relief(a) and rc.core_pair_lock_half_control(b)
    k = 2  # ceil(6/5)
    for g in (a, b):
        rt = g["_replace_tickets"]
        assert len(rt) == len(sels) and sum(t["stake"] for t in rt) == 600
        assert [t["selection"] for t in rt[:-k]] == [[3, 5], [5, 3], [3, 5, 7], [3, 5, 8]]  # TAIL last-first dropped
    assert [t["selection"] for t in a["_replace_tickets"][-k:]] == [[7, 8, 9], [1, 7, 8]]
    assert all(not ({3, 5} & set(t["selection"])) for t in a["_replace_tickets"][-k:])
    assert [t["selection"] for t in b["_replace_tickets"][-k:]] == [[5, 7, 8], [5, 7, 9]]
    assert f["final_ticket"]["tickets"][4]["selection"] == [5, 3, 7]  # input untouched


def test_no_lock_no_fire():
    f = _final([[3, 5], [3, 7], [3, 5, 7]], [3, 5, 7, 8])
    assert rc.core_pair_lock(f) is None
    assert not rc.core_pair_lock_relief(copy.deepcopy(f)) and not rc.core_pair_lock_half_control(copy.deepcopy(f))
    assert not rc.core_pair_lock_relief(_final([[3, 5]], [3, 5, 7]))


def test_real_finals_fire_together_same_count():
    for p in sorted(glob.glob("runtime/final_artifacts/KM-JRA-*-202611*-R*.json"))[:80]:
        f = json.loads(Path(p).read_text())
        if not (f.get("final_ticket") or {}).get("tickets"):
            continue
        a, b = copy.deepcopy(f), copy.deepcopy(f)
        fa, fb = rc.CANDIDATES[ARMS[0]](a), rc.CANDIDATES[ARMS[1]](b)
        assert fa == fb
        if fa:
            n = len(f["final_ticket"]["tickets"])
            assert len(a["_replace_tickets"]) == len(b["_replace_tickets"]) == n
            assert f["final_ticket"] == json.loads(Path(p).read_text())["final_ticket"]
