"""One delayed retry for an official JRA HTTP 403 (Owner decision 2026-12-07, item 11).

Until 2026-12-07 every official JRA client treated HTTP 403 as final. On 2026-12-06 two isolated
403s (中京2R 09:38, 中山9R 13:21) cost two races about 35 minutes before the deadline while the other
35 resolutions that day succeeded. A 403 now gets exactly ONE more attempt after a pause:

* only for https://www.jra.go.jp (never another host);
* only once per process (one race-day run = one resolver or one SOURCE execution): after the single
  retry has been used, every later 403 in the same run stops exactly as before;
* the pause is 45-60 s (or the server's Retry-After, at most 120 s), shortened to what the caller's
  deadline leaves, and skipped entirely when less than MIN_WAIT_SECONDS would remain;
* a second 403 stops as before. Access denial is never hammered.

Collectors that are designed to stop on access denial (``stop_on_access_denied``) keep stopping.
Nothing here changes a prediction, a ticket or a number.
"""
from __future__ import annotations

import datetime as _dt
import json
import random
import sys
import time
import urllib.error
import urllib.parse
from email.utils import parsedate_to_datetime

PROFILE = "KM-JRA-OFFICIAL-403-RETRY-ONCE-v1-20261207"
OFFICIAL_HOST = "www.jra.go.jp"
BASE_WAIT_SECONDS = 45.0
JITTER_SECONDS = 15.0
MAX_WAIT_SECONDS = 120.0
MIN_WAIT_SECONDS = 20.0
# Time the retried request itself needs inside a bounded client deadline.
REQUEST_RESERVE_SECONDS = 30.0
# Before prediction_cutoff the rest of the run (SOURCE -> FORMAL -> FINAL) still needs this long.
CUTOFF_RESERVE_SECONDS = 20 * 60.0

_STATE = {"used": False}


def reset():
    """Test hook: a new process starts with its single retry unused."""
    _STATE["used"] = False


def used() -> bool:
    return _STATE["used"]


def is_official_403(exc, url=None) -> bool:
    if not isinstance(exc, urllib.error.HTTPError) or exc.code != 403:
        return False
    target = url or getattr(exc, "url", None) or getattr(exc, "filename", None) or ""
    return urllib.parse.urlsplit(str(target)).hostname == OFFICIAL_HOST


def _retry_after(exc):
    headers = getattr(exc, "headers", None)
    value = headers.get("Retry-After") if headers else None
    if not value:
        return None
    try:
        return float(value)
    except ValueError:
        try:
            when = parsedate_to_datetime(value)
            return (when - _dt.datetime.now(_dt.timezone.utc)).total_seconds()
        except (ValueError, TypeError, OverflowError):
            return None


def _parse_cutoff(value):
    if not value:
        return None
    try:
        t = _dt.datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None
    return t if t.tzinfo else None


def plan_wait(exc, *, seconds_left=None, prediction_cutoff=None, now=None):
    """(wait_seconds or None, reason). None means: do not retry, stop as before."""
    if _STATE["used"]:
        return None, "ACCESS_DENIED_RETRY_ALREADY_USED_IN_THIS_RUN"
    wait = BASE_WAIT_SECONDS + random.uniform(0, JITTER_SECONDS)
    hinted = _retry_after(exc)
    if hinted is not None and hinted > wait:
        wait = hinted
    wait = min(wait, MAX_WAIT_SECONDS)
    budget = float("inf")
    if seconds_left is not None:
        budget = min(budget, float(seconds_left) - REQUEST_RESERVE_SECONDS)
    cutoff = _parse_cutoff(prediction_cutoff)
    if cutoff is not None:
        now = now or _dt.datetime.now(_dt.timezone.utc)
        budget = min(budget, (cutoff - now).total_seconds() - CUTOFF_RESERVE_SECONDS)
    if budget < MIN_WAIT_SECONDS:
        return None, "ACCESS_DENIED_RETRY_SKIPPED_INSUFFICIENT_TIME"
    return min(wait, budget), "ACCESS_DENIED_RETRY_ONCE"


def claim(url, wait, *, stage="JRA_OFFICIAL_HTTP_403_RETRY_ONCE"):
    _STATE["used"] = True
    print(json.dumps({"stage": stage, "profile": PROFILE, "url": url, "http_status": 403,
                      "backoff_seconds": round(wait, 3)}), file=sys.stderr, flush=True)


def annotate(exc, reason, *, retry_used):
    info = {"profile": PROFILE, "reason": reason, "access_denied_retry_used": bool(retry_used)}
    try:
        exc.official_access_retry = info
    except AttributeError:
        pass
    return info


def call_with_403_retry(call, *, url, prediction_cutoff=None, seconds_left=None, sleep=None):
    """Run ``call``; on an official 403 pause once and run it again. A second 403 is raised."""
    try:
        return call()
    except urllib.error.HTTPError as exc:
        if not is_official_403(exc, url):
            raise
        wait, reason = plan_wait(exc, seconds_left=seconds_left, prediction_cutoff=prediction_cutoff)
        annotate(exc, reason, retry_used=_STATE["used"])
        if wait is None:
            raise
        claim(url, wait)
        exc.close()
        (sleep or time.sleep)(wait)
    try:
        return call()
    except urllib.error.HTTPError as exc:
        if exc.code == 403:
            annotate(exc, "SECOND_403_STOP", retry_used=True)
        raise
