"""Drive n529（KM_LOCAL_20261229_59R_個別反省_P0P1P2_PFS_司令部22、P0-2）：園田7R の CHECK10 は発走時刻 13:40→13:50 を
検知したが queue の post_changes は空だった（変更の記録は予想の取得時だけ）。CHECK10 で見た変更も記録のみで残す
（applied=False・via=CHECK10。post_current と締切は動かさない）。"""
from runtime.local_autopilot import run


def _r(**kw):
    r = {'race_date': '2026-12-29', 'post_current': '2026-12-29T13:40:00+09:00', 'post_changes': []}
    r.update(kw)
    return r


def test_check10_post_change_is_recorded_not_applied():
    r = _r()
    rec = run._record_check10_post(r, {'identity': {'post': ['13:40', '13:50']}}, '2026-12-29T13:32:03+09:00')
    assert rec == {'old': '2026-12-29T13:40:00+09:00', 'new': '2026-12-29T13:50:00+09:00',
                   'observed_at': '2026-12-29T13:32:03+09:00', 'applied': False, 'via': 'CHECK10'}
    assert r['post_changes'] == [rec]
    assert r['post_current'] == '2026-12-29T13:40:00+09:00'


def test_no_change_no_record_and_no_duplicate():
    r = _r()
    assert run._record_check10_post(r, {'identity': {'post': None}}, 'x') is None
    assert run._record_check10_post(r, {'identity': {}}, 'x') is None
    assert run._record_check10_post(r, {}, 'x') is None
    assert run._record_check10_post(r, {'identity': {'post': ['13:40', '13:40']}}, 'x') is None
    assert r['post_changes'] == []
    r2 = _r(post_changes=[{'old': 'a', 'new': '2026-12-29T13:50:00+09:00', 'applied': True}])
    assert run._record_check10_post(r2, {'identity': {'post': ['13:40', '13:50']}}, 'x') is None
    assert len(r2['post_changes']) == 1


def test_single_digit_hour_and_missing_list():
    r = {'race_date': '2026-12-29', 'post_current': '2026-12-29T09:40:00+09:00'}
    rec = run._record_check10_post(r, {'identity': {'post': ['9:40', '9:55']}}, 't')
    assert rec['new'] == '2026-12-29T09:55:00+09:00' and r['post_changes'] == [rec]
