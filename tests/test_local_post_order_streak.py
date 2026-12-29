"""CP034（2026-12-27）：最大連敗を発走時刻順でも数える（記録のみ。券面・判定は不変）。"""
from runtime.local_autopilot import formal_mix as fm

L, W = (100, 0, False), (100, 300, True)


def test_post_order_differs_from_list_order():
    settled = [L, W, L, L]
    posts = ['2026-12-23T15:00+09:00', '2026-12-23T16:00+09:00', '2026-12-23T14:00+09:00', '2026-12-23T14:30+09:00']
    r = fm.robust(settled, posts=posts)
    assert r['max_loss_streak'] == 2                       # 従来（並び順）
    assert r['post_order'] == {'max_loss_streak_post_low': 3, 'max_loss_streak_post_high': 3, 'post_tie_groups': 0}


def test_ties_give_range_and_instants_compare_across_offsets():
    settled = [L, W, L, L]
    posts = ['2026-12-23T14:00+09:00', '2026-12-23T05:00+00:00', '2026-12-23T15:00+09:00', '2026-12-23T16:00+09:00']
    r = fm.post_order_streak(settled, posts)            # 1・2件目は同じ時点（表記違い）
    assert r['post_tie_groups'] == 1
    assert r['max_loss_streak_post_low'] <= 2 <= r['max_loss_streak_post_high'] == 3


def test_unknown_or_naive_time_is_none():
    assert fm.post_order_streak([L, W], ['2026-12-23T14:00+09:00', None]) is None
    assert fm.post_order_streak([L, W], ['2026-12-23T14:00', '2026-12-23T15:00']) is None
    assert 'post_order' not in fm.robust([L, W])


def test_post_of_reads_queue(tmp_path):
    (tmp_path / 'queue.json').write_text('{"races": {"OHI_R01": {"post_current": "2026-12-23T14:00+09:00"}}}')
    assert fm._post_of(tmp_path, 'OHI_R01') == '2026-12-23T14:00+09:00'
    assert fm._post_of(tmp_path, 'OHI_R02') is None
