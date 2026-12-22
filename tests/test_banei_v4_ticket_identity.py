"""B5 n445・n447（2026-12-22 Drive 精読 HQ3_BAN_CP016）：影の候補と BASE の券面比較が記載順だけの差を変更と数えない。
同額群の比較（same_stake_bridge）に BASE の違う参考値を入れない。記録のみ（本番・券面・精算は不変）。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import challengers as C  # noqa: E402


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


# ---- B5 n447（HQ3_BAN_CP016 B16_BRIDGE）：BASE の違う参考値どうしを同額群の比較に入れない ----
def _rows(base_return):
    return [{'day': '2026-12-21', 'key': str(i), 'same_stake': True, 'stake_base': 1200, 'stake_cand': 1200,
             'return_base': base_return[i], 'return_cand': 500} for i in range(len(base_return))]


def test_bridge_rejects_different_base_config():
    a = {'base_config_sha': 'aaa', 'rows': _rows([0, 0])}
    b = {'base_config_sha': 'bbb', 'rows': _rows([0, 0])}
    br = C.same_stake_bridge(a, b)
    assert br['status'] == 'CROSS_CONFIG_INVALID' and br['comparable'] == 0


def test_bridge_excludes_races_whose_base_differs():
    a = {'base_config_sha': 'aaa', 'rows': _rows([0, 300, 0])}
    b = {'base_config_sha': 'aaa', 'rows': _rows([0, 0, 0])}
    br = C.same_stake_bridge(a, b)
    assert br['status'] == 'BASE_MISMATCH_EXCLUDED'
    assert br['base_mismatch'] == {'races': 1, 'keys': ['2026-12-21/1']}
    assert br['comparable'] == 2 and br['both']['races'] == 2 and br['both']['a_minus_b'] == 0
    same = C.same_stake_bridge(b, b)
    assert same['status'] == 'OK' and same['base_mismatch']['races'] == 0 and same['comparable'] == 3
