"""How long the Mac failover check waits after an abnormal end of the LOCAL worker.

Owner decision OD-LOCAL-20261223-FAILOVER-WAIT (2026-12-25): wait 300 s as before, but when the next race's T-10
check window is about to close, wait less (never under 90 s), so the GitHub-hosted run can still reach it.
12/22 名古屋12R: the Mac ended 249 s before the window closed and the 300 s wait missed it by 51 s.

The T-10 window of a race closes at post - (CUTOFF_MIN + 1) minutes (run.due_check10). Only races whose T-10
check is still to do count (no check10 yet, not abandoned / result-unavailable). HOSTED_START_S is the time a
GitHub-hosted run needs to start and reach the check; the wait is shortened so that it still fits.
No standard library beyond json/datetime: the failover job runs it from a sparse checkout.
"""
from __future__ import annotations

import json
import sys
from datetime import datetime, timedelta, timezone

DEFAULT_WAIT_S = 300
MIN_WAIT_S = 90
HOSTED_START_S = 240
CUTOFF_MIN = 3     # = run.CUTOFF_MIN
CHECK10_MIN = 10   # = run.CHECK10_MIN
SKIP_STATUS = ('ABANDONED', 'RESULT_UNAVAILABLE')


def next_window_end(queue: dict, now: datetime):
    """Earliest close of a T-10 window still ahead of `now` among races whose T-10 check is not done."""
    ends = []
    for r in (queue.get('races') or {}).values():
        if not isinstance(r, dict) or r.get('check10') or r.get('status') in SKIP_STATUS or not r.get('post_current'):
            continue
        end = datetime.fromisoformat(r['post_current']) - timedelta(minutes=CUTOFF_MIN + 1)
        if end > now:
            ends.append(end)
    return min(ends) if ends else None


def wait_seconds(queue: dict | None, now: datetime) -> dict:
    out = {'wait_s': DEFAULT_WAIT_S, 'reason': 'DEFAULT', 'window_end': None, 'remaining_s': None}
    end = next_window_end(queue or {}, now)
    if end is None:
        return out
    remaining = (end - now).total_seconds()
    out.update(window_end=end.isoformat(), remaining_s=round(remaining))
    if remaining - HOSTED_START_S < DEFAULT_WAIT_S:
        out['wait_s'] = int(max(MIN_WAIT_S, min(DEFAULT_WAIT_S, remaining - HOSTED_START_S)))
        out['reason'] = 'T10_WINDOW_NEAR'
    return out


def main(argv):
    """argv: [queue.json path or '-'] -> prints the result JSON; an unreadable queue means the default wait."""
    queue = None
    try:
        if argv and argv[0] != '-':
            with open(argv[0], encoding='utf-8') as f:
                queue = json.load(f)
    except (OSError, ValueError):
        queue = None
    print(json.dumps(wait_seconds(queue, datetime.now(timezone.utc)), ensure_ascii=False))


if __name__ == '__main__':
    main(sys.argv[1:])
