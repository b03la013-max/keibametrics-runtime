"""B5 n450（2026-12-22 Drive 精読 HQ3_BAN_CP017 B17_INTEGRITY・B17_CANDIDATE.diff）：同額群の比較（same_stake_bridge）の
入口照合。重複行・金額の矛盾・券種別点数の違い・ヘッダ件数の不一致は比較不成立。記録のみ（本番・券面・精算は不変）。"""
import copy
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import challengers as C  # noqa: E402


def _row(key, same=True, sb=1200, sc=1200, rb=0, rc=500, shape=True):
    r = {'day': '2026-12-21', 'key': key, 'same_stake': same, 'stake_base': sb, 'stake_cand': sc,
         'return_base': rb, 'return_cand': rc}
    if shape:
        r['shape_base'] = [4, 8, 0, sb]
        r['shape_cand'] = [4, 8, 0, sc] if same else [5, 7, 0, sc]
    return r


def _ref(rows, header=True):
    out = {'base_config_sha': 'aaa', 'rows': rows}
    if header:
        out['all'] = {'races': len(rows)}
    return out


def test_valid_reference_still_ok():
    br = C.same_stake_bridge(_ref([_row('1'), _row('2')]), _ref([_row('1'), _row('2')]))
    assert br['status'] == 'OK' and br['comparable'] == 2 and br['both']['a_minus_b'] == 0


def test_duplicate_key_is_invalid():
    """後勝ちで差 −500円にも 0円にもなる架空2行（CP017）を比較しない。"""
    a = _ref([_row('1', rc=500), _row('1', rc=0)])
    br = C.same_stake_bridge(a, _ref([_row('1')]))
    assert br['status'] == 'INVALID_REFERENCE' and br['comparable'] == 0
    assert br['invalid']['a'] == 'DUPLICATE_KEY' and br['invalid']['b'] is None


def test_amount_and_header_checks():
    cases = {
        'SAME_STAKE_AMOUNT_DIFFERS': _ref([_row('1', sc=1500, shape=False)]),
        'AMOUNT_NOT_NONNEGATIVE_INT': _ref([_row('1', rb=-1)]),
        'SAME_STAKE_NOT_BOOL': _ref([dict(_row('1'), same_stake='yes')]),
        'KEY_MISSING': _ref([dict(_row('1'), key='')]),
        'SAME_STAKE_SHAPE_DIFFERS': _ref([dict(_row('1'), shape_cand=[5, 7, 0, 1200])]),
        'SHAPE_MISSING': _ref([dict(_row('1'), shape_cand=None, shape_base=[1])]),
    }
    for why, ref in cases.items():
        br = C.same_stake_bridge(ref, _ref([_row('1')]))
        assert br['status'] == 'INVALID_REFERENCE' and br['invalid']['a'] == why, why
    bad = _ref([_row('1'), _row('2')]); bad['all'] = {'races': 3}
    assert C.same_stake_bridge(bad, None)['invalid']['a'] == 'HEADER_COUNT_MISMATCH'
    assert C.same_stake_bridge({'rows': 'x'}, None)['invalid']['a'] == 'ROWS_NOT_LIST'


def test_none_and_old_rows_without_shape_keep_working():
    assert C.same_stake_bridge(None, None)['comparable'] == 0
    old = _ref([_row('1', shape=False), _row('2', same=False, sc=1500, shape=False)], header=False)
    br = C.same_stake_bridge(old, copy.deepcopy(old))
    assert br['status'] == 'OK' and br['comparable'] == 2 and br['neither']['races'] == 1


def test_reference_rows_carry_shape(tmp_path):
    r = C.reference(tmp_path, {}, production={'patch': {'MARKET_W': 0.5}}, keep_rows=True)
    for row in (r or {}).get('rows') or []:
        assert 'shape_base' in row and 'shape_cand' in row
