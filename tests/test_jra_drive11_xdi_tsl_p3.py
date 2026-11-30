"""DRIVE11 recorded challenger (地方/ばんえい Drive 精読 J1, 2026-11-30). NON-PRODUCTION shadow candidate only."""
import copy, glob, json, sys
from pathlib import Path
sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc

ARMS = ["XDI_TSL_ALLDROP_P3", "XDI_MARKET_SAME_COUNT_CONTROL"]


def _final():
    reg = []
    for col, live in (("W", [1]), ("P2", [2, 3]), ("P3", [4, 5])):
        for r in range(1, 10):
            reg.append({"column": col, "runner_id": r, "status": "CORE" if r in live else "EXCLUDED"})
    return {"race_id": "KM-JRA-TST-20261205-R01", "prediction_cutoff": "2026-12-05T10:00:00+09:00",
            "static_prediction": {"ranking": [1, 2, 3, 4, 5, 6, 7, 8, 9]}, "role_registry": reg,
            "pair_dispositions": [{"head": 1, "second": 2, "status": "CORE"}, {"head": 1, "second": 3, "status": "CORE"}],
            "third_dispositions": []}


def _pack(bands, at="2026-12-05T00:30:00Z"):
    return {"sources": [{"source_id": "TSL-FIRST-X", "available_at": at}],
            "runner_features": {str(k): {"external_index_support": {"category": v}} for k, v in bands.items()}}


def test_registered_with_control_and_no_production_effect():
    assert all(k in rc.CANDIDATES for k in ARMS)
    p = json.loads(Path("profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_DRIVE11.json").read_text())
    assert p["production_effect"] == "NONE" and {a["id"] for a in p["arms"]} == set(ARMS)


def test_alldrop_only_roleless_high_bands():
    f = _final()
    pk = _pack({1: "VERY_STRONG", 4: "STRONG", 7: "STRONG", 8: "POSITIVE", 9: "VERY_STRONG"})
    assert rc.xdi_alldrop(f, pk) == ["7", "9"]
    legacy = {"sources": [], "runner_features": {"6": {"expert_support": {"category": "VERY_STRONG"}}}}
    assert rc.xdi_alldrop(f, legacy) == ["6"]


def test_late_source_blocks(tmp_path):
    f = _final()
    d = tmp_path / "runtime/jra_supplemental_packs"
    d.mkdir(parents=True)
    (d / f"{f['race_id']}.json").write_text(json.dumps(_pack({7: "STRONG"}, at="2026-12-05T02:00:00Z")))
    assert rc.supplemental_pack(f, root=tmp_path) is None
    (d / f"{f['race_id']}.json").write_text(json.dumps(_pack({7: "STRONG"})))
    assert rc.supplemental_pack(f, root=tmp_path) is not None


def test_candidate_and_control_same_count(monkeypatch):
    monkeypatch.setattr(rc, "supplemental_pack", lambda f, root=rc.ROOT: _pack({7: "STRONG", 9: "VERY_STRONG"}))
    monkeypatch.setattr(rc, "market_ranking", lambda f, root=rc.ROOT: ["2", "6", "1", "8", "7", "9"])
    a, b = _final(), _final()
    assert rc.xdi_tsl_alldrop_p3(a) and rc.xdi_market_same_count_control(b)
    added = lambda g: sorted({x["runner_id"] for x in g["role_registry"]
                              if x["column"] == "P3" and x["status"] == "PROTECTED"})
    assert added(a) == [7, 9] and added(b) == [6, 8]
    assert {x["third"] for x in a["third_dispositions"]} == {"7", "9"}
    monkeypatch.setattr(rc, "market_ranking", lambda f, root=rc.ROOT: None)
    assert not rc.xdi_tsl_alldrop_p3(_final()) and not rc.xdi_market_same_count_control(_final())


def test_real_finals_fire_together():
    n = 0
    for p in sorted(glob.glob("runtime/final_artifacts/KM-JRA-*-202611*-R*.json")):
        f = json.loads(Path(p).read_text())
        if not (f.get("final_ticket") or {}).get("tickets"):
            continue
        a, b = copy.deepcopy(f), copy.deepcopy(f)
        fa, fb = rc.CANDIDATES[ARMS[0]](a), rc.CANDIDATES[ARMS[1]](b)
        assert fa == fb
        if fa:
            n += 1
            ca = sum(1 for x in a["role_registry"] if x["column"] == "P3" and x["status"] in rc.LIVE)
            cb = sum(1 for x in b["role_registry"] if x["column"] == "P3" and x["status"] in rc.LIVE)
            assert ca == cb
    assert n > 0
