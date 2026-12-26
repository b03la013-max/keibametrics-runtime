"""BAN020（Drive HQ3_BAN_CP020 2026-12-26 P0-1）：登録時刻・発走の前後を ISO の表記でなく同じ時点として比べたときの
ずれを数える（記録のみ）。判定（counts_forward・逐次補正・資金の安全弁）は従来の文字列比較のまま（Owner 2026-12-18）。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import registry  # noqa: E402

REG = '2026-12-16T21:30:00+09:00'


def test_later_same_offset_matches_string_order():
    a, b = '2026-12-21T13:55:00+09:00', '2026-12-21T13:22:38.090492+09:00'
    assert registry._later(a, b) is True and registry._later(b, a) is False
    assert registry._later(a, a) is False


def test_later_utc_and_jst_same_instant():
    utc = '2026-12-16T12:30:00+00:00'
    assert registry._later(REG, utc) is False and registry._later(utc, REG) is False
    later_utc = '2026-12-16T13:00:00Z'          # 22:00 JST
    assert later_utc < REG                       # 文字列では「登録前」扱い
    assert registry._later(later_utc, REG) is True


def test_later_falls_back_to_string_without_offset():
    assert registry._later('2026-12-21T14:00:00', '2026-12-21T13:00:00+09:00') is True
    assert registry._later('', REG) is False


def test_clock_audit_zero_for_jst_records():
    Q = [(None, None, {'post': '2026-12-21T13:55:00+09:00'}), (None, None, {'post': '2026-12-14T13:55:00+09:00'}),
         (None, None, {})]
    a = registry.clock_audit(Q, REG)
    assert a['string_after'] == 1 and a['instant_after'] == 1 and a['mismatch'] == 0


def test_clock_audit_counts_utc_mismatch():
    Q = [(None, None, {'post': '2026-12-16T13:00:00Z'}), (None, None, {'post': '2026-12-16T12:00:00Z'})]
    a = registry.clock_audit(Q, REG)
    assert a['string_after'] == 0 and a['instant_after'] == 1 and a['mismatch'] == 1
    assert a['mismatch_posts'] == ['2026-12-16T13:00:00Z']


def test_decisions_still_use_string_order():
    Q = [(None, None, {'post': '2026-12-16T13:00:00Z'})]
    info = registry._sequential_info(Q)
    assert info['races_after'] == 0 and info['applied'] is False          # 判定は不変
    assert info['clock_audit']['mismatch'] == 1                           # ずれは記録だけ
    x = {'post': '2026-12-21T13:55:00+09:00'}
    assert registry.counts_forward(x, {'frozen_at': '2026-12-21T05:00:00Z'}, None, None)   # 従来どおり（文字列比較）
