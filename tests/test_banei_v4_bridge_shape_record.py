"""B5 n456・n457（2026-12-22 Drive 精読 HQ3_BAN_CP018 B18_SHAPE・B18_RECORD）。記録のみ（本番・券面・精算・判定は不変）。
n457：同額群の比較（same_stake_bridge）が形（三連複・三連単・馬単の点数と総額）の中身を見ず、空・型違い・負数・総額の
食い違いを通していた。BASE の金額が同じでも券種別点数が違う左右の基準は BASE 不一致として外す。
n456：(n)(3) の開催日ごとの記録が登録境界を文字列で比べていた（ミリ秒表示・オフセット違いで前後が逆転）。
(n)(4) の記録が影の券・review の行が0件でも complete になっていた。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import challengers as C  # noqa: E402
import registry  # noqa: E402
import seqtest_sim as S  # noqa: E402


def _row(key, sb=1200, shape_b=None, shape_c=None, rb=0, rc=500):
    return {'day': '2026-12-21', 'key': key, 'same_stake': True, 'stake_base': sb, 'stake_cand': sb,
            'return_base': rb, 'return_cand': rc,
            'shape_base': shape_b or [4, 8, 0, sb], 'shape_cand': shape_c or [4, 8, 0, sb]}


def _ref(rows, sha='aaa'):
    return {'base_config_sha': sha, 'all': {'races': len(rows)}, 'rows': rows}


def test_shape_contents_are_checked():
    bad_shapes = {
        'empty_allocation': [0, 0, 0, 1200],            # 総額だけあって券種の点数が空
        'bool': [4, 8, False, 1200],
        'float': [4.0, 8, 0, 1200],
        'string': ['4', 8, 0, 1200],
        'negative': [16, -4, 0, 1200],
        'short': [4, 8, 1200],
        'total_vs_stake': [4, 8, 0, 1300],             # 形の総額と行の投資額が違う
        'total_vs_points': [4, 7, 0, 1200],            # 総額≠100円×点数の合計
    }
    for name, shape in bad_shapes.items():
        br = C.same_stake_bridge(_ref([_row('1', shape_b=shape, shape_c=shape)]), _ref([_row('1')]))
        assert br['status'] == 'INVALID_REFERENCE' and br['invalid']['a'] == 'SHAPE_INVALID', name


def test_valid_shapes_unchanged():
    br = C.same_stake_bridge(_ref([_row('1'), _row('2')]), _ref([_row('1'), _row('2')]))
    assert br['status'] == 'OK' and br['comparable'] == 2


def test_same_money_but_different_base_shape_is_base_mismatch():
    """左右で BASE の金額・払戻が同じでも券種別点数が違う（三連複26・三連単4 と 18・12 の型）なら同じ BASE と見ない。"""
    a = _ref([_row('1', sb=3000, shape_b=[26, 4, 0, 3000], shape_c=[26, 4, 0, 3000]), _row('2')])
    b = _ref([_row('1', sb=3000, shape_b=[18, 12, 0, 3000], shape_c=[18, 12, 0, 3000]), _row('2')])
    br = C.same_stake_bridge(a, b)
    assert br['status'] == 'BASE_MISMATCH_EXCLUDED' and br['base_mismatch']['races'] == 1 and br['comparable'] == 1


def _p3(post, day='2026-12-19', br=0, cr=1000):
    return ({'stake': 3000, 'return': br}, {'stake': 3000, 'return': cr},
            {'day': day, 'post': post, 'key': post[11:13] if isinstance(post, str) else None})


def test_money_record_compares_instants_not_strings():
    reg = registry.ROLLBACK_MONEY['registered_at']           # '2026-12-14T23:50:00+09:00'
    assert reg == '2026-12-14T23:50:00+09:00'
    same_ms = '2026-12-14T23:50:00.000+09:00'                # 同じ瞬間（文字列では登録後に見える）
    utc_after = '2026-12-14T14:55:00Z'                       # 23:55 JST＝登録後（文字列では前に見える）
    utc_before = '2026-12-14T14:45:00+00:00'                 # 23:45 JST＝登録前
    assert same_ms > reg and utc_after < reg                 # 文字列比較の誤り
    sk = {}
    g = S.money_guard_by_day([_p3(same_ms, '2026-12-14'), _p3(utc_after, '2026-12-14'),
                              _p3(utc_before, '2026-12-14')], sk)
    assert [x['day'] for x in g] == ['2026-12-14'] and g[0]['races'] == 1 and sk == {}


def test_money_record_skips_unreadable_times():
    sk = {}
    g = S.money_guard_by_day([_p3('2026-12-19T14:00:00+09:00'), _p3(None), _p3('2026-12-19T14:00:00'),
                              _p3('2026-12-19T14:00:00-00:00'), _p3('not a time')], sk)
    assert sum(x['races'] for x in g) == 1 and sk == {'post_time_invalid': 4}


def test_split_record_not_complete_without_rows():
    full = {'roles': {'W': [1]}, 'second_order': [1, 2], 'third_order': [1, 2]}
    ok = {k: 1 for k in S.SPLIT_REVIEW_KEYS}
    assert not S.split_record_gaps([], [])['complete']
    assert not S.split_record_gaps([{'candidates': {'BASE': full}}], [])['complete']
    assert not S.split_record_gaps([], [{'shadow': {'BASE': ok}}])['complete']
    g = S.split_record_gaps([{'candidates': {'BASE': full}}], [{'shadow': {'BASE': ok}}])
    assert g['complete'] and g['has_rows']
