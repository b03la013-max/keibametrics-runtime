"""Drive 精読 HQ3_LOCAL_CP038（L43Red）：改訂結果票の所在監査は「所在」だけで、学習採用数ではない。
No original receipts, private keys, or network. All records are synthetic."""

import json
from datetime import datetime, timezone
from pathlib import Path
import pytest
from runtime.local_autopilot import daily_audit, formal_rakuten as fr

CUT = datetime(2026, 12, 23, 5, 0, tzinfo=timezone.utc)


def make(p, scenario, day="2026-12-22", key="MIZ_01"):
    f = p / day / "formal" / (key + ".result_receipt.json")
    newer = f.parent / "rev2" / f.name
    newer.parent.mkdir(parents=True, exist_ok=True)
    if scenario == "rev_directory":
        newer.mkdir()
    else:
        newer.write_text("{}")
    if scenario == "root_directory":
        f.mkdir()
    elif scenario == "link":
        f.symlink_to(newer)
    elif scenario != "none":
        state = {"race_id": "target" if scenario == "self" else "earlier"}
        stamp = CUT.isoformat() if scenario == "late" else "2026-12-22T05:00:00Z"
        artifact = {
            "automatic_next_race_learning_state": state,
            "review_completed_at": stamp,
        }
        data = {
            "receipt": {"status": "FAIL" if scenario == "bad" else "PASS"},
            "artifact": artifact,
        }
        f.write_text("{" if scenario == "broken" else json.dumps(data))
    return p / "2026-12-23"


@pytest.mark.parametrize(
    "case,n",
    [("none", 0), ("eligible", 1), ("self", 0), ("late", 0), ("bad", 0), ("broken", 0)],
)
def test_paths_identical_different_reader(tmp_path, case, n):
    out = make(tmp_path, case)
    seen = fr.prior_learning_states(out, "target", CUT)
    assert len(seen) == n
    a = fr.learning_reader_audit(out, out.name)
    assert a["root_read_instead"] == int(case != "none")
    assert a["not_read"] == int(case == "none")
    assert a["basis"] == "PATH_ONLY" and a["eligible_count"] is None
    assert a["races"][0]["learning_observed"] is None


@pytest.mark.parametrize(
    "case,day,key",
    [
        ("rev_directory", "2026-12-22", "MIZ_01"),
        ("root_directory", "2026-12-22", "MIZ_01"),
        ("link", "2026-12-22", "MIZ_01"),
        ("eligible", "2026-11-31", "MIZ_01"),
        ("eligible", "2026-12-20-old", "MIZ_01"),
        ("eligible", "2026-12-22", "TEMP"),
    ],
)
def test_invalid_path(tmp_path, case, day, key):
    out = make(tmp_path, case, day, key)
    r = fr.learning_reader_audit(out, out.name)
    assert r["invalid_paths"] == 1
    assert (r["rev2_receipts"], r["root_read_instead"], r["not_read"]) == (0, 0, 0)


def test_not_a_receipt_parser(tmp_path, monkeypatch):
    out = make(tmp_path, "eligible")

    def nope(*args, **kwargs):
        raise AssertionError("content access")

    monkeypatch.setattr(Path, "read_bytes", nope)
    monkeypatch.setattr(Path, "read_text", nope)
    monkeypatch.setattr(Path, "open", nope)
    assert fr.learning_reader_audit(out, out.name)["root_read_instead"] == 1


def test_cumulative_is_not_single_day(tmp_path):
    for j in range(1, 4):
        for i in range(1, 12):
            out = make(tmp_path, "none", day=f"2026-12-0{j}", key=f"MIZ_{i:02d}")
    make(tmp_path, "eligible", day="2026-12-24")
    a = daily_audit.audit(out, races={})
    r = a["learning_reader_audit"]
    assert r["rev2_receipts"] == 33 and r["until"] == out.name
    assert r["omitted_rows"] == 3 and len(r["races"]) == 30
    assert r["races"][-1]["day"] == "2026-12-03" and a["evidence_only"]
    assert "学習への採用件数は未確認" in daily_audit.md(a)
