"""TSL timing (structural vs skipped) and 'the pack the FINAL consumed' (weekday review 2026-12-02 P0)."""
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime/analysis"))
import jra_pack_timing as T  # noqa: E402
import jra_governance_review as G  # noqa: E402
import jra_race_review as R  # noqa: E402

D8 = "20261206"
R1, R2 = f"KM-JRA-TKY-{D8}-R01", f"KM-JRA-TKY-{D8}-R02"


def _git(root, *a, when=None):
    env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t",
               GIT_COMMITTER_EMAIL="t@t")
    if when:
        env.update(GIT_AUTHOR_DATE=when, GIT_COMMITTER_DATE=when)
    subprocess.run(["git", "-C", str(root), *a], check=True, capture_output=True, env=env)


def _pack(root, rid, sources, sha):
    p = root / "runtime/jra_supplemental_packs" / f"{rid}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"race_id": rid, "pack_sha256": sha,
                             "sources": [{"source_id": s, "available_at": "2026-12-05T23:00:00Z"} for s in sources]},
                            indent=1))


def _final(root, rid, created_at, sha):
    f = {"final_freeze_timestamp": "2026-12-06T00:59:00+00:00",
         "scheduled_post_at": "2026-12-06T10:20:00+09:00",
         "final_prediction_package": {"orchestration_ref": {"created_at": created_at}, "ranking": ["1", "2", "3"],
                                      "roles": {"1": ["W", "P2", "P3"], "2": ["P2", "P3"], "3": ["P3"]}},
         "execution_stage_manifest": {"SUPPLEMENTAL_EVIDENCE_PACK_VERIFIED": {"pack_sha256": sha}},
         "final_ticket": {"no_bet": True, "tickets": []}}
    (root / "runtime/final_artifacts").mkdir(parents=True, exist_ok=True)
    (root / f"runtime/final_artifacts/{rid}.json").write_text(json.dumps(f))
    (root / "runtime/results").mkdir(parents=True, exist_ok=True)
    (root / f"runtime/results/{rid}.json").write_text(json.dumps(
        {"official_result": {"top3": ["1", "2", "3"]}, "settlement": {"effective_investment": 0, "total_payout": 0}}))
    return f


def _day(tmp_path):
    """Night-before packs (BB+KB) at 20:00, first TSL capture for the day at 09:24 JST (00:24Z)."""
    _git(tmp_path, "init", "-q")
    _pack(tmp_path, R1, ["BLOODB-1", "KEIBABOOK-1"], "a1")
    _pack(tmp_path, R2, ["BLOODB-2", "KEIBABOOK-2"], "a2")
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-qm", "night", when="2026-12-05T20:00:00+09:00")
    # the refresh at 09:24 updates only later races (R02 was skipped by the refresh guard)
    _pack(tmp_path, f"KM-JRA-TKY-{D8}-R03", ["BLOODB-3", "KEIBABOOK-3", "TSL-LAST-3"], "a3")
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-qm", "tsl", when="2026-12-06T09:24:07+09:00")


def test_structural_vs_skipped_tsl(tmp_path):
    _day(tmp_path)
    assert T.day_first_tsl(tmp_path, D8).isoformat() == "2026-12-06T09:24:07+09:00"
    f1 = _final(tmp_path, R1, "2026-12-05T23:58:03+00:00", "a1")   # 08:58 JST: before the first TSL pack
    f2 = _final(tmp_path, R2, "2026-12-06T00:27:39+00:00", "a2")   # 09:27 JST: after it
    assert T.tsl_timing(R1, f1, tmp_path) == T.TSL_UNPUBLISHED
    assert T.tsl_timing(R2, f2, tmp_path) == T.TSL_SKIPPED
    # no git history (shallow / copied tree) -> cannot tell -> caller keeps P0
    assert T.tsl_timing(R1, f1, tmp_path / "nowhere") is None


def test_governance_structural_tsl_is_p2_and_skipped_stays_p0(tmp_path):
    _day(tmp_path)
    _final(tmp_path, R1, "2026-12-05T23:58:03+00:00", "a1")
    _final(tmp_path, R2, "2026-12-06T00:27:39+00:00", "a2")
    c1 = {x["code"]: x for x in G.challenges(tmp_path, R1)["challenges"]}
    c2 = {x["code"]: x for x in G.challenges(tmp_path, R2)["challenges"]}
    assert "PAID_SOURCE_MISSING_IN_PACK" not in c1
    assert c1["TSL_NOT_YET_CAPTURED_AT_FREEZE"]["severity"] == "P2"
    assert c2["PAID_SOURCE_MISSING_IN_PACK"]["severity"] == "P0"
    assert c2["PAID_SOURCE_MISSING_IN_PACK"]["evidence"]["tsl_timing"] == T.TSL_SKIPPED


def test_pack_for_final_uses_recorded_sha_not_the_file_on_disk(tmp_path):
    _day(tmp_path)
    f1 = _final(tmp_path, R1, "2026-12-05T23:58:03+00:00", "a1")
    # a later refresh overwrote R01 with TSL after the FINAL consumed the night pack
    _pack(tmp_path, R1, ["BLOODB-1", "KEIBABOOK-1", "TSL-LAST-1"], "b1")
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-qm", "late", when="2026-12-06T09:40:00+09:00")
    p = T.pack_for_final(tmp_path, R1, f1)
    assert p["pack_sha256"] == "a1" and not any(s["source_id"].startswith("TSL-") for s in p["sources"])
    f1["execution_stage_manifest"]["SUPPLEMENTAL_EVIDENCE_PACK_VERIFIED"]["pack_sha256"] = "zz"
    assert T.pack_for_final(tmp_path, R1, f1) is None


def _rec(**kw):
    w = {"class": "TOP3_IN", "in_role": True, "static_rank": 1}
    rec = {"state_class": "PREDICTED", "w_count": 1, "winner": w, "second": dict(w), "third": dict(w),
           "hit": False, "pfs": 0.0, "info_gaps": [], "history_available": True}
    rec.update(kw)
    return rec


def test_review_p0_is_defects_only():
    p0, p1, _ = R.judge(_rec(info_gaps=["TSL"], tsl_timing=T.TSL_UNPUBLISHED))
    assert not p0 and any("構造" in x for x in p1)
    p0, _, _ = R.judge(_rec(info_gaps=["TSL"], tsl_timing=T.TSL_SKIPPED))
    assert p0 and "直前更新" in p0[0]
    p0, _, _ = R.judge(_rec(info_gaps=["TSL"], tsl_timing=None))
    assert p0 and "情報の欠け" in p0[0]
    hold = _rec(state_class="SCOPE_HOLD")
    p0, _, _ = R.judge(hold)
    assert not p0 and hold["holds"] and "SCOPE_HOLD" in hold["holds"][0]
