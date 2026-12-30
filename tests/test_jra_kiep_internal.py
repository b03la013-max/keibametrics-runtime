import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime")); sys.path.insert(0, str(ROOT / "runtime/analysis"))
import jra_kiep_internal as K  # noqa: E402
import jra_index_provenance_builder as B  # noqa: E402


def test_metrics_rank_win_auc():
    score = {"1": 3.0, "2": 2.0, "3": 1.0, "4": 0.0}
    t3, win, auc = K.metrics(score, ["1", "2", "3"])
    assert t3 == 2.0 and win == 1.0 and auc == 1.0
    t3, win, auc = K.metrics(score, ["4", "3", "2"])
    assert win == 4.0 and auc == 0.0


def test_split_is_time_ordered_and_fixed():
    assert K.split_of("20261011") == "train" and K.split_of("20261108") == "train"
    assert K.split_of("20261122") == "validation" and K.split_of("20261130") == "holdout"
    assert K.split_of("20261205") == "later"
    ends = [s[2] for s in K.SPLIT]
    assert ends == sorted(ends)


def test_variant_mapping_is_index_local():
    m = {"index_profiles": {"P": {"PRI": {"gate_quality": 0.2, "dash_quality": 0.1}, "HPI": {"gate_quality": 0.3}}}}
    d = K.variant_mapping(m, "PRI", "gate_quality")
    assert "gate_quality" not in d["index_profiles"]["P"]["PRI"]
    assert d["index_profiles"]["P"]["HPI"]["gate_quality"] == 0.3
    s = K.variant_mapping(m, "PRI", "dash_quality", 2.0)
    assert s["index_profiles"]["P"]["PRI"]["dash_quality"] == 0.2
    assert m["index_profiles"]["P"]["PRI"]["dash_quality"] == 0.1  # original untouched


def test_spearman():
    assert abs(K.spearman([1, 2, 3, 4], [10, 20, 30, 40]) - 1) < 1e-9
    assert K.spearman([1, 1, 1], [1, 2, 3]) is None


def test_kiep_pri_candidate_is_frozen():
    spec = K.KIEP_CANDIDATES[0]
    w = K.kiep_weights(spec)
    assert "PRI" not in w and abs(sum(w.values()) - 1) < 1e-5
    parent = B.ZAI_WIN_WEIGHTS["v1.2"]
    # proportional rescale of the parent, nothing fitted
    assert abs(w["HPI"] / w["VMI"] - parent["HPI"] / parent["VMI"]) < 1e-4
    c = K.kiep_candidate(spec)
    assert c["candidate_id"] == "CAND-ZAIW-93232ad53f"
    assert c["formula_sha256"] == "0d8afc6a353e432a141c3218003bb964de1d5e1ab8bbf857070977b387a2cfe8"
    reg = json.loads((ROOT / "runtime/jra_index_research/candidate_registry.json").read_text())
    entry = [x for x in reg["candidates"] if x["candidate_id"] == c["candidate_id"]]
    assert entry and entry[0]["forward_from_race_date"] == "20261205" and entry[0]["weights"] == w
    pre = json.loads((ROOT / spec["prereg"]).read_text())
    assert pre["candidate_id"] == c["candidate_id"] and pre["weights"] == w


def test_kiep_pri_pos_s2_candidate_is_frozen():
    import jra_index_evolution as E
    spec = K.KIEP_S2_CANDIDATES[0]
    c = K.kiep_s2_candidate(spec)
    assert c["candidate_id"] == "CAND-EVO-e9df8fd29a"
    assert c["formula_sha256"] == "7a18c3d334e682ad2393df6696e5cc8c1256473e3c428b492f3040986ce9b2e8"
    reg = json.loads((ROOT / "runtime/jra_index_research/evolution_registry.json").read_text())
    entry = [x for x in reg["candidates"] if x["candidate_id"] == c["candidate_id"]]
    assert entry and entry[0]["forward_from_race_date"] == "20261212"
    assert entry[0]["index_feature_drop"] == {"index": "PRI", "features": ["gate_quality", "dash_quality"]}
    pre = json.loads((ROOT / spec["prereg"]).read_text())
    assert pre["candidate_id"] == c["candidate_id"] and pre["formula_sha256"] == c["formula_sha256"]
    # the drop is PRI-local in every profile; HPI/SSI keep gate/dash
    m = E._mapping(ROOT)
    d = E.apply(m, c)
    for prof, per in d["index_profiles"].items():
        assert "gate_quality" not in (per.get("PRI") or {}) and "dash_quality" not in (per.get("PRI") or {})
        assert per.get("HPI") == m["index_profiles"][prof].get("HPI")
    assert E.zai_weights_for(c) == B.ZAI_WIN_WEIGHTS["v1.2"]
    assert E.zai_weights_for({"stage": "S2_INDEX_FORMULA"}) == B.ZAI_WIN_WEIGHTS["v1.1"]


