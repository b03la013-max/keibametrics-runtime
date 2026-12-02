import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import review  # noqa: E402


def _rows():
    return [{'no': 1, 'role_w': True, 'role_p2': True, 'role_p3': True},
            {'no': 2, 'role_w': False, 'role_p2': True, 'role_p3': True},
            {'no': 3, 'role_w': False, 'role_p2': False, 'role_p3': True},
            {'no': 4, 'role_w': False, 'role_p2': False, 'role_p3': False}]


def test_audit_flags_outside_and_unlogged_without_changing_tickets():
    tk = {'exact': [[1, 2, 3], [4, 1, 2]], 'trio': [[1, 2, 3], [1, 2, 4]],
          'removed': [['三連単', [1, 3, 2], 'CAP-STOP-EXACT']]}
    before = repr(tk)
    a = review.role_receipt_audit(_rows(), tk)
    # U = {1-2-3} only (W=1, P2 in {1,2}, P3 in {1,2,3}, distinct horses)
    assert a['U'] == 1 and a['UT'] == 1
    assert a['outside_exact'] == [[4, 1, 2]] and a['outside_trio'] == [[1, 2, 4]]
    assert a['unlogged'] == 0 and a['status'] == 'REVIEW' and a['points'] == 4
    assert repr(tk) == before


def test_audit_clean_and_no_p3():
    tk = {'exact': [[1, 2, 3]], 'trio': [[3, 2, 1]], 'removed': []}
    a = review.role_receipt_audit(_rows(), tk)
    assert a['status'] == 'NO_SET_MISMATCH' and a['unlogged'] == 0
    c = review.role_receipt_audit(_rows(), {'exact': [], 'trio': [[1, 2, 3]], 'removed': []})
    assert c['unlogged'] == 1 and c['status'] == 'REVIEW'      # 三連複にあっても三連単の未採択は理由なしで数える
    rows = [dict(r, role_p3=False) for r in _rows()]
    b = review.role_receipt_audit(rows, {'exact': [], 'trio': [], 'removed': []})
    assert b['no_p3'] and b['status'] == 'REVIEW' and b['U'] == 0


def test_summary_and_markdown():
    rr = {'U': 2, 'UT': 1, 'outside_exact': [[4, 1, 2]], 'outside_trio': [], 'unlogged': 3, 'no_p3': False,
          'points': 2, 'status': 'REVIEW'}
    s = review.role_receipt_summary([{'role_receipt': rr}, {'role_receipt': dict(rr, outside_exact=[], unlogged=0,
                                                                                 status='NO_SET_MISMATCH')}, {}])
    assert s == {'races': 2, 'review': 1, 'outside_exact': 1, 'outside_trio': 0, 'races_outside': 1, 'unlogged': 3}
