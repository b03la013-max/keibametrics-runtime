"""Astra #756: the W-width adoption result must not overwrite the stage verdict.

The formal runner records stages as {"status": "PASS", **evidence}. Passing the adoption result as
``status=`` replaced PASS with APPLIED / NOT_APPLICABLE_* / NOT_APPLIED_*, so every JRA race inside the
adoption window (effective 2026-12-08) would have all_mandatory_stages_verified=False and the
canonical completion check would stop with JRA_SINGLE_ENTRY_COMPLETION_STAGES. Fictional data only.
"""
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))
from jra_single_entry_outcome import verify_formal_completion_summary  # noqa: E402

WF = ROOT / ".github" / "workflows" / "km-formal-request-runner.yml"
ADOPTION_STATUSES = ("APPLIED", "NOT_APPLICABLE_W_NOT_SINGLE_HEAD", "NOT_APPLIED_MEC_REFUSED",
                     "NOT_APPLIED_BASELINE_MEC_REFUSED")


def _workflow_stage():
    """The workflow's own stage() definition, executed as written."""
    text = WF.read_text(encoding="utf-8")
    m = re.search(r"\n(\s*)def stage\(name, \*\*evidence\):\n\1\s+stage_manifest\[name\]=\{[^\n]*\}\n", text)
    assert m, "stage() definition not found"
    src = "\n".join(line[len(m.group(1)):] for line in m.group(0).strip("\n").splitlines())
    ns = {"stage_manifest": {}}
    exec(src, ns)  # noqa: S102 - repository workflow text, test only
    return ns["stage"], ns["stage_manifest"]


def _w_stage_call():
    text = WF.read_text(encoding="utf-8")
    start = text.index('stage("W_WIDTH_SAME_BUDGET_VERIFIED"')
    return text[start:text.index(")\n", start)]


def _summary(stage_manifest):
    ok = all(x.get("status") == "PASS" for x in stage_manifest.values())
    request = {"race_id": "TEST", "family_id": "JRA", "scheduled_post_at": "2026-12-19T12:25:00+09:00",
               "runners": [{}, {}, {}], "source_snapshot_sha256": "a" * 64}
    summary = {"status": "FULL_FORMAL_E2E_PASS", "race_id": "TEST", "family_id": "JRA",
               "temporal_formality": "FORMAL-PRE-RACE", "acceptance_only": False,
               "source_snapshot_sha256": "a" * 64, "execution_stage_manifest": stage_manifest,
               "all_mandatory_stages_verified": ok, "all_mandatory_pre_race_stages_verified": ok,
               "manifest": {"required_count": 60, "calculated_count": 60, "ruled_hold_count": 0,
                            "not_applicable_count": 0, "unresolved_count": 0},
               "pre_krs": {"verified": True, "receipt_sha256": "b" * 64},
               "krs": {"verified": True, "receipt_sha256": "c" * 64,
                       "requested_run_count": 5000, "actual_run_count": 5000},
               "final": {"verified": True, "receipt_sha256": "d" * 64, "immutable_artifact_sha256": "e" * 64,
                         "receipt_timestamp": "2026-12-19T12:20:00+09:00"}}
    return summary, request


class WWidthStageStatusTests(unittest.TestCase):
    def test_w_stage_call_keeps_adoption_result_under_its_own_name(self):
        call = _w_stage_call()
        self.assertIn("adoption_status=w_width_record.get(\"status\")", call)
        self.assertIsNone(re.search(r"(?<![a-z_])status=", call), call)

    def test_every_adoption_result_completes_and_is_preserved(self):
        for adoption in ADOPTION_STATUSES:
            stage, manifest = _workflow_stage()
            stage("FINAL_VERIFIED", receipt_sha256="d" * 64)
            stage("W_WIDTH_SAME_BUDGET_VERIFIED", adoption_status=adoption, ticket_cap=6)
            self.assertEqual(manifest["W_WIDTH_SAME_BUDGET_VERIFIED"]["status"], "PASS")
            self.assertEqual(manifest["W_WIDTH_SAME_BUDGET_VERIFIED"]["adoption_status"], adoption)
            summary, request = _summary(manifest)
            self.assertTrue(verify_formal_completion_summary(summary, request)["production_full_prediction_completed"])

    def test_old_form_reproduces_the_stop(self):
        stage, manifest = _workflow_stage()
        stage("W_WIDTH_SAME_BUDGET_VERIFIED", status="APPLIED")
        summary, request = _summary(manifest)
        with self.assertRaisesRegex(ValueError, "JRA_SINGLE_ENTRY_COMPLETION_STAGES"):
            verify_formal_completion_summary(summary, request)

    def test_other_failures_still_stop(self):
        stage, manifest = _workflow_stage()
        stage("W_WIDTH_SAME_BUDGET_VERIFIED", adoption_status="APPLIED")
        manifest["CAPITAL_POLICY_VERIFIED"] = {"status": "HOLD"}
        summary, request = _summary(manifest)
        with self.assertRaisesRegex(ValueError, "JRA_SINGLE_ENTRY_COMPLETION_STAGES"):
            verify_formal_completion_summary(summary, request)
        summary["all_mandatory_stages_verified"] = True  # a forged flag does not override a HOLD stage
        with self.assertRaisesRegex(ValueError, "JRA_SINGLE_ENTRY_COMPLETION_STAGES"):
            verify_formal_completion_summary(summary, request)


if __name__ == "__main__":
    unittest.main()
