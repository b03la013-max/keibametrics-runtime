"""DRIVE27 recorded challenger (Drive 精読 J1 2026-12-14, n175). NON-PRODUCTION shadow candidate only."""
import collections, copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc
from test_jra_drive16_kansai_young_growth import _final

ARMS = ["ROLE_FORMATION_2X3X4", "PROD_PROPORTIONAL_SAME_COUNT_CONTROL"]


def _with_tickets(n_ex=4, n_tf=20, n_trio=6):
    g = copy.deepcopy(_final())
    for x in g["role_registry"]:                      # W {1,3}, P2 {2,3,4,5}, P3 {4,5,6,7,8}
        if (x["column"], x["runner_id"]) in {("W", 3), ("P2", 4), ("P2", 5), ("P3", 6), ("P3", 7), ("P3", 8)}:
            x["status"] = "CORE"
    tk = []
    for i in range(n_ex):
        tk.append({"bet_type": "EXACTA", "selection": [1, 2 + i], "stake": 100, "mec_tier": "PROTECTION" if i else "CORE"})
    for i in range(n_tf):
        tk.append({"bet_type": "TRIFECTA", "selection": [1, 2, 3 + i], "stake": 100, "mec_tier": "CORE"})
    for i in range(n_trio):
        tk.append({"bet_type": "TRIO", "selection": [1, 2, 3 + i], "stake": 100, "mec_tier": "TAIL"})
    g["final_ticket"] = {"tickets": tk}
    return g


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE27.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-19"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert "n175" in p["adaptation"] and rc.DRIVE27_CAP == 30


def test_formation_shape():
    g = _with_tickets()
    tk = rc.drive27_formation(g)
    ex = [tuple(t["selection"]) for t in tk if t["bet_type"] == "EXACTA"]
    tf = [tuple(t["selection"]) for t in tk if t["bet_type"] == "TRIFECTA"]
    # W top2 by Static = 1,3 ; P2 top3 = 2,3,4 ; P3 top4 = 4,5,6,7
    assert ex == [(1, 2), (1, 3), (1, 4), (3, 2), (3, 4)]
    assert all(len(set(s)) == 3 and s[0] in (1, 3) and s[1] in (2, 3, 4) and s[2] in (4, 5, 6, 7) for s in tf)
    assert len(tk) <= rc.DRIVE27_CAP and all(t["stake"] == 100 for t in tk)


def test_same_count_control_keeps_mix():
    g = _with_tickets()
    n = len(rc.drive27_formation(g))
    ctl = rc.drive27_proportional(g["final_ticket"]["tickets"], n)
    assert len(ctl) == n
    mix = collections.Counter(t["bet_type"] for t in ctl)
    assert abs(mix["TRIFECTA"] - n * 20 / 30) < 1 and abs(mix["EXACTA"] - n * 4 / 30) < 1
    ex = [t for t in ctl if t["bet_type"] == "EXACTA"]
    assert ex[0]["mec_tier"] == "CORE"               # CORE first inside a type
    assert rc.drive27_proportional(g["final_ticket"]["tickets"][:3], n) is None


def test_arms_fire_on_same_races_with_same_count():
    g = _with_tickets()
    a, b = copy.deepcopy(g), copy.deepcopy(g)
    assert rc.CANDIDATES[ARMS[0]](a) and rc.CANDIDATES[ARMS[1]](b)
    assert len(a["_replace_tickets"]) == len(b["_replace_tickets"])
    small = _with_tickets(1, 2, 0)                    # production smaller than the formation -> neither fires
    assert not rc.CANDIDATES[ARMS[0]](copy.deepcopy(small))
    assert not rc.CANDIDATES[ARMS[1]](copy.deepcopy(small))
    none = _with_tickets(); none["final_ticket"] = {"tickets": []}
    assert not rc.CANDIDATES[ARMS[0]](none)


def test_production_final_untouched():
    g = _with_tickets()
    before = copy.deepcopy(g)
    rc.CANDIDATES[ARMS[0]](copy.deepcopy(g))
    rc.CANDIDATES[ARMS[1]](copy.deepcopy(g))
    assert g == before
