"""DRIVE14 recorded challengers (Drive 精読 J2 2026-12-07). NON-PRODUCTION shadow candidates only."""
import copy, glob, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

PAIRS = [("SHORTEN400_FRONT_P3", "SHORTEN400_FRONT_MARKET_CONTROL"),
         ("DIRT_GOING_ROTATION_P3", "DIRT_GOING_ROTATION_MARKET_CONTROL"),
         ("RIDER_SWITCH_AFTER_BACK_P3", "RIDER_SWITCH_AFTER_BACK_MARKET_CONTROL")]
ARMS = [a for p in PAIRS for a in p]


def run_(dist, first=3, last=3, finish=3, n=12, jockey="A", surface="ダ"):
    return {"distance_m": dist, "passing_positions": [first, last], "field_size": n, "finish": finish,
            "jockey": jockey, "surface": surface}


def _final():
    reg = []
    for col, live in (("W", [1]), ("P2", [2, 3]), ("P3", [4, 5])):
        for r in range(1, 11):
            reg.append({"column": col, "runner_id": r, "status": "CORE" if r in live else "EXCLUDED"})
    return {"race_id": "KM-JRA-NKY-20261212-R01", "static_prediction": {"ranking": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]},
            "role_registry": reg, "pair_dispositions": [{"head": 1, "second": 2, "status": "CORE"}],
            "third_dispositions": []}


def _p3(g):
    return sorted(x["runner_id"] for x in g["role_registry"] if x["column"] == "P3" and x["status"] in rc.LIVE)


def _patch(monkeypatch, runners, ctx, market, going="良"):
    monkeypatch.setattr(rc, "race_card", lambda f, root=rc.ROOT: (ctx, runners))
    monkeypatch.setattr(rc, "market_ranking", lambda f, root=rc.ROOT: list(market))
    monkeypatch.setattr(rc, "official_going", lambda f, root=rc.ROOT: going)


def test_registered_with_controls_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE14.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-12"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])


def test_shorten400_front_or_stopped():
    ctx = {"distance_m": 1200}
    assert rc.shorten400_front(ctx, {"recent_runs": [run_(1600, first=4, n=12)]})
    assert not rc.shorten400_front(ctx, {"recent_runs": [run_(1400, first=4)]})            # only 200m
    assert not rc.shorten400_front(ctx, {"recent_runs": [run_(1600, first=9, last=9, finish=9)]})  # back, not stopped
    assert rc.shorten400_front(ctx, {"recent_runs": [run_(1600, first=8, last=5, finish=9)]})    # stopped
    assert not rc.shorten400_front(ctx, {"recent_runs": []})


def test_dirt_going_rotation():
    ctx = {"surface": "ダ", "distance_m": 1400}
    assert rc.dirt_going_rotation(ctx, {"recent_runs": [run_(1400)]}, "良")       # same distance
    assert rc.dirt_going_rotation(ctx, {"recent_runs": [run_(1600)]}, "良")       # shortened
    assert not rc.dirt_going_rotation(ctx, {"recent_runs": [run_(1200)]}, "良")   # extended on good
    assert rc.dirt_going_rotation(ctx, {"recent_runs": [run_(1200, first=2)]}, "重")
    assert not rc.dirt_going_rotation(ctx, {"recent_runs": [run_(1200, first=10)]}, "不良")  # not front
    assert not rc.dirt_going_rotation(ctx, {"recent_runs": [run_(1200, first=2)]}, "稍重")
    assert not rc.dirt_going_rotation(ctx, {"recent_runs": [run_(1200, first=2)]}, None)
    assert not rc.dirt_going_rotation({"surface": "芝", "distance_m": 1400}, {"recent_runs": [run_(1400)]}, "良")


def test_rider_switch_after_back():
    assert rc.rider_switch_after_back({}, {"jockey": "B", "recent_runs": [run_(1600, last=10, finish=5, n=12)]})
    assert rc.rider_switch_after_back({}, {"jockey": "B", "recent_runs": [run_(1600, last=2, finish=11, n=12)]})
    assert not rc.rider_switch_after_back({}, {"jockey": "A", "recent_runs": [run_(1600, last=10, finish=12)]})
    assert not rc.rider_switch_after_back({}, {"jockey": "B", "recent_runs": [run_(1600, last=5, finish=5, n=12)]})
    assert not rc.rider_switch_after_back({}, {"jockey": "丸山 元気", "recent_runs": [run_(1600, last=12, jockey="丸山　元気")]})


def test_candidate_and_control_add_same_count(monkeypatch):
    ctx = {"surface": "ダ", "distance_m": 1200}
    runners = {str(i): {"horse_no": i, "jockey": "A", "recent_runs": [run_(1200, first=6, last=6, finish=6)]} for i in range(1, 11)}
    runners["7"]["recent_runs"] = [run_(1600, first=2)]
    runners["9"]["recent_runs"] = [run_(1800, first=3)]
    runners["4"]["recent_runs"] = [run_(1600, first=1)]   # already P3: ignored
    _patch(monkeypatch, runners, ctx, [10, 8, 6, 9, 7, 1, 2, 3, 4, 5])
    a, b = _final(), _final()
    assert rc.CANDIDATES["SHORTEN400_FRONT_P3"](a) and rc.CANDIDATES["SHORTEN400_FRONT_MARKET_CONTROL"](b)
    assert _p3(a) == [4, 5, 7, 9]
    assert _p3(b) == [4, 5, 8, 10]       # market order, outside the rule band and outside P3
    assert any(t["third"] == "7" for t in a["third_dispositions"])


def test_no_fire_without_market_or_card(monkeypatch):
    monkeypatch.setattr(rc, "race_card", lambda f, root=rc.ROOT: None)
    monkeypatch.setattr(rc, "market_ranking", lambda f, root=rc.ROOT: ["1"])
    for a in ARMS:
        assert not rc.CANDIDATES[a](_final())
    monkeypatch.setattr(rc, "race_card", lambda f, root=rc.ROOT: ({"distance_m": 1200}, {"7": {"recent_runs": [run_(1600)]}}))
    monkeypatch.setattr(rc, "market_ranking", lambda f, root=rc.ROOT: None)
    for a in ARMS:
        assert not rc.CANDIDATES[a](_final())


def test_real_finals_pairs_fire_on_same_races():
    for p in sorted(glob.glob("runtime/final_artifacts/KM-JRA-*-2026120*-R*.json"))[:30]:
        f = json.loads(Path(p).read_text())
        for c, k in PAIRS:
            assert bool(rc.CANDIDATES[c](copy.deepcopy(f))) == bool(rc.CANDIDATES[k](copy.deepcopy(f))), (p, c)
