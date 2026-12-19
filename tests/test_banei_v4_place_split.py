"""司令部3 2026-12-16 P0-2：影の候補ごとに 2着∈P2・3着∈P3・頭数・条件付き順位を測る（review.place_split_metrics）。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import review  # noqa: E402
import challengers  # noqa: E402


def test_place_split_metrics_basic():
    c = {'roles': {'W': [1, 2], 'P2': [2, 3, 4, 5], 'P3': [3, 4, 5, 6, 7, 8]},
         'second_order': [1, 3, 2, 4, 5, 6, 7, 8, 9, 10], 'third_order': [1, 2, 3, 4, 6, 5, 7, 8, 9, 10]}
    m = review.place_split_metrics(c, 1, 4, 5)        # 1着1・2着4・3着5
    assert m['second_in_p2'] and m['third_in_p3'] and m['field'] == 10
    assert m['place_capture_excess'] == round((1 - 0.4) + (1 - 0.6), 4)
    assert m['second_rank_cond'] == 3                 # 1 を除いた [3,2,4,...] で 4 は3番目
    assert m['third_rank_cond'] == 4                  # 1・4 を除いた [2,3,6,5,...] で 5 は4番目


def test_wider_sets_alone_do_not_raise_excess():
    """頭数を増やすだけでは上がらない：全頭を P2・P3 にすると捕捉は必ず当たるが補正後は0。"""
    allh = list(range(1, 11))
    c = {'roles': {'W': [1], 'P2': allh, 'P3': allh}, 'second_order': allh, 'third_order': allh}
    assert review.place_split_metrics(c, 1, 2, 3)['place_capture_excess'] == 0.0


def test_old_records_without_roles_are_empty():
    assert review.place_split_metrics({'place_order': [1, 2, 3]}, 1, 2, 3) == {}


def test_summary_freezes_roles_and_orders():
    rows = [{'no': n, 'win_rank': n, 'place_rank': n, 'role_w': 'STRONG' if n <= 2 else None,
             'role_p2': 'BUY' if n <= 4 else None, 'role_p3': 'BUY' if n <= 6 else None,
             **({'second_rank': 11 - n, 'third_rank': n} if n else {})} for n in range(1, 9)]
    s = challengers._summary({'rows': rows, 'honmei': 1, 'marks': {}}, {'trio': [], 'exact': [], 'points': 0})
    assert s['roles'] == {'W': [1, 2], 'P2': [1, 2, 3, 4], 'P3': [1, 2, 3, 4, 5, 6]}
    assert s['second_order'] == [8, 7, 6, 5, 4, 3, 2, 1] and s['third_order'] == list(range(1, 9))


def test_dead_heat_place_split_averages_valid_orders():
    """12/19 10R：2着同着（4-1-10・4-10-1）。成立した着順ごとに測って平均する。"""
    c = {'roles': {'W': [4, 2], 'P2': [4, 1, 3], 'P3': [10, 5, 6]},
         'second_order': [4, 1, 2, 3, 5, 6, 7, 8, 9, 10], 'third_order': [10, 5, 6, 1, 2, 3, 4, 7, 8, 9]}
    res = {'order': [4, 1, 10], 'payouts': {'TRIFECTA': {'4-1-10': 60980, '4-10-1': 68870}}}
    m = review.place_split_dead_heat(c, res)
    a, b = review.place_split_metrics(c, 4, 1, 10), review.place_split_metrics(c, 4, 10, 1)
    assert m['dead_heat_orders'] == 2
    assert m['second_in_p2'] == (a['second_in_p2'] + b['second_in_p2']) / 2 == 0.5
    assert m['place_capture_excess'] == round((a['place_capture_excess'] + b['place_capture_excess']) / 2, 4)
    one = review.place_split_dead_heat(c, {'order': [4, 1, 10], 'payouts': {'TRIFECTA': {'4-1-10': 100}}})
    assert one == a                                          # 同着でなければ従来どおり
