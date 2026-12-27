"""HQ3_LOCAL_CP043 P0（gap n490）：三連単の1着欄の順位抜けを記録する（記録のみ・券面不変）。"""
from runtime.local_autopilot.review import exact_head_ranks, _track


def T(*sel):
    return ('TRIFECTA', list(sel))


def test_top_k_exact():
    r = exact_head_ranks([5, 3, 8, 1, 2], [T(5, 3, 8), T(3, 5, 8), T(8, 5, 3)])
    assert r == {'heads': 3, 'head_ranks': [1, 2, 3], 'unranked_heads': [], 'top_k_exact': True,
                 'holes': [], 'top1_absent': False}


def test_hole_and_top1_absent():
    r = exact_head_ranks([5, 3, 8, 1, 2], [T(3, 5, 8), T(1, 5, 3)])
    assert r['head_ranks'] == [2, 4]
    assert r['holes'] == [1, 3]
    assert r['top1_absent'] is True and r['top_k_exact'] is False


def test_no_trifecta_is_none():
    assert exact_head_ranks([1, 2, 3], [('TRIO', [1, 2, 3]), ('EXACTA', [1, 2])]) is None


def test_unranked_head_is_separate():
    r = exact_head_ranks([1, 2, 3], [T(1, 2, 3), T(9, 1, 2)])
    assert r['unranked_heads'] == [9] and r['head_ranks'] == [1]
    assert r['top_k_exact'] is False and r['holes'] == []


def test_track_records_field_without_changing_tickets():
    tickets = [T(2, 1, 3), T(3, 1, 2)]
    out = _track('FORMAL', [1, 2, 3, 4], {1: ['W'], 2: ['W', 'P2'], 3: ['P2', 'P3']}, tickets, [2, 1, 3], {})
    assert out['evaluation']['exact_head_ranks']['holes'] == [1]
    assert tickets == [T(2, 1, 3), T(3, 1, 2)]