def test_combo_variant_mapping_drops_together():
    m = {"index_profiles": {"P": {"PRI": {"gate_quality": 0.2, "dash_quality": 0.1, "x": 0.3}}}}
    d = K.variant_mapping(m, "PRI", ("gate_quality", "dash_quality"))
    assert d["index_profiles"]["P"]["PRI"] == {"x": 0.3}


def test_rejected_s3_shape_is_not_reregistered(tmp_path, monkeypatch):
    import jra_index_research as R
    reg = {"profile": "t", "candidates": [
        {"candidate_id": "OLD", "status": "REJECTED", "change": {"type": "ABLATE", "removed": "BWI"},
         "parent_formula_sha256": "P"}]}
    p = tmp_path / "reg.json"
    p.write_text(json.dumps(reg))
    monkeypatch.setattr(R, "registry_path", lambda root: p)
    monkeypatch.setattr(R, "MIN_TRAIN_RACES", 1)
    monkeypatch.setattr(R, "generate_candidates", lambda rows, window: [
        {"candidate_id": "NEW", "change": {"type": "ABLATE", "removed": "BWI"}, "parent_formula_sha256": "P"},
        {"candidate_id": "NEW2", "change": {"type": "ABLATE", "removed": "PRI"}, "parent_formula_sha256": "P"}])
    out = R.register_shadow(tmp_path, [{"race_id": "KM-JRA-TKY-20261011-R01"}, {"race_id": "KM-JRA-TKY-20261206-R01"}])
    ids = [c["candidate_id"] for c in out["candidates"]]
    assert "NEW" not in ids and "NEW2" in ids


def test_weak_index_scope_includes_gci_from_20261216():
    import inspect
    assert inspect.signature(K.run).parameters["targets"].default == ("PRI", "BVI", "GCI")
    # combos stay fixed as registered on 2026-12-09 (no GCI combo was added after looking at results)
    assert set(K.COMBOS) == {"PRI", "BVI"}


def test_kiep_gci_pedsurf_s2_candidate_is_frozen():
    import jra_index_evolution as E
    spec = K.KIEP_S2_CANDIDATES[1]
    assert spec["kiep_name"] == "GCI_PEDSURF"
    c = K.kiep_s2_candidate(spec)
    assert c["candidate_id"] == "CAND-EVO-5791b17de6"
    assert c["formula_sha256"] == "884eed6ee96f2ce95973d138d104e2a94eee2323561f047c2ff6aa5b3c6c1a7f"
    reg = json.loads((ROOT / "runtime/jra_index_research/evolution_registry.json").read_text())
    entry = [x for x in reg["candidates"] if x["candidate_id"] == c["candidate_id"]]
    assert entry and entry[0]["forward_from_race_date"] == "20270104"
    assert entry[0]["index_feature_drop"] == {"index": "GCI", "features": ["pedigree_surface"]}
    pre = json.loads((ROOT / spec["prereg"]).read_text())
    assert pre["candidate_id"] == c["candidate_id"] and pre["formula_sha256"] == c["formula_sha256"]
    # the drop is GCI-local; BVI/CFI keep pedigree_surface, ESTABLISHED GCI is unchanged
    m = E._mapping(ROOT)
    d = E.apply(m, c)
    for prof, per in d["index_profiles"].items():
        assert "pedigree_surface" not in (per.get("GCI") or {})
        for other in ("BVI", "CFI"):
            assert per.get(other) == m["index_profiles"][prof].get(other)
    assert d["index_profiles"]["ESTABLISHED"]["GCI"] == m["index_profiles"]["ESTABLISHED"]["GCI"]
    assert E.zai_weights_for(c) == B.ZAI_WIN_WEIGHTS["v1.2"]
    # the earlier KIEP S2 entry is untouched
    assert K.kiep_s2_candidate(K.KIEP_S2_CANDIDATES[0])["candidate_id"] == "CAND-EVO-e9df8fd29a"
