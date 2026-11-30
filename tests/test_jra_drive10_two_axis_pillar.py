"""DRIVE10 recorded challenger (地方/ばんえい Drive 精読 J1, 2026-11-30). NON-PRODUCTION shadow candidate only."""
import copy, glob, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

ARMS = ["TRIO_TWO_AXIS_VS_PILLAR", "TRIO_TWO_AXIS_SAME_COUNT_CONTROL"]
RANK = [1, 2, 3, 4, 5, 6, 7, 8, 9]
PRI = dict(zip(RANK, [80, 78, 50, 40, 79, 30, 20, 60, 55]))   # top tertile: 1, 5, 2


def _final(sels, pri=PRI):
    tk = [{"bet_type": "TRIO" if isinstance(s, list) and len(s) == 3 else "EXACTA", "selection": list(s),
           "stake": 100 + 100 * (i % 2)} for i, s in enumerate(sels)]
    rr = {str(k): {"base_final_values": {"PRI": pri.get(k)}} for k in RANK}
    return {"final_ticket": {"tickets": tk}, "static_prediction": {"ranking": RANK}, "role_registry": [],
            "final_prediction_package": {"index_provenance_replay": {"runners": rr}}}


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_DRIVE10.json").read_text())
    assert p["production_effect"] == "NONE" and {a["id"] for a in p["arms"]} == set(ARMS)


def test_two_axis_and_tertile():
    f = _final([[1, 2], [1, 2, 3], [1, 2, 4], [1, 2, 5]])
    assert rc.two_axis(f) == ("1", "2")
    assert rc.pri_tertile(f, "1") == rc.pri_tertile(f, "2") == 0
    assert rc.pri_tertile(f, "3") == 1


def test_pillar_split_same_count_same_stakes():
    f = _final([[1, 2], [1, 2, 3], [1, 2, 4], [1, 2, 5]])
    a, b = copy.deepcopy(f), copy.deepcopy(f)
    assert rc.trio_two_axis_vs_pillar(a) and rc.trio_two_axis_same_count_control(b)
    for g in (a, b):
        rt = g["_replace_tickets"]
        assert len(rt) == 4 and [t["stake"] for t in rt] == [t["stake"] for t in f["final_ticket"]["tickets"]]
        assert rt[0] == f["final_ticket"]["tickets"][0]
    assert [t["selection"] for t in a["_replace_tickets"][1:]] == [[1, 3, 4], [1, 3, 5], [2, 3, 4]]
    assert [t["selection"] for t in b["_replace_tickets"][1:]] == [[1, 2, 3], [1, 2, 4], [1, 2, 5]]
    for t in a["_replace_tickets"][1:]:
        assert not {1, 2} <= set(t["selection"])
    assert f["final_ticket"]["tickets"][1]["selection"] == [1, 2, 3]


def test_no_fire():
    assert not rc.trio_two_axis_vs_pillar(_final([[1, 3, 4], [1, 3, 5]]))          # axes 1/3 in different tertiles
    assert not rc.trio_two_axis_vs_pillar(_final([[1, 2, 3]]))                       # m < 2
    assert not rc.trio_two_axis_vs_pillar(_final([[1, 2, 3], [1, 4, 5]]))            # one-axis only
    miss = _final([[1, 2, 3], [1, 2, 4]], pri={k: v for k, v in PRI.items() if k != 9})
    assert not rc.trio_two_axis_vs_pillar(miss) and not rc.trio_two_axis_same_count_control(miss)


def test_real_finals_fire_together_same_count():
    for p in sorted(glob.glob("runtime/final_artifacts/KM-JRA-*-202611*-R*.json")):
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
            trio = [t for t in a["_replace_tickets"] if t["bet_type"] == "TRIO"]
            assert len({tuple(t["selection"]) for t in trio}) == len(trio)
