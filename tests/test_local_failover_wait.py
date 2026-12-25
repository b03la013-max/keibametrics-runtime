"""OD-LOCAL-20261223-FAILOVER-WAIT (Owner 2026-12-25): shorter failover wait only near a T-10 window."""
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

from runtime.local_autopilot import failover_wait as fw

JST = timezone(timedelta(hours=9))
NOW = datetime(2026, 12, 22, 20, 20, tzinfo=JST)


def q(*races):
    return {'races': {f'NGY_{i:02d}': r for i, r in enumerate(races, 1)}}


def race(post_min, **kw):
    return {'post_current': (NOW + timedelta(minutes=post_min)).isoformat(), 'status': 'PRESTART_PUSH_VERIFIED', **kw}


def test_default_without_queue_or_races():
    assert fw.wait_seconds(None, NOW)['wait_s'] == 300
    assert fw.wait_seconds({'races': {}}, NOW)['reason'] == 'DEFAULT'


def test_far_window_keeps_300():
    r = fw.wait_seconds(q(race(40)), NOW)
    assert r['wait_s'] == 300 and r['reason'] == 'DEFAULT'


def test_nagoya12_case_249s_shortens_to_floor():
    # window closes at post-4min; 249 s left -> 249-240 < 90 -> 90
    r = fw.wait_seconds(q(race(4 + 249 / 60)), NOW)
    assert r['remaining_s'] == 249 and r['wait_s'] == 90 and r['reason'] == 'T10_WINDOW_NEAR'


def test_mid_range_is_remaining_minus_hosted_start():
    r = fw.wait_seconds(q(race(4 + 450 / 60)), NOW)   # 450 s left -> 210 s wait
    assert r['wait_s'] == 210


def test_never_below_floor_or_above_default():
    for left in (10, 60, 200, 330, 539, 540, 541, 2000):
        w = fw.wait_seconds(q(race(4 + left / 60)), NOW)['wait_s']
        assert fw.MIN_WAIT_S <= w <= fw.DEFAULT_WAIT_S


def test_done_or_abandoned_or_past_windows_ignored():
    r = fw.wait_seconds(q(race(6, check10={'decision': 'KEEP'}), race(6, status='ABANDONED'), race(2), race(60)), NOW)
    assert r['wait_s'] == 300   # only the 60-min race counts


def test_earliest_pending_window_wins():
    r = fw.wait_seconds(q(race(60), race(8)), NOW)   # 8-4 = 4 min = 240 s left
    assert r['remaining_s'] == 240 and r['wait_s'] == 90


def test_constants_match_run():
    src = Path('runtime/local_autopilot/run.py').read_text(encoding='utf-8')
    assert re.search(r'^CUTOFF_MIN = (\d+)', src, re.M).group(1) == str(fw.CUTOFF_MIN)
    assert re.search(r'^CHECK10_MIN = (\d+)', src, re.M).group(1) == str(fw.CHECK10_MIN)


def test_workflow_uses_helper_and_relaxes_stale_only_after_wait():
    y = Path('.github/workflows/km-local-mac-failover.yml').read_text(encoding='utf-8')
    assert 'runtime/local_autopilot/failover_wait.py' in y
    assert 'sleep 300' not in y and 'sleep "$WAIT_S"' in y
    assert "stale = min(stale, int(os.environ['WAIT_S']) / 60)" in y


def test_main_unreadable_queue_defaults(tmp_path, capsys):
    p = tmp_path / 'q.json'
    p.write_text('{broken')
    fw.main([str(p)])
    assert '"wait_s": 300' in capsys.readouterr().out
