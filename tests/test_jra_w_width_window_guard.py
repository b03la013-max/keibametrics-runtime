"""W width adoption window guard (record only; Drive 精読 HQ3_JRA_CP032 2026-12-26, 中央版精読タスク).

Astra CP032 found that ``jra_w_width_adoption.in_force`` treats a ROLLED_BACK record whose
``effective_until`` is missing, empty or unparsable as an open-ended adoption (fail-open). The live
record (#865) is well formed, so Production behaviour is unchanged. This test keeps the live record
honest in CI: a closed adoption must carry a tz-aware upper bound after its start, and no request at
or after that bound may be in force. Production code, formulas, tickets and the 60-point limit are
not touched.
"""
from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))
import jra_w_width_adoption as W  # noqa: E402


def _t(value):
    try:
        t = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None
    return t if t.tzinfo else None


def window_problem(record):
    """None if the adoption window is closed-and-valid or open-and-active; otherwise a reason code."""
    start = _t(record.get("effective_from"))
    if start is None:
        return "FROM_INVALID"
    closed = record.get("status") == "ROLLED_BACK" or record.get("effective_until") not in (None,)
    if not closed:
        return None
    until = _t(record.get("effective_until"))
    if until is None:
        return "UNTIL_INVALID"
    if until <= start:
        return "UNTIL_NOT_AFTER_FROM"
    return None


def _live():
    return json.loads((ROOT / W.RECORD_PATH).read_text(encoding="utf-8"))


def test_live_record_window_is_valid():
    rec = _live()
    assert rec["profile"] == W.PROFILE and rec["arm"] == W.ARM
    assert window_problem(rec) is None


def test_live_rollback_does_not_survive_its_bound():
    rec = _live()
    if rec.get("status") != "ROLLED_BACK":
        return
    req = {"family_id": "JRA", "aki_column_selection": {}}
    until = rec["effective_until"]
    assert W.in_force(req | {"prediction_cutoff": until}, ROOT) is False
    assert W.in_force(req | {"prediction_cutoff": "2026-12-27T15:35:00+09:00"}, ROOT) is False
    assert W.in_force(req | {"prediction_cutoff": "2026-12-27T15:35:00"}, ROOT) is False


def test_guard_flags_fail_open_shapes():
    base = {"effective_from": "2026-12-08T00:00:00+09:00", "status": "ROLLED_BACK"}
    for until in (None, "", "unknown", "2026-12-27T00:00:00"):
        assert window_problem(base | {"effective_until": until}) == "UNTIL_INVALID"
    assert window_problem(base) == "UNTIL_INVALID"
    assert window_problem(base | {"effective_until": "2026-12-08T00:00:00+09:00"}) == "UNTIL_NOT_AFTER_FROM"
    assert window_problem(base | {"effective_until": "2026-12-27T00:00:00+09:00"}) is None
    active = {"effective_from": "2026-12-08T00:00:00+09:00", "status": "PRODUCTION_ADOPTED"}
    assert window_problem(active) is None
    assert window_problem(active | {"effective_until": "bad"}) == "UNTIL_INVALID"
