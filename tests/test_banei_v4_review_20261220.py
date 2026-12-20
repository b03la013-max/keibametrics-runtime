"""2026-12-20 反省会: 直前見直しの時間帯を逃したレース（12/20 5R）を反省で P0 として数える（記録だけ）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime' / 'banei_autopilot'))
import review as R  # noqa: E402

MISSED = 'MISSED_WINDOW (直前見直しの時間帯に実行が無かった。Rev1 が有効)'


def test_missed_window_is_p0():
    assert [p['id'] for p in R.check10_issue(MISSED)] == ['P0:CHECK10_MISSED']
    assert R.check10_issue(MISSED)[0]['level'] == 'P0'
    assert [p['id'] for p in R.check10_issue('KEEP_REVISION_1 (CHECK_FAILED:ValueError:x)')] == ['P0:CHECK10_FAILED']
    for ok in (None, '', 'REVISION_2', 'KEEP_REVISION_1'):
        assert R.check10_issue(ok) == []


def test_missed_window_matches_the_label_run_writes():
    src = (Path(R.__file__).parent / 'run.py').read_text()
    assert f"'decision': '{MISSED}'" in src


def test_missed_window_does_not_hide_the_real_break():
    m = R.check10_issue(MISSED)
    assert R.primary_issue(m + [{'id': 'P2:HIT_BUT_LOSS', 'level': 'P2'}], 17.6) == 'P2:HIT_BUT_LOSS'      # 12/20 5R
    assert R.primary_issue(m + [{'id': 'P1:ROLE_W_MISS', 'level': 'P1'}], 0) == 'P1:ROLE_W_MISS'
    assert R.primary_issue(m, 0) == 'P0:CHECK10_MISSED'
