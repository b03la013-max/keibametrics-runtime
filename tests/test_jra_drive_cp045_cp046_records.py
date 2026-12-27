"""Drive 精読 2026-12-27 19時台（中央版）：Astra HQ3_JRA_CP045 / CP046 の記録修正 3件（NON-PRODUCTION, 記録のみ）。

n491 (CP045 J46): 配信台帳が日別診断行 `<date>:ALL` を1競走として数えていた → 診断として分け、競走数に入れない。
n492 (CP045 J47): DRIVE43 の許容順（top3_orders）が列全体・順位群・finish_order と両立しない場合は保留
                  （FINISH_ORDER_INVALID）。n489 の「許容順のいずれかで1回」を広げない。
n493 (CP046 J50): KAG 統治の P0 集計が既定の重要度で数えていた → 明細に記録された重要度で数え、
                  違い（recorded_differences）と再生成で消えた旧 P0（previous_p0_unresolved）を残す。
"""
import datetime as dt
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime/analysis"))
sys.path.insert(0, str(ROOT / "tests"))
import jra_delivery_ledger as L  # noqa: E402
import jra_governance_review as G  # noqa: E402
import jra_role_candidate_replay as rc  # noqa: E402
from test_jra_drive43_deadheat_cp044 import OK, _final, _off  # noqa: E402


# ---- n491 delivery ledger -------------------------------------------------
def _status(tmp, date, races):
    p = tmp / "runtime/jra_race_day_status"
    p.mkdir(parents=True, exist_ok=True)
    (p / f"{date}.json").write_text(json.dumps({"race_date": date, "races": races}))


def test_day_diagnostic_row_is_not_a_race(tmp_path, monkeypatch):
    monkeypatch.setattr(L, "ROOT", tmp_path)
    monkeypatch.setattr(L, "OUT", tmp_path / "out")
    _status(tmp_path, "2026-12-27", [{"race_id": "2026-12-27:ALL", "state": "DONE"}])
    out = L.build("2026-12-27", fetch=lambda since: pytest.fail("no races, no fetch"))
    assert out["summary"]["races"] == 0
    assert out["day_diagnostics"][0]["race_id"] == "2026-12-27:ALL"


@pytest.mark.parametrize("rid", ["KM-JRA-HSN-20261226-R01", "KM-JRA-HSN-20261227-R13", "2026-12-26:ALL"])
def test_cross_day_or_invalid_ids_stop(tmp_path, monkeypatch, rid):
    monkeypatch.setattr(L, "ROOT", tmp_path)
    monkeypatch.setattr(L, "OUT", tmp_path / "out")
    _status(tmp_path, "2026-12-27", [{"race_id": rid}])
    with pytest.raises(ValueError):
        L.build("2026-12-27", fetch=lambda since: [])


def test_existing_status_files_still_build(tmp_path, monkeypatch):
    monkeypatch.setattr(L, "OUT", tmp_path)
    for f in sorted((ROOT / "runtime/jra_race_day_status").glob("*.json")):
        L.build(f.stem, fetch=lambda since: [])


# ---- n492 DRIVE43 order guard ---------------------------------------------
def _off2(fo, orders, groups=None, dead_heat=None):
    o = _off(fo, orders)
    if groups is not None:
        o["finish_groups"] = groups
    if dead_heat is not None:
        o["dead_heat"] = dead_heat
    return o


def test_consistent_tie_is_accepted():
    g = [{"finish": 1, "horse_numbers": [1]}, {"finish": 2, "horse_numbers": [2, 3]}]
    off = _off2([1, 2, 3], [[1, 2, 3], [1, 3, 2]], g, True)
    assert rc._d43_orders_disagree(off, _final()) is False
    assert rc.drive43_forward_exclusion(_final(), off, OK) is None


def test_incompatible_orders_are_held():
    # column 2 {2,3} and column 3 {3,4} overlap without being the same tie block
    off = _off2([1, 2, 3], [[1, 2, 3], [1, 3, 4]])
    assert rc._d43_orders_disagree(off, _final()) is True
    assert rc.drive43_forward_exclusion(_final(), off, OK) == "FINISH_ORDER_INVALID"


def test_orders_contradicting_groups_are_held():
    g = [{"finish": i, "horse_numbers": [i]} for i in (1, 2, 3)]
    off = _off2([1, 2, 3], [[1, 2, 3], [2, 1, 3]], g, True)
    assert rc._d43_orders_disagree(off, _final()) is True


