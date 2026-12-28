import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime' / 'banei_autopilot'))
import run

JST = timezone(timedelta(hours=9))


def _q(now, **races):
    return {'races': {k: dict(v, post=(now + timedelta(minutes=v['m'])).isoformat()) for k, v in races.items()}}


def test_due_in_points_at_check10_and_prediction_windows():
    now = datetime(2026, 12, 13, 13, 30, tzinfo=JST)
    q = _q(now, **{'01': {'m': 15, 'state': 'PREDICTION_COMPLETE', 'delivered': True},
                   '02': {'m': 50, 'state': 'DISCOVERED'}})
    assert run.due_in(q, now) == 5 * 60          # 1R の直前見直し（T-10）まで5分。2R の予想（T-35）は15分後
    q['races']['01']['check10'] = {'decision': 'NO_CHANGE'}
    assert run.due_in(q, now) == 15 * 60
    q['races']['02']['state'] = 'PREDICTION_COMPLETE'
    assert run.due_in(q, now) == 40 * 60          # 2R の直前見直し


def test_due_in_zero_inside_window_and_none_after_cutoff():
    now = datetime(2026, 12, 13, 13, 30, tzinfo=JST)
    q = _q(now, **{'01': {'m': 8, 'state': 'PREDICTION_COMPLETE', 'delivered': True}})
    assert run.due_in(q, now) == 0                # 窓の中
    q = _q(now, **{'01': {'m': 5, 'state': 'PREDICTION_COMPLETE', 'delivered': True}})
    assert run.due_in(q, now) is None             # 締切（T-6）を過ぎたら待たない
    assert run.due_in({'races': {}}, now) is None


def test_due_in_rounds_up_so_the_wait_never_ends_before_the_window():
    # 2026-12-28：切り捨て（299.6→299秒）で待ちが窓の1秒前に終わり、7・8・9・11・12R の予想が約10分遅れた
    now = datetime(2026, 12, 28, 16, 20, 0, 400000, tzinfo=JST)
    q = {'races': {'07': {'state': 'DISCOVERED', 'post': datetime(2026, 12, 28, 17, 0, tzinfo=JST).isoformat()}}}
    assert run.due_in(q, now) == 300              # 299.6 秒 → 300 秒（以前は 299）
    assert run.due_in(q, datetime(2026, 12, 28, 16, 24, 59, 500000, tzinfo=JST)) == 1


def test_pre_window_wait_only_just_before_a_window():
    post = datetime(2026, 12, 28, 17, 0, tzinfo=JST)
    q = {'races': {'07': {'state': 'DISCOVERED', 'post': post.isoformat()}}}
    assert run.pre_window_wait(q, datetime(2026, 12, 28, 16, 24, 59, tzinfo=JST)) == 1   # 1秒前 → 開くまで待つ
    assert run.pre_window_wait(q, datetime(2026, 12, 28, 16, 25, 0, tzinfo=JST)) == 0    # 窓の中 → 待たない
    assert run.pre_window_wait(q, datetime(2026, 12, 28, 16, 20, 0, tzinfo=JST)) == 0    # 5分前 → 待たない（上限5秒）
    assert run.pre_window_wait({'races': {}}, datetime(2026, 12, 28, 16, 24, 59, tzinfo=JST)) == 0
