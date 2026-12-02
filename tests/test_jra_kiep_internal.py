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
