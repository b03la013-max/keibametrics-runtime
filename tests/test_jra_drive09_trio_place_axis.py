"""DRIVE09 recorded challenger (地方/ばんえい Drive 精読 J1, 2026-11-30). NON-PRODUCTION shadow candidate only."""
import copy, glob, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

ARMS = ["TRIO_PLACE_AXIS", "TRIO_WIN_AXIS_SAME_COUNT_CONTROL"]
RANK = [1, 2, 3, 4, 5, 6, 7, 8]
#            1   2   3   4   5   6   7   8
PLACE = dict(zip(RANK, [70, 60, 65, 50, 72, 69, 40, 30]))
WIN = dict(zip(RANK, [75, 61, 60, 50, 66, 68, 40, 30]))
DCR = dict(zip(RANK, [60, 50, 40, 30, 55, 20, 45, 10]))   # median 42.5 -> eligible 1,2,5,7


def _final(sels, w=("1",), place=PLACE, win=WIN, dcr=DCR):
    tk = [{"bet_type": "TRIO" if len(s) == 3 and isinstance(s, list) else ("TRIFECTA" if isinstance(s, tuple) else "EXACTA"),
           "selection": list(s), "stake": 100 + 100 * (i % 2)} for i, s in enumerate(sels)]
    rr = {str(k): {"zai_place": place.get(k), "zai_win": win.get(k), "dcr_score": dcr.get(k)} for k in RANK}
    reg = [{"column": "W", "runner_id": x, "status": "CORE"} for x in w]
    return {"final_ticket": {"tickets": tk}, "static_prediction": {"ranking": RANK}, "role_registry": reg,
            "final_prediction_package": {"index_provenance_replay": {"runners": rr}}}


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_DRIVE09.json").read_text())
    assert p["production_effect"] == "NONE" and {a["id"] for a in p["arms"]} == set(ARMS)


def test_axes():
    f = _final([[1, 2, 3]])
    assert rc.place_axis(f) == "5"      # 5 (72) is the best ZAI_PLACE among DCR-eligible 1,2,5,7
    assert rc.win_axis(f) == "1"


def test_same_count_same_stakes_and_shape():
    sels = [[1, 2], [1, 2, 3], [1, 2, 4], (1, 2, 3)]
    f = _final(sels)
    a, b = copy.deepcopy(f), copy.deepcopy(f)
    assert rc.trio_place_axis(a) and rc.trio_win_axis_same_count_control(b)
    for g in (a, b):
        rt = g["_replace_tickets"]
        assert len(rt) == 4 and [t["stake"] for t in rt] == [t["stake"] for t in f["final_ticket"]["tickets"]]
        assert rt[0] == f["final_ticket"]["tickets"][0] and rt[3] == f["final_ticket"]["tickets"][3]
    assert [t["selection"] for t in a["_replace_tickets"][1:3]] == [[1, 2, 5], [1, 3, 5]]
    assert [t["selection"] for t in b["_replace_tickets"][1:3]] == [[1, 2, 3], [1, 2, 4]]
    assert f["final_ticket"]["tickets"][1]["selection"] == [1, 2, 3]


def test_no_fire_when_axis_is_w_or_same_or_missing():
    assert not rc.trio_place_axis(_final([[1, 2, 3]], w=("1", "5")))
    same = _final([[1, 2, 3]], win={**WIN, 5: 99})
    assert not rc.trio_place_axis(copy.deepcopy(same)) and not rc.trio_win_axis_same_count_control(copy.deepcopy(same))
    miss = _final([[1, 2, 3]], dcr={k: v for k, v in DCR.items() if k != 8})
    assert rc.place_axis(miss) is None and not rc.trio_place_axis(miss)
    assert not rc.trio_place_axis(_final([[1, 2], (1, 2, 3)]))


def test_partner_pool_grows():
    f = _final([[1, 2, 3]])
    assert len(rc._axis_trios(f, "5", 10)) == 10
    assert rc._axis_trios(f, "5", 22) is None   # only 7 partners: C(7,2)=21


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
