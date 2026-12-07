"""DRIVE16 recorded challengers (Drive 精読 J2 2026-12-07). NON-PRODUCTION shadow candidates only."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

PAIRS = [("KANSAI_RAID_P3", "KANSAI_RAID_MARKET_CONTROL"),
         ("YOUNG_WEIGHT_GROWTH_P3", "YOUNG_WEIGHT_GROWTH_MARKET_CONTROL")]
ARMS = [a for p in PAIRS for a in p]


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


def _patch(monkeypatch, runners, ctx, market):
    monkeypatch.setattr(rc, "race_card", lambda f, root=rc.ROOT: (ctx, runners))
    monkeypatch.setattr(rc, "market_ranking", lambda f, root=rc.ROOT: list(market))


def test_registered_with_controls_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE16.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-12"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert {"n284", "n163"} <= set(p["adaptation"])


def test_kansai_raid_rule():
    run = lambda v, fin: {"venue": v, "finish": fin}
    kanto, kansai = {"venue_id": "NKY"}, {"venue_id": "HSN"}
    r = {"trainer_base": "栗東", "recent_runs": [run("阪神", 5)]}
    assert rc.kansai_raid(kanto, r)
    assert not rc.kansai_raid(kansai, r)                                              # not a raid
    assert not rc.kansai_raid(kanto, {**r, "trainer_base": "美浦"})
    assert not rc.kansai_raid(kanto, {"trainer_base": "栗東", "recent_runs": [run("阪神", 1)]})   # winner excluded
    assert not rc.kansai_raid(kanto, {"trainer_base": "栗東", "recent_runs": [run("阪神", 6)]})
    assert not rc.kansai_raid(kanto, {"trainer_base": "栗東", "recent_runs": [run("札幌", 3)]})
    assert not rc.kansai_raid(kanto, {"trainer_base": "栗東", "recent_runs": []})


def test_young_weight_growth_rule():
    run = lambda w: {"body_weight": w}
    r = lambda age, now, ws: {"age": age, "current_body_weight": now, "recent_runs": [run(w) for w in ws]}
    assert rc.young_weight_growth({}, r(2, 470, [460, 466, 450]))      # above max 466, +10 from last
    assert rc.young_weight_growth({}, r(3, 472, [460, 470]))           # +12 edge, above max 470
    assert not rc.young_weight_growth({}, r(4, 470, [460]))            # 4yo: current behaviour
    assert not rc.young_weight_growth({}, r(3, 474, [460]))            # +14 > 12
    assert not rc.young_weight_growth({}, r(3, 466, [460, 470]))       # not above past max
    assert not rc.young_weight_growth({}, r(2, 470, []))
    assert not rc.young_weight_growth({}, r(2, 0, [460]))


def test_arms_fire_with_same_count_control(monkeypatch):
    def runner(i):
        if i in (7, 9):
            return {"horse_no": i, "trainer_base": "栗東", "recent_runs": [{"venue": "京都", "finish": 3}]}
        return {"horse_no": i, "trainer_base": "美浦", "recent_runs": [{"venue": "東京", "finish": 3}]}
    runners = {str(i): runner(i) for i in range(1, 11)}
    market = ["1", "9", "2", "10", "3", "6", "7", "8", "4", "5"]
    _patch(monkeypatch, runners, {"venue_id": "NKY"}, market)
    g = copy.deepcopy(_final())
    assert rc.CANDIDATES["KANSAI_RAID_P3"](g)
    assert _p3(g) == [4, 5, 7, 9]
    c = copy.deepcopy(_final())
    assert rc.CANDIDATES["KANSAI_RAID_MARKET_CONTROL"](c)
    assert _p3(c) == [1, 2, 4, 5]
    _patch(monkeypatch, runners, {"venue_id": "HSN"}, market)
    for a in ARMS[:2]:
        assert not rc.CANDIDATES[a](copy.deepcopy(_final()))


def test_no_market_no_fire(monkeypatch):
    runners = {str(i): {"horse_no": i, "age": 2, "current_body_weight": 470, "recent_runs": [{"body_weight": 460}]}
               for i in range(1, 11)}
    monkeypatch.setattr(rc, "race_card", lambda f, root=rc.ROOT: ({"venue_id": "NKY"}, runners))
    monkeypatch.setattr(rc, "market_ranking", lambda f, root=rc.ROOT: None)
    for a in ARMS:
        assert not rc.CANDIDATES[a](copy.deepcopy(_final()))
