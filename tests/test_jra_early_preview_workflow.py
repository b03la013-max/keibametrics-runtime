"""LIVE early preview must run where the official JRA site is reachable (Owner's Mac), like the autopilot.

2026-12-10: the LIVE frame run on ubuntu-latest got HTTP 403 from the official JRA site twice
(CARD_NOT_AVAILABLE). The race-day autopilot already routes to the Mac with KM_JRA_RUNNER=mac.
Plain-text checks only (no PyYAML in the job's requirements).
"""
import re
from pathlib import Path

WF = Path(__file__).resolve().parents[1] / ".github/workflows/km-jra-early-preview.yml"


def _text():
    return WF.read_text(encoding="utf-8")


def _runs_on():
    m = re.search(r"^  preview:\n(?:    #.*\n)*    runs-on: (.+)$", _text(), re.M)
    assert m, "preview job runs-on not found"
    return m.group(1)


def test_live_routes_to_mac_runner_like_autopilot():
    runs_on = _runs_on()
    assert "inputs.mode == 'live'" in runs_on
    assert "github.event_name == 'workflow_dispatch'" in runs_on
    assert "vars.KM_JRA_RUNNER == 'mac'" in runs_on
    assert """fromJSON('["self-hosted","km-jra"]')""" in runs_on
    assert runs_on.rstrip().endswith("|| 'ubuntu-latest' }}")  # replay / compare / PR tests stay hosted


def test_python_setup_works_on_hosted_and_self_hosted_mac():
    t = _text()
    assert "- if: runner.environment != 'self-hosted'\n        uses: actions/setup-python@v5" in t
    assert "- if: runner.environment == 'self-hosted'\n        uses: ./.github/actions/km-python" in t


def test_persist_still_limited_to_early_preview_records():
    t = _text()
    assert "git add runtime/jra_early_preview\n" in t
    assert "UNEXPECTED_PATH" in t
