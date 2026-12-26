"""BAN021（Drive HQ3_BAN_CP021 2026-12-27 P0、精読 n471）：_pairs の文字列比較で比較前に消える対を数える（記録のみ）。
判定（_pairs・counts_forward・compare の昇格）は変えない。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import registry  # noqa: E402


def _rev(post, fz_b, fz_c, day='2026-12-21'):
    side = lambda fz: {'winner_win_rank': 1, 'top3_in_place5': 1, 'stake': 100, 'return': 0, 'frozen_at': fz}
    return {'day': day, 'post': post, 'shadow': {'BASE': side(fz_b), 'C1': side(fz_c)}}


JST_POST = '2026-12-21T14:55:00+09:00'
JST_FZ = '2026-12-21T14:30:00+09:00'
UTC_POST = '2026-12-21T05:55:00+00:00'   # 同じ時点（14:55 JST）


def test_jst_records_have_no_diff():
    a = registry.pair_clock_audit([_rev(JST_POST, JST_FZ, JST_FZ)] * 3, 'C1', None)
    assert a == {'eligible': 3, 'clock_unknown': 0, 'string_vs_instant_diff': 0, 'diff_posts': [], 'clock_missing': 0}


def test_post_only_utc_is_counted_as_dropped_pair():
    revs = [_rev(UTC_POST, JST_FZ, JST_FZ)]
    assert registry._pairs(revs, 'C1', None, cand={'registered': None}) == []   # 文字列では凍結 >= 発走で消える
    a = registry.pair_clock_audit(revs, 'C1', None)
    assert a['eligible'] == 1 and a['string_vs_instant_diff'] == 1 and a['diff_posts'] == [UTC_POST]


def test_unknown_clock_counted_separately():
    a = registry.pair_clock_audit([_rev('2026-12-21T14:55:00', JST_FZ, JST_FZ)], 'C1', None)
    assert a['clock_unknown'] == 1 and a['string_vs_instant_diff'] == 0


def test_compare_records_audit_even_when_n_is_zero_and_decision_unchanged():
    revs = [_rev(UTC_POST, JST_FZ, JST_FZ)]
    res = registry.compare(revs, 'C1', None, 1, cand={'registered': None})
    assert res['n'] == 0 and res['pair_clock_audit']['string_vs_instant_diff'] == 1
    assert res['pair_clock_audit']['passed'] == 0
    assert 'promote' not in res


def test_since_and_missing_rank_skip():
    r = _rev(JST_POST, JST_FZ, JST_FZ, day='2026-12-01')
    r2 = _rev(JST_POST, JST_FZ, JST_FZ)
    r2['shadow']['C1']['winner_win_rank'] = None
    a = registry.pair_clock_audit([r, r2], 'C1', '2026-12-10')
    assert a['eligible'] == 0
