"""DRIVE04 recorded challengers (地方/ばんえい Drive 精読 J1, 2026-11-30). NON-PRODUCTION shadow candidates only."""
import copy, glob, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

ARMS = ["W_FAV_CHANGES3_ADD_MKT2", "W_FAV_CHANGES3_STATIC_SAME_COUNT_CONTROL", "SKIP_TOP3_ALL_CHANGES2"]
CTX = {"distance_m": 1800, "surface": "ダ", "race_date": "2026-12-05", "venue_name": "中山"}


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_DRIVE04.json").read_text())
    assert p["production_effect"] == "NONE" and {a["id"] for a in p["arms"]} == set(ARMS)


def test_condition_changes():
    same = {"jockey": "戸崎 圭太", "assigned_weight": 57.0,
            "recent_runs": [{"date": "2026-11-15", "distance_m": 1800, "surface": "ダ", "jockey": "戸崎圭太",
                             "assigned_weight": 57.0, "venue": "中山"}]}
    assert rc.condition_changes(CTX, same) == []
    many = {"jockey": "C.ルメール", "assigned_weight": 58.0,
            "recent_runs": [{"date": "2026-08-01", "distance_m": 1400, "surface": "芝", "jockey": "戸崎 圭太",
                             "assigned_weight": 56.0, "venue": "札幌"}]}
    assert rc.condition_changes(CTX, many) == ["DIST", "SURF", "JOCKEY", "REST", "WEIGHT", "VENUE"]
    assert rc.condition_changes(CTX, {"jockey": "x", "recent_runs": []}) is None


def test_rules_fire_only_on_their_conditions(monkeypatch):
    state = {}
    monkeypatch.setattr(rc, "_market_changes", lambda f, n: None if state["top"] is None else state["top"][:n])
    monkeypatch.setattr(rc, "_live", lambda f, col: state["W"] if col == "W" else [])
    added = []
    monkeypatch.setattr(rc, "_add_heads", lambda f, picks, tag: added.append((tuple(picks), tag)) or True)
    f = {"static_prediction": {"ranking": [3, 5, 1, 2]}}
    state.update(top=[("1", ["DIST", "SURF", "REST"]), ("2", []), ("4", ["DIST", "JOCKEY"])], W=["3"])
    assert rc.w_fav_changes3_add_mkt2(dict(f)) and added[-1] == (("2",), "W_FAV_CHANGES3_ADD_MKT2")
    assert rc.w_fav_changes3_static_same_count_control(dict(f)) and added[-1] == (("5",), "W_FAV_CHANGES3_STATIC_SAME_COUNT_CONTROL")
    assert not rc.skip_top3_all_changes2(dict(f))            # market 2nd has no change
    state.update(top=[("1", ["DIST", "SURF"]), ("2", ["JOCKEY", "REST"]), ("4", ["VENUE", "WEIGHT"])])
    g = dict(f)
    assert rc.skip_top3_all_changes2(g) and g["_skip_bet"] is True
    assert not rc.w_fav_changes3_add_mkt2(dict(f))           # favourite has only 2 changes
    state.update(top=[("1", ["DIST", "SURF", "REST"]), ("2", [])], W=["2"])
    assert not rc.w_fav_changes3_add_mkt2(dict(f)) and not rc.w_fav_changes3_static_same_count_control(dict(f))
    state.update(top=[("1", None), ("2", []), ("4", None)])
    assert not rc.w_fav_changes3_add_mkt2(dict(f)) and not rc.skip_top3_all_changes2(dict(f))
    state["top"] = None
    assert not rc.w_fav_changes3_add_mkt2(dict(f)) and not rc.skip_top3_all_changes2(dict(f))


def test_real_finals_candidate_and_control_fire_together():
    for p in sorted(glob.glob("runtime/final_artifacts/KM-JRA-*-2026112[89]-R*.json"))[:24]:
        f = json.loads(Path(p).read_text())
        if "static_prediction" not in f:
            continue
        a, b = copy.deepcopy(f), copy.deepcopy(f)
        w0 = len(rc._live(f, "W"))
        fa, fb = rc.CANDIDATES[ARMS[0]](a), rc.CANDIDATES[ARMS[1]](b)
        assert fa == fb
        if fa:
            assert len(rc._live(a, "W")) - w0 == len(rc._live(b, "W")) - w0 == 1