def test_no_orders_unchanged():
    assert rc._d43_orders_disagree(_off([1, 2, 3]), _final()) is False


# ---- n493 governance P0 by recorded severity ------------------------------
def _write_final(tmp, rid, freeze):
    (tmp / "runtime/final_artifacts").mkdir(parents=True, exist_ok=True)
    (tmp / "runtime/results").mkdir(parents=True, exist_ok=True)
    (tmp / f"runtime/final_artifacts/{rid}.json").write_text(json.dumps({
        "sha256": "s", "scheduled_post_at": "2026-11-28T10:05:00+09:00", "final_freeze_timestamp": freeze,
        "final_prediction_package": {"ranking": ["1"], "roles": {"1": ["W"]}},
        "final_ticket": {"no_bet": True, "tickets": []}}))
    (tmp / f"runtime/results/{rid}.json").write_text(json.dumps({
        "official_result": {"top3": ["1", "2", "3"]}, "settlement": {"effective_investment": 0, "total_payout": 0}}))


def test_previous_p0_that_disappears_stays_unresolved(tmp_path):
    rid = "KM-JRA-TKY-20261128-R04"
    _write_final(tmp_path, rid, "2026-11-28T01:10:00+00:00")  # after post -> FREEZE_AFTER_POST (P0)
    first = G.day(tmp_path, "2026-11-28")
    p0_first = first["summary"]["p0"]
    assert p0_first >= 2 and "review_reconciliation" not in first
    gov = tmp_path / "runtime/jra_governance"
    gov.mkdir(parents=True, exist_ok=True)
    (gov / "2026-11-28.json").write_text(json.dumps(first))
    _write_final(tmp_path, rid, "2026-11-28T00:00:00+00:00")  # rebuilt row no longer emits the P0
    second = G.day(tmp_path, "2026-11-28")
    assert second["summary"]["p0"] == p0_first - 1  # summary follows the rows actually written
    open_ = second["review_reconciliation"]["previous_p0_unresolved"]
    assert {"race_id": rid, "code": "FREEZE_AFTER_POST"} in open_


def test_existing_governance_files_classify(tmp_path):
    n = 0
    for f in sorted((ROOT / "runtime/jra_governance").glob("*.json")):
        for r in json.loads(f.read_text()).get("races") or []:
            for c in r.get("challenges") or []:
                assert c["code"] in G.SEVERITY and c["severity"] in ("P0", "P1", "P2")
                assert c["layer"] == G.LAYER[c["code"]]
                n += 1
    assert n > 0


def test_governance_scratch_stays_in_requested_root(tmp_path, monkeypatch):
    # Bind BOTH locations under pytest tmp_path, even on the broken version.
    module_root = tmp_path / "module"
    configured = module_root / "runtime/jra_governance"
    configured.mkdir(parents=True)
    monkeypatch.setattr(G, "ROOT", module_root)
    monkeypatch.setattr(G, "OUT", configured)
    date = "2026-11-28"
    target = configured / f"{date}.json"
    sentinel = b'{"races": [], "session_review": {"by": "saved"}}\n'
    target.write_bytes(sentinel)
    alternate = tmp_path / "run"
    rid = "KM-JRA-TKY-20261128-R04"
    _write_final(alternate, rid, "2026-11-28T01:10:00+00:00")
    before = G.day(alternate, date)
    assert target.read_bytes() == sentinel
    assert before["summary"]["races"] == 1
    alt_file = alternate / "runtime/jra_governance" / f"{date}.json"
    assert json.loads(alt_file.read_text()) == before
    _write_final(alternate, rid, "2026-11-28T00:00:00+00:00")
    for _ in range(2):
        after = G.day(alternate, date)
        assert after["summary"]["p0"] == before["summary"]["p0"] - 1
        assert {"race_id": rid, "code": "FREEZE_AFTER_POST"} in (
            after["review_reconciliation"]["previous_p0_unresolved"])
        assert json.loads(alt_file.read_text()) == after
        assert target.read_bytes() == sentinel
    assert G.day(module_root, date)["session_review"] == {"by": "saved"}


def test_governance_missing_external_tree_does_not_create_output(tmp_path, monkeypatch):
    canonical = tmp_path / "default" / "runtime/jra_governance"
    monkeypatch.setattr(G, "OUT", canonical)
    out = G.day(tmp_path / "input", "2026-11-28")
    assert out["summary"]["races"] == 0
    assert not canonical.exists()
    assert (tmp_path / "input/runtime/jra_governance/2026-11-28.json").is_file()
