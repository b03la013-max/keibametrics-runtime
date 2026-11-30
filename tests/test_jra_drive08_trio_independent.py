"""DRIVE08 recorded challenger (地方/ばんえい Drive 精読 J1, 2026-11-30). NON-PRODUCTION shadow candidate only."""
import copy, glob, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

ARMS = ["TRIO_INDEPENDENT_SET", "TRIO_INDEPENDENT_STATIC_CONTROL"]


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_DRIVE08.json").read_text())
    assert p["production_effect"] == "NONE" and {a["id"] for a in p["arms"]} == set(ARMS)


def _final(sels, ranking, place):
    tk = [{"bet_type": {2: "EXACTA", 3: "TRIO"}[len(s)] if not isinstance(s, tuple) else "TRIFECTA",
           "selection": list(s), "stake": 100 + 100 * (i % 2)} for i, s in enumerate(sels)]
    rr = {str(k): {"zai_place": v} for k, v in place.items()}
    return {"final_ticket": {"tickets": tk}, "static_prediction": {"ranking": ranking},
            "final_prediction_package": {"index_provenance_replay": {"runners": rr}}}


RANK = [1, 2, 3, 4, 5, 6, 7, 8]
PLACE = {1: 70, 2: 60, 3: 65, 4: 50, 5: 72, 6: 69, 7: 40, 8: 30}   # ZAI_PLACE order 5,1,6,3,2,4,7,8


def test_place_set_same_count_same_stakes():
    sels = [[1, 2], [1, 2, 3], [1, 2, 4], (1, 2, 3)]
    f = _final(sels, RANK, PLACE)
    assert rc.zai_place_order(f) == ["5", "1", "6", "3", "2", "4", "7", "8"]
    a, b = copy.deepcopy(f), copy.deepcopy(f)
    assert rc.trio_independent_set(a) and rc.trio_independent_static_control(b)
    for g in (a, b):
        rt = g["_replace_tickets"]
        assert len(rt) == 4 and [t["stake"] for t in rt] == [t["stake"] for t in f["final_ticket"]["tickets"]]
        assert rt[0] == f["final_ticket"]["tickets"][0] and rt[3] == f["final_ticket"]["tickets"][3]
    assert [t["selection"] for t in a["_replace_tickets"][1:3]] == [[1, 5, 6], [1, 3, 5]]
    assert [t["selection"] for t in b["_replace_tickets"][1:3]] == [[1, 2, 3], [1, 2, 4]]
    assert f["final_ticket"]["tickets"][1]["selection"] == [1, 2, 3]  # input untouched


def test_no_fire_without_trio_or_index_or_when_identical():
    assert not rc.trio_independent_set(_final([[1, 2], (1, 2, 3)], RANK, PLACE))
    nop = _final([[1, 2, 3]], RANK, {k: v for k, v in PLACE.items() if k != 8})
    assert rc.zai_place_order(nop) is None and not rc.trio_independent_set(nop)
    same = _final([[1, 5, 6]], RANK, PLACE)
    assert not rc.trio_independent_set(copy.deepcopy(same)) and not rc.trio_independent_static_control(copy.deepcopy(same))


def test_pool_grows_for_many_trios():
    assert len(rc._ranked_trios([str(x) for x in RANK], 12)) == 12
    assert rc._ranked_trios(["1", "2", "3", "4"], 2) is None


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
            assert sum(t["stake"] for t in a["_replace_tickets"]) == sum(t["stake"] for t in f["final_ticket"]["tickets"])
