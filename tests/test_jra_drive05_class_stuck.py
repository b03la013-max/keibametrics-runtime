"""DRIVE05 recorded challenger (地方/ばんえい Drive 精読 J1, 2026-11-30). NON-PRODUCTION shadow candidate only."""
import copy, glob, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

ARMS = ["NO_HEAD_CLASS_STUCK", "NO_HEAD_CLASS_STUCK_SAME_COUNT_CONTROL"]


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_DRIVE05.json").read_text())
    assert p["production_effect"] == "NONE" and {a["id"] for a in p["arms"]} == set(ARMS)


def test_class_code_and_stuck():
    assert rc.class_code("牝1勝クラス") == "C1" and rc.class_code("有松特別 2勝ク") == "C2"
    assert rc.class_code("未勝利") == "MAIDEN" and rc.class_code("障害未勝利") is None
    assert rc.class_code("新馬") is None and rc.class_code("チャレンジC GⅢ") == "OPEN"
    ctx = {"race_class": "1勝クラス"}
    runs = lambda *fs: {"recent_runs": [{"race_class_text": t, "finish": n} for t, n in fs]}
    assert rc.class_stuck(ctx, runs(("1勝クラス", 2), ("牝1勝クラス", 3), ("未勝利", 1)))
    assert not rc.class_stuck(ctx, runs(("1勝クラス", 2), ("1勝クラス", 1), ("1勝クラス", 3)))
    assert not rc.class_stuck(ctx, runs(("1勝クラス", 2), ("2勝クラス", 3)))
    assert not rc.class_stuck({"race_class": "新馬"}, runs(("新馬", 2), ("新馬", 3)))


def _final(tickets):
    return {"final_ticket": {"tickets": tickets}}


def test_filters_only_ordered_tickets_and_control_drops_same_count(monkeypatch):
    stuck_runs = {"recent_runs": [{"race_class_text": "1勝クラス", "finish": 2}, {"race_class_text": "1勝クラス", "finish": 3}]}
    runners = {"3": stuck_runs, "5": {"recent_runs": []}, "7": {"recent_runs": []}}
    monkeypatch.setattr(rc, "race_card", lambda f: ({"race_class": "1勝クラス"}, runners))
    tk = [{"bet_type": "EXACTA", "selection": [3, 5], "mec_tier": "CORE"},
          {"bet_type": "TRIFECTA", "selection": [3, 5, 7], "mec_tier": "CORE"},
          {"bet_type": "TRIO", "selection": [3, 5, 7], "mec_tier": "CORE"},
          {"bet_type": "EXACTA", "selection": [5, 3], "mec_tier": "CORE"},
          {"bet_type": "TRIFECTA", "selection": [5, 7, 3], "mec_tier": "TAIL"},
          {"bet_type": "TRIFECTA", "selection": [7, 5, 3], "mec_tier": "CORE"}]
    a, b = _final(copy.deepcopy(tk)), _final(copy.deepcopy(tk))
    assert rc.no_head_class_stuck(a) and rc.no_head_class_stuck_same_count_control(b)
    assert [t["selection"] for t in a["_replace_tickets"]] == [[3, 5, 7], [5, 3], [5, 7, 3], [7, 5, 3]]
    assert len(b["_replace_tickets"]) == len(a["_replace_tickets"]) == 4
    assert [5, 7, 3] not in [t["selection"] for t in b["_replace_tickets"]]   # non-CORE first
    assert all(t["selection"][0] == 3 for t in b["_replace_tickets"] if t["bet_type"] != "TRIO"
               and t["selection"] not in ([5, 3],))
    none = _final([t for t in tk if t["selection"][0] != 3 or t["bet_type"] == "TRIO"])
    assert not rc.no_head_class_stuck(none) and not rc.no_head_class_stuck_same_count_control(copy.deepcopy(none))
    monkeypatch.setattr(rc, "race_card", lambda f: None)
    assert not rc.no_head_class_stuck(_final(copy.deepcopy(tk)))


def test_real_finals_fire_together_and_keep_trio():
    for p in sorted(glob.glob("runtime/final_artifacts/KM-JRA-*-2026112[89]-R*.json"))[:24]:
        f = json.loads(Path(p).read_text())
        if not (f.get("final_ticket") or {}).get("tickets"):
            continue
        a, b = copy.deepcopy(f), copy.deepcopy(f)
        fa, fb = rc.CANDIDATES[ARMS[0]](a), rc.CANDIDATES[ARMS[1]](b)
        assert fa == fb
        if fa:
            trio = sum(1 for t in f["final_ticket"]["tickets"] if t.get("bet_type") == "TRIO")
            assert sum(1 for t in a["_replace_tickets"] if t.get("bet_type") == "TRIO") == trio
            assert f["final_ticket"] == json.loads(Path(p).read_text())["final_ticket"]  # Production untouched
