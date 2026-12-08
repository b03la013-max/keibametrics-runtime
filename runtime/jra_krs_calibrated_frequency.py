"""KCP-C2-v1: calibrated SSR-W 1着 frequency for display only (中央版).

Adopted 2026-12-08 under the Owner standing authority (2026-11-28 23:3x「本番への採用も自動」),
ledger entry ADOPT-20261208-KCPC2-01 in profiles/KM_JRA_AUTO_ADOPTION_LEDGER.json, pre-registration
profiles/KM_JRA_FORWARD_OOS_PREREG_20261128_KCP_C2.json (112 forward races, C2-B1 95% CI upper < 0).

What adoption allows: the value returned here may be shown as a 1着 frequency (参考) next to SSR-W.
What it does NOT allow: it is not a probability; it is never used for EV, Kelly, Role, MEC, Capital,
purchase or ticket decisions. The transform is monotone, so every ranking by SSR-W is unchanged.

Rollback: set the ledger entry status to ROLLED_BACK (via a PR); `active()` then returns False and
callers fall back to SSR-W as published. Earlier FINALs and results are never rewritten.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "profiles/KM_JRA_AUTO_ADOPTION_LEDGER.json"
ADOPTION_ID = "ADOPT-20261208-KCPC2-01"
VERSION = "KCP-C2-v1"
T = 2.65
EFFECTIVE_FROM = "20261209"
LABEL = "SSR-W較正頻度（KCP-C2-v1・参考、確率ではない）"
EPS = 1e-6


def active(race_date: str, ledger_path: Path = LEDGER) -> bool:
    if race_date < EFFECTIVE_FROM:
        return False
    try:
        led = json.loads(Path(ledger_path).read_text())
    except (OSError, ValueError):
        return False
    return any(e.get("adoption_id") == ADOPTION_ID and e.get("status") == "ACTIVE" for e in led.get("entries", []))


def calibrated_w(ssr_w: dict) -> dict:
    """{horse_no: SSR-W} -> {horse_no: calibrated 1着 frequency}, renormalised per race."""
    z = {k: max(float(v), EPS) ** (1.0 / T) for k, v in ssr_w.items()}
    s = sum(z.values())
    return {k: v / s for k, v in z.items()} if s else {}


def display_block(summary: list, race_date: str, ledger_path: Path = LEDGER):
    """Display-only block for a FINAL's krs_prediction_utility.summary; None when not active."""
    if not active(race_date, ledger_path):
        return None
    w = {str(x["horse_no"]): x["SSR-W"] for x in summary or [] if x.get("SSR-W") is not None}
    if not w:
        return None
    return {"version": VERSION, "label": LABEL, "no_use": "not a probability; no EV/Kelly/Role/purchase",
            "values": {k: round(v, 4) for k, v in calibrated_w(w).items()}}
