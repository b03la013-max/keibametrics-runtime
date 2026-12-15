"""DRIVE35 recorded challenger (Drive 精読 J1 2026-12-15, n198 W=P2 重複). NON-PRODUCTION shadow candidate only."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc
from test_jra_drive27_role_formation import _with_tickets

ARMS = ["WP2_DUP_P3_SECONDS", "MARKET_TOP3_SAME_SHAPE_CONTROL"]
MK = ["9", "8", "7", "1", "2", "3"]


def _dup():
    g = _with_tickets()                                # W {1,3}, P2 {2,3,4,5}, P3 {4,5,6,7,8}
    for x in g["role_registry"]:
        if x["column"] == "P2" and str(x["runner_id"]) != "3":
            x["status"] = "EXCLUDED"                   # P2 {3} is inside W -> W=P2 duplication
    return g


def _mk(monkeypatch, mk=MK):
    monkeypatch.setattr(rc, "market_ranking", lambda f, root=rc.ROOT: list(mk) if mk else None)


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE35.json").read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert {a["id"] for a in p["arms"]} == set(ARMS)
    assert p["first_eligible_card"] == "2026-12-19"
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert "n198" in p["adaptation"]


def test_dup_detection():
    assert not rc.drive35_dup(_with_tickets())         # P2 has 2, 4, 5 outside W
    assert rc.drive35_dup(_dup())


def test_candidate_shape(monkeypatch):
    _mk(monkeypatch)
    g = _dup()
    tk = rc.drive35_tickets(g)
    h = rc._static_sorted(g, rc._live(g, "W"))[0]
    a, b = [x for x in rc._static_sorted(g, rc._live(g, "P3")) if x != h][:2]
    sel = {(t["bet_type"], tuple(t["selection"])) for t in tk}
    H, A, B = int(h), int(a), int(b)
    assert sel == {("EXACTA", (H, A)), ("EXACTA", (H, B)), ("TRIFECTA", (H, A, B)), ("TRIFECTA", (H, B, A))}
    assert all(t["stake"] == 100 for t in tk)


def test_control_same_shape_on_market(monkeypatch):
    _mk(monkeypatch)
    a, b = _dup(), _dup()
    assert rc.CANDIDATES[ARMS[0]](a) and rc.CANDIDATES[ARMS[1]](b)
    assert len(a["_replace_tickets"]) == len(b["_replace_tickets"]) == 4
    sel = {(t["bet_type"], tuple(t["selection"])) for t in b["_replace_tickets"]}
    assert sel == {("EXACTA", (9, 8)), ("EXACTA", (9, 7)), ("TRIFECTA", (9, 8, 7)), ("TRIFECTA", (9, 7, 8))}


def test_no_fire_without_dup_market_or_production(monkeypatch):
    _mk(monkeypatch)
    assert not rc.CANDIDATES[ARMS[0]](_with_tickets()) and not rc.CANDIDATES[ARMS[1]](_with_tickets())
    g = _dup()
    g["final_ticket"]["tickets"] = []                 # no-bet FINAL: not an arm, recorded by freeze as drive35_nobet
    assert not rc.CANDIDATES[ARMS[0]](copy.deepcopy(g))
    assert rc.drive35_pair(g) is not None
    _mk(monkeypatch, None)
    assert rc.drive35_pair(_dup()) is None
    assert not rc.CANDIDATES[ARMS[0]](_dup()) and not rc.CANDIDATES[ARMS[1]](_dup())


def test_freeze_records_nobet_layer(monkeypatch, tmp_path):
    _mk(monkeypatch)
    g = _dup()
    g["final_ticket"] = {"tickets": [], "bet_type_dispositions": [{"reason": "PAPER information gate"}]}
    g.update(race_id="KM-JRA-TOK-20991231-R01", scheduled_post_at="2099-12-31T15:00:00+09:00", sha256="x")
    d = tmp_path / "runtime/final_artifacts"
    d.mkdir(parents=True)
    (d / "KM-JRA-TOK-20991231-R01.json").write_text(json.dumps(g))
    monkeypatch.setattr(rc, "authority_noninterference", lambda final, candidates=None: {"status": "SKIPPED_IN_TEST"})
    made = rc.freeze_forward("20991231", root=tmp_path)
    assert made == ["KM-JRA-TOK-20991231-R01"]
    pre = json.loads((tmp_path / rc.FWD / made[0] / "pre_result.json").read_text())
    d35 = pre["drive35_nobet"]
    assert set(d35) == set(ARMS) and len(d35[ARMS[0]]) == len(d35[ARMS[1]]) == 4
    assert pre["arms"][ARMS[0]] is None              # arms stay for purchased FINALs only


def test_production_final_untouched(monkeypatch):
    _mk(monkeypatch)
    g = _dup()
    before = copy.deepcopy(g)
    rc.CANDIDATES[ARMS[0]](copy.deepcopy(g))
    rc.CANDIDATES[ARMS[1]](copy.deepcopy(g))
    rc.drive35_pair(g)
    assert g == before
