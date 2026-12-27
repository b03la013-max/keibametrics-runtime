"""HQ3_JRA_CP051（Drive 精読 n500）：jra_pack_timing.day_first_tsl の当日最初の TSL 取込み時刻。

Astra j57_cases.py（J57Base 5b0531a4 + J57Fix dc685220）を tests へ移したもの。架空の小さな git 履歴だけで動く。
- 空白・タブの違う "source_id" 表記の最初の記録を飛ばさない（遅い方を採ると TSL_SKIPPED が UNPUBLISHED に軽く見える）
- 浅い複製・検索失敗・コミット時刻の逆転・時差なし時刻は判定不能（None、呼び出し側は P0 のまま）
- 分割・曖昧な表記は保留（None）。不正な時刻を後続の時刻で補わない
記録のみ。本番の式・重み・券面は変えない。
"""

import json
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "runtime/analysis"))
import jra_governance_review as G
import jra_pack_timing as T

D = "20261206"
R = "KM-JRA-ABC-20261206-R01"
M = "KM-JRA-ABC-20261206-R03"


def cmd(root, *args, time="2026-12-06T09:05:00+09:00"):
    import os

    env = dict(
        os.environ,
        GIT_AUTHOR_NAME="fixture",
        GIT_AUTHOR_EMAIL="fixture@local.invalid",
        GIT_COMMITTER_NAME="fixture",
        GIT_COMMITTER_EMAIL="fixture@local.invalid",
        GIT_AUTHOR_DATE=time,
        GIT_COMMITTER_DATE=time,
    )
    subprocess.run(
        ["git", "-C", str(root), *args], env=env, capture_output=True, check=True
    )


def put(root, rid, has, compact=False):
    p = root / T.PACK_REL / (rid + ".json")
    p.parent.mkdir(parents=True, exist_ok=True)
    s = ["BLOODB-A", "KEIBABOOK-B"] + (["TSL-TEST"] if has else [])
    p.write_text(
        json.dumps(
            dict(
                race_id=rid,
                pack_sha256="test-" + rid,
                sources=[dict(source_id=i) for i in s],
            ),
            separators=(",", ":") if compact else None,
        )
    )
    cmd(root, "add", str(p))


def history(root, compact=False):
    root.mkdir()
    cmd(root, "init", "-q")
    put(root, R, False)
    put(root, M, True, compact)
    cmd(root, "commit", "-qm", "first")
    put(root, "KM-JRA-ABC-20261206-R04", True)
    cmd(root, "commit", "-qm", "another", time="2026-12-06T09:40:00+09:00")


def moment(s):
    return dict(final_prediction_package=dict(orchestration_ref=dict(created_at=s)))


def test_compact_prior(tmp_path):
    root = tmp_path / "local"
    history(root, True)
    assert T.tsl_timing(R, moment("2026-12-06T09:20:00+09:00"), root) == T.TSL_SKIPPED


@pytest.mark.parametrize("val", ["2026-12-06T00:01:00", "2026-12-06", "20261206"])
def test_unknown_offset(tmp_path, val):
    p = tmp_path / "local"
    history(p)
    assert T.tsl_timing(R, moment(val), p) is None


def test_invalid_earlier_timestamp():
    v = moment("invalid")
    v["final_freeze_timestamp"] = "2026-12-06T00:11:00Z"
    assert T.pack_attach_time(v) is None


def test_known_utc(tmp_path):
    root = tmp_path / "local"
    history(root)
    for s in (
        "2026-12-06T09:06:00+09:00",
        "2026-12-06T00:06:00Z",
        "2026-12-05T22:06:00-02:00",
    ):
        assert T.tsl_timing(R, moment(s), root) == T.TSL_SKIPPED
    assert T.tsl_timing(R, moment("2026-12-06T00:02:00Z"), root) == T.TSL_UNPUBLISHED
    assert T.tsl_timing(R, moment("2026-12-06T00:05:00Z"), root) == T.TSL_SKIPPED


def test_truncated_history(tmp_path):
    p = tmp_path / "origin"
    history(p)
    q = tmp_path / "slice"
    cmd(tmp_path, "clone", "-q", "--no-local", "--depth", "1", str(p), str(q))
    assert (q / ".git/shallow").exists()
    assert T.day_first_tsl(q, D) is None


def test_search_failed(tmp_path, monkeypatch):
    root = tmp_path / "origin"
    history(root)
    original = T._git
    seen = []

    def fail_first(r, *args):
        if args[0] == "grep" and not seen:
            seen.append(True)
            return None
        return original(r, *args)

    monkeypatch.setattr(T, "_git", fail_first)
    assert T.day_first_tsl(root, D) is None
    assert seen


def test_classifier(tmp_path):
    root = tmp_path / "local"
    history(root, True)
    data = moment("2026-12-06T09:20:00+09:00")
    data["final_prediction_package"].update(
        ranking=["1", "2", "3"], roles={"1": ["W"], "2": ["P2"], "3": ["P3"]}
    )
    data.update(
        final_ticket=dict(no_bet=True, tickets=[]),
        scheduled_post_at="2026-12-06T10:10:00+09:00",
        final_freeze_timestamp="2026-12-06T09:30:00+09:00",
        execution_stage_manifest={
            "SUPPLEMENTAL_EVIDENCE_PACK_VERIFIED": {"pack_sha256": "test-" + R}
        },
    )
    for n, v in [
        ("final_artifacts", data),
        (
            "results",
            {
                "official_result": {"top3": ["1", "2", "3"]},
                "settlement": {"effective_investment": 0, "total_payout": 0},
            },
        ),
    ]:
        p = root / "runtime" / n / (R + ".json")
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(v))
    rec = G.challenges(root, R)
    assert rec and any(
        z["code"] == "PAID_SOURCE_MISSING_IN_PACK" and z["severity"] == "P0"
        for z in rec["challenges"]
    )

def test_inverted_clock(tmp_path):
    p = tmp_path / "local"
    history(p)
    put(p, "KM-JRA-ABC-20261206-R05", True)
    cmd(p, "commit", "-qm", "backwards", time="2026-12-06T08:50:00+09:00")
    assert T.day_first_tsl(p, D) is None


@pytest.mark.parametrize("layout", ["tab", "space", "split"])
def test_layouts(tmp_path, layout):
    p = tmp_path / "local"
    p.mkdir()
    cmd(p, "init", "-q")
    put(p, M, True)
    path = p / T.PACK_REL / (M + ".json")
    sep = {"tab": "\t:\t", "space": "  :   ", "split": " :\n  "}[layout]
    path.write_text(path.read_text().replace('"source_id": ', '"source_id"' + sep))
    cmd(p, "add", str(path))
    cmd(p, "commit", "-qm", "one")
    put(p, "KM-JRA-ABC-20261206-R05", True)
    cmd(p, "commit", "-qm", "later", time="2026-12-06T10:55:00+09:00")
    verdict = T.tsl_timing(R, moment("2026-12-06T00:06:00Z"), p)
    assert verdict == (None if layout == "split" else T.TSL_SKIPPED)


def test_no_valid_day(tmp_path):
    assert T.day_first_tsl(tmp_path, "20261206x") is None


def test_source_time_only():
    v = dict(temporal_audit=dict(source_freeze_at="2026-12-06T09:27:00+09:00"))
    assert T.pack_attach_time(v) == T._ts("2026-12-06T00:27:00Z")
