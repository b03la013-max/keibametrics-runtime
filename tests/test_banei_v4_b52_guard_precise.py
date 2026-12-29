"""HQ3 BAN CP052（2026-12-28）：#900 の切り上げは待機には正しいが、補完の秒数・引き継ぎ・夜の再推定の判定に
同じ切り上げ値を使うと、実際に残る時間より長く許してしまう（419.6秒で補完120秒、1,799.6秒で再推定を許可）。
判定（--guard）は丸める前の残り時間を使い、補完の秒数は切り捨てる。待機（--due-in）は切り上げのまま。"""
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'runtime' / 'banei_autopilot'))
import run  # noqa: E402

JST = timezone(timedelta(hours=9))
POST = datetime(2026, 12, 29, 14, 5, tzinfo=JST)


def _qp(tmp_path):
    qp = tmp_path / 'queue.json'
    qp.write_text(json.dumps({'races': {'01': {'post': POST.isoformat(), 'state': 'PREDICTION_COMPLETE',
                                                'delivered': True}}}))
    return qp


def _before_window(sec):
    return POST - timedelta(minutes=run.CHECK10) - timedelta(seconds=sec)


def test_wait_stays_rounded_up(tmp_path):
    q = json.loads(_qp(tmp_path).read_text())
    assert run.due_in(q, _before_window(239.6)) == 240          # #900 の切り上げは維持
    st, d = run.guard_state(_qp(tmp_path), _before_window(239.6))
    assert (st, d) == ('DUE', 240)


def test_backfill_not_allowed_when_only_119_6_seconds_remain(tmp_path):
    st, d = run.guard_state(_qp(tmp_path), _before_window(419.6), precise=True)
    assert st == 'DUE' and abs(d - 419.6) < 1e-6
    assert run.guard(st, d)[0] == 0                              # #900 では 120 秒を許していた
    st, d = run.guard_state(_qp(tmp_path), _before_window(420.4), precise=True)
    assert run.guard(st, d)[0] == 120


def test_refit_and_handoff_use_unrounded_time(tmp_path):
    st, d = run.guard_state(_qp(tmp_path), _before_window(1799.6), precise=True)
    assert run.guard(st, d)[2] == 0                              # 30分に届かない → 再推定しない
    st, d = run.guard_state(_qp(tmp_path), _before_window(1800.0), precise=True)
    assert run.guard(st, d)[2] == 1
    st, d = run.guard_state(_qp(tmp_path), _before_window(1500.4), precise=True)
    assert run.guard(st, d)[1] == 0                              # 25分より先 → 引き継ぎを待たない
    st, d = run.guard_state(_qp(tmp_path), _before_window(1499.6), precise=True)
    assert run.guard(st, d)[1] == 1
