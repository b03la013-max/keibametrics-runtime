"""When was TSL available, and is the pack on disk the one the FINAL froze? (operational evidence only)

Weekday improvement 2026-12-02 (P0 count review, 11/29-11/30): every "TSL missing" P0 of those two days was an
early race (R01/R02). TSL publishes its marks around 09:00-09:25 JST, while R01 is dispatched at post - 55 min
(08:35-08:55). A race frozen before any TSL capture of that day existed could not have carried TSL: that is a
structural gap of the source, not a collection defect. A race frozen *after* TSL had been captured for the day
but whose pack still lacks TSL is a real defect (the pre-race refresh skipped it) and stays P0.

Also: the reviews read runtime/jra_supplemental_packs/<rid>.json as "the pack the FINAL used". The FINAL records
the pack it consumed (execution_stage_manifest.SUPPLEMENTAL_EVIDENCE_PACK_VERIFIED.pack_sha256); when the file
on disk is a different pack, the review cannot say what the FINAL had, so that is reported instead of guessing.

No result is read here, nothing is fitted, and nothing changes a prediction, ticket or settlement.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import subprocess
from pathlib import Path

PACK_REL = "runtime/jra_supplemental_packs"

TSL_UNPUBLISHED = "TSL_NOT_YET_CAPTURED_AT_FREEZE"   # structural: no TSL capture of the day existed yet
TSL_SKIPPED = "TSL_CAPTURED_BEFORE_FREEZE_NOT_IN_PACK"  # defect: TSL existed for the day, this pack lacks it


def _j(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _ts(s):
    try:
        t = dt.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None
    return t if t.utcoffset() is not None else None


def _git(root, *args):
    try:
        r = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return None
    if args and args[0] == "grep" and r.returncode == 1 and not r.stderr.strip():
        return ""  # A completed negative search differs from an unreadable revision.
    return r.stdout if r.returncode == 0 else None


def day_first_tsl(root, date8):
    """When TSL first reached the runtime for that date: commit time of the first commit whose pack of that
    date carries a TSL source. That is the moment an intent could have read it.

    None when git history is not available (shallow clone) or no pack of that date ever carried TSL; the
    caller then keeps the P0 (packs on disk are overwritten by later captures, so their available_at would
    make the run look better than it was).
    """
    if not re.fullmatch(r"[0-9]{8}", date8):
        return None
    if (_git(root, "rev-parse", "--is-shallow-repository") or "").strip() != "false":
        return None
    files = f"{PACK_REL}/KM-JRA-*-{date8}-R*.json"
    log = _git(root, "log", "--reverse", "--format=%H %cI", "--", files)
    if not log:
        return None
    # The dates are commit proxies, not publication or acquisition attestations.
    # Inverted clocks do not define a reliable boundary.
    timeline = []
    for line in log.splitlines():
        c, _, stamp = line.partition(" ")
        when = _ts(stamp)
        if not when or not re.fullmatch(r"[0-9a-f]{40}(?:[0-9a-f]{24})?", c):
            return None
        if timeline and when < timeline[-1][1]:
            return None
        timeline.append((c, when))
    for c, when in timeline:
        hit = _git(root, "grep", "-l", "-E", '"source_id"[[:space:]]*:[[:space:]]*"TSL-', c, "--", files)
        if hit is None:
            return None
        if hit.strip():
            return when
        # Do not silently skip a split field or other ambiguous layout.
        maybe = _git(root, "grep", "-l", "-F", "TSL-", c, "--", files)
        if maybe is None or maybe.strip():
            return None
    return None


def pack_for_final(root, rid, final):
    """The pack the FINAL consumed: the file on disk when its sha matches, otherwise the version in git
    history with that sha, otherwise None (unknown)."""
    want = final_pack_sha(final)
    rel = f"{PACK_REL}/{rid}.json"
    cur = _j(Path(root) / rel)
    if not want:
        return cur
    if cur and cur.get("pack_sha256") == want:
        return cur
    log = _git(root, "log", "--format=%H", "--", rel) or ""
    for c in log.split():
        try:
            old = json.loads(_git(root, "show", f"{c}:{rel}") or "")
        except ValueError:
            continue
        if old.get("pack_sha256") == want:
            return old
    return None


def day_min_available_tsl(pack_dir, date8):
    """Earliest available_at of any TSL source in the packs on disk (evidence only; see day_first_tsl)."""
    best = None
    for p in sorted(Path(pack_dir).glob(f"KM-JRA-*-{date8}-R*.json")):
        for s in (_j(p) or {}).get("sources") or []:
            if isinstance(s, dict) and str(s.get("source_id", "")).startswith("TSL-"):
                t = _ts(s.get("available_at"))
                if t and (best is None or t < best):
                    best = t
    return best


def final_pack_sha(final):
    m = ((final or {}).get("execution_stage_manifest") or {}).get("SUPPLEMENTAL_EVIDENCE_PACK_VERIFIED") or {}
    if not m:
        m = (((final or {}).get("final_prediction_package") or {}).get("execution_stage_manifest") or {}) \
            .get("SUPPLEMENTAL_EVIDENCE_PACK_VERIFIED") or {}
    return m.get("pack_sha256")


def pack_matches_final(pack, final):
    """True / False when both shas are known, None when either side carries none."""
    a, b = (pack or {}).get("pack_sha256"), final_pack_sha(final)
    if not a or not b:
        return None
    return a == b


def pack_attach_time(final):
    """When the pack was read: the intent is built once (orchestration_ref.created_at) and the pack is embedded
    in it; fall back to the source freeze, then the FINAL freeze (later bounds, so never kinder to the run)."""
    f = final or {}
    fp = f.get("final_prediction_package") or {}
    for v in ((fp.get("orchestration_ref") or {}).get("created_at"),
              ((f.get("final_ticket") or {}).get("orchestration_ref") or {}).get("created_at"),
              (f.get("temporal_audit") or {}).get("source_freeze_at"),
              f.get("final_freeze_timestamp")):
        if v is not None:
            # A malformed supplied time is not evidence for a later fallback.
            return _ts(v)
    return None


def tsl_timing(rid, final, root):
    """Classify a missing TSL: TSL_UNPUBLISHED (structural), TSL_SKIPPED (defect) or None (cannot tell).

    'Cannot tell' (no freeze time, or no TSL capture anywhere that day) stays a P0 for the caller: a whole day
    without TSL is a collection failure, not a timing gap.
    """
    m = re.search(r"-(\d{8})-R\d{2}", rid)
    fz = pack_attach_time(final)
    if not m or not fz:
        return None
    first = day_first_tsl(root, m.group(1))
    if first is None:
        return None
    return TSL_UNPUBLISHED if fz < first else TSL_SKIPPED
