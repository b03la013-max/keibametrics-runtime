"""DRIVE12 recorded challenger (地方/ばんえい Drive 精読 J3 中京, 2026-12-03). NON-PRODUCTION shadow candidate only."""
import json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

ARMS = ["CHK_DIRT_GATE_P3", "CHK_DIRT_GATE_MARKET_CONTROL"]


def _final(venue="CHK"):
    reg = []
    for col, live in (("W", [5]), ("P2", [6, 7]), ("P3", [8, 9])):
        for r in range(1, 13):
            reg.append({"column": col, "runner_id": r, "status": "CORE" if r in live else "EXCLUDED"})
    return {"race_id": f"KM-JRA-{venue}-20261205-R01", "prediction_cutoff": "2026-12-05T10:00:00+09:00",
            "static_prediction": {"ranking": [5, 6, 7, 8, 9, 3, 12, 1, 2, 4, 10, 11]}, "role_registry": reg,
            "pair_dispositions": [{"head": 5, "second": 6, "status": "CORE"}], "third_dispositions": []}


def _card(dist, surface="ダ", n=12):
    return {"surface": surface, "distance_m": dist}, {str(i): {"horse_no": i} for i in range(1, n + 1)}


def _patch(monkeypatch, card, market=("12", "11", "10", "4", "3", "1", "2")):
    monkeypatch.setattr(rc, "race_card", lambda f, root=rc.ROOT: card)
    monkeypatch.setattr(rc, "market_ranking", lambda f, root=rc.ROOT: list(market) if market else None)


def _added(g):
    return sorted({x["runner_id"] for x in g["role_registry"] if x["column"] == "P3" and x["status"] == "PROTECTED"})


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_DRIVE12.json").read_text())
    assert p["production_effect"] == "NONE" and {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["scope"]["venue_id"] == "CHK"


def test_band_inner_outer_and_none():
    assert rc.chk_gate_band(*_card(1800)) == {"1", "2", "3"}
    assert rc.chk_gate_band(*_card(1400)) == {"10", "11", "12"}
    assert rc.chk_gate_band(*_card(1600)) is None
    assert rc.chk_gate_band(*_card(1800, surface="芝")) is None
    assert rc.chk_gate_band(*_card(1200, n=7)) is None


def test_inner_candidate_and_same_count_control(monkeypatch):
    _patch(monkeypatch, _card(1800))
    a, b = _final(), _final()
    assert rc.chk_dirt_gate_p3(a) and rc.chk_dirt_gate_market_control(b)
    assert _added(a) == [1, 3]          # band {1,2,3}, Static order 3 > 1 > 2, max 2
    assert _added(b) == [11, 12]        # outside band by market, same count
    assert {x["third"] for x in a["third_dispositions"]} == {"1", "3"}


def test_outer_1400(monkeypatch):
    _patch(monkeypatch, _card(1400), market=("1", "2", "3", "4", "12"))
    a, b = _final(), _final()
    assert rc.chk_dirt_gate_p3(a) and rc.chk_dirt_gate_market_control(b)
    assert _added(a) == [10, 12] and _added(b) == [1, 2]


def test_other_venue_turf_and_no_market_never_fire(monkeypatch):
    _patch(monkeypatch, _card(1800))
    assert not rc.chk_dirt_gate_p3(_final("TKY")) and not rc.chk_dirt_gate_market_control(_final("TKY"))
    _patch(monkeypatch, _card(1800, surface="芝"))
    assert not rc.chk_dirt_gate_p3(_final()) and not rc.chk_dirt_gate_market_control(_final())
    _patch(monkeypatch, _card(1800), market=None)
    assert not rc.chk_dirt_gate_p3(_final()) and not rc.chk_dirt_gate_market_control(_final())


def test_real_finals_never_fire_outside_chk():
    import copy, glob
    for p in sorted(glob.glob("runtime/final_artifacts/KM-JRA-*-202611*-R*.json"))[:60]:
        f = json.loads(Path(p).read_text())
        if rc._venue(f) == "CHK":
            continue
        assert not rc.CANDIDATES[ARMS[0]](copy.deepcopy(f)) and not rc.CANDIDATES[ARMS[1]](copy.deepcopy(f))
