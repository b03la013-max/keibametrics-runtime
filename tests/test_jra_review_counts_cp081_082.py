"""Drive 精読 2026-12-29 HQ3_JRA_CP081/CP082：反省会の頭数対照と指数研究の新規反省件数の数え方（記録のみ）。"""
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime/analysis"))
import jra_race_review as R  # noqa: E402
import jra_index_research as IR  # noqa: E402


def _row(n, winner, tied=None):
    r = {"field_size": n, "winner": winner}
    if tied is not None:
        r["winner_tied_static_ranks"] = tied
    return r


def test_dead_heat_winner_is_split_regardless_of_listed_order():
    a = R.size_null([_row(10, {"static_rank": 2, "class": "TOP3_IN"}, [2, 5])])
    b = R.size_null([_row(10, {"static_rank": 5, "class": "RANK4_6"}, [5, 2])])
    assert a["winner_static_top3_observed"] == b["winner_static_top3_observed"] == 0.5
    assert a["legacy_tie_info_unavailable"] == 0


def test_unknown_rank_adds_nothing_to_expected():
    sn = R.size_null([_row(10, {"static_rank": None, "class": "NA"}), _row(12, {"static_rank": 1, "class": "TOP3_IN"})])
    assert sn["paired_races"] == 1 and sn["unresolved_with_field_size"] == 1
    assert sn["winner_static_top3_uniform_expected"] == round(3 / 12, 2)
    assert sn["uniform_expected_all_sized"] == round(3 / 10 + 3 / 12, 2)
    assert sn["winner_static_top3_observed"] == 1


def test_fractional_infinite_and_bool_field_sizes_are_unknown():
    for v in (5.8, math.inf, float("nan"), True, "5.8", -4):
        assert R._field_size({"field_size": v}) is None
    assert R._field_size({"field_size": 12.0}) == 12 and R._field_size({"field_size": " 9 "}) == 9
    sn = R.size_null([_row(math.inf, {"class": "TOP3_IN"}), _row(5.8, {"class": "TOP3_IN"})])
    assert sn["races_with_field_size"] == 0 and sn["winner_static_top3_observed"] is None


def test_rank_beyond_field_is_unresolved_and_legacy_class_rows_still_count():
    sn = R.size_null([_row(8, {"static_rank": 9, "class": "RANK7P"}), _row(8, {"class": "RANK4_6"}),
                      _row(8, {"class": "TOP3_OUT"})])
    assert sn["paired_races"] == 2 and sn["winner_static_top3_observed"] == 1
    assert sn["legacy_tie_info_unavailable"] == 3


def test_ledger_row_keeps_tied_winner_ranks():
    base = {"race_id": "A", "date": "2026-12-27", "venue": "中山", "condition_key": "c", "band_key": "b",
            "state_class": "PREDICTED", "w_count": 3, "field_size": 14, "second": {}, "third": {},
            "weakness_types": [], "investment": 0, "payout": 0, "pfs": None}
    tied = {**base, "winner": {"horse_no": "3", "static_rank": 2, "tied": [{"static_rank": 2}, {"static_rank": 7}]}}
    assert R.ledger_row(tied)["winner_tied_static_ranks"] == [2, 7]
    assert R.ledger_row({**base, "winner": {}})["winner_tied_static_ranks"] is None


def test_run_all_counts_only_newly_written_reflections(tmp_path, monkeypatch):
    fa = tmp_path / "runtime/final_artifacts"
    fa.mkdir(parents=True)
    for rid in ("KM-JRA-TOK-20261205-R01", "KM-JRA-TOK-20261205-R02", "KM-JRA-TOK-20261205-R03"):
        (fa / f"{rid}.json").write_text(json.dumps({"race_id": rid}))
    refl = tmp_path / IR.OUT / "reflection"
    refl.mkdir(parents=True)
    (refl / "KM-JRA-TOK-20261205-R01.json").write_text(json.dumps({"race_id": "KM-JRA-TOK-20261205-R01"}))

    def fake_reflect(root, fp):
        rid = json.loads(Path(fp).read_text())["race_id"]
        out = root / IR.OUT / "reflection" / f"{rid}.json"
        if out.exists():
            return json.loads(out.read_text())
        if rid.endswith("R03"):
            return None
        out.write_text(json.dumps({"race_id": rid}))
        return {"race_id": rid}

    monkeypatch.setattr(IR, "reflect_one", fake_reflect)
    for name in ("manifest", "analyze", "walkforward", "evaluate_forward"):
        monkeypatch.setattr(IR, name, lambda *a, **k: {"pooled": {}})
    monkeypatch.setattr(IR, "register_shadow", lambda *a, **k: {"candidates": []})
    monkeypatch.setattr(IR, "load_reflections", lambda root: [json.loads(p.read_text()) for p in sorted(refl.glob("*.json"))])
    monkeypatch.setitem(sys.modules, "jra_index_evolution", type(sys)("jra_index_evolution"))
    s = IR.run_all(tmp_path, None, False)
    assert s["reflected_races"] == 2
    assert s["new_reflections"] == 1 and s["reused_reflections"] == 1 and s["unreflected_inputs"] == 1
    s2 = IR.run_all(tmp_path, None, False)
    assert s2["new_reflections"] == 0 and s2["reused_reflections"] == 2
