"""B5 n445（2026-12-22 Drive 精読 HQ3_BAN_CP016）：影の候補と BASE の券面比較が記載順だけの差を変更と数えない。"""
from runtime.banei_autopilot import challengers as C


def _tk(trio, exact, exacta=None, points=12):
    return {'trio': trio, 'exact': exact, 'exacta': exacta or [], 'points': points}


def test_trifecta_listing_order_only_is_same():
    a = _tk([[1, 2, 3]], [[1, 2, 3], [1, 3, 2], [2, 1, 3]])
    b = _tk([[3, 2, 1]], [[2, 1, 3], [1, 2, 3], [1, 3, 2]])
    assert C.ticket_identity(a) == C.ticket_identity(b)


def test_direction_is_kept():
    a = _tk([], [[1, 2, 3]], [[1, 2]])
    assert C.ticket_identity(a) != C.ticket_identity(_tk([], [[2, 1, 3]], [[1, 2]]))
    assert C.ticket_identity(a) != C.ticket_identity(_tk([], [[1, 2, 3]], [[2, 1]]))


def test_exacta_only_difference_is_a_change():
    a = _tk([[1, 2, 3]], [[1, 2, 3]], [[1, 2], [1, 3]])
    b = _tk([[1, 2, 3]], [[1, 2, 3]], [[1, 2], [1, 4]])
    assert C.ticket_identity(a) != C.ticket_identity(b)


def test_metrics_use_identity():
    ev = {'rows': [{'no': n, 'win_rank': n, 'place_rank': n, 'role_w': n == 1, 'role_p2': n == 2, 'role_p3': n == 3}
                   for n in range(1, 7)]}
    res = {'order': [1, 2, 3], 'payouts': {'TRIFECTA': {'1-2-3': 5000}}}
    m1 = C._metrics(ev, _tk([[1, 2, 3]], [[1, 2, 3], [1, 3, 2]]), res)
    m2 = C._metrics(ev, _tk([[2, 1, 3]], [[1, 3, 2], [1, 2, 3]]), res)
    assert m1['tickets'] == m2['tickets'] and m1['return'] == m2['return'] == 5000
