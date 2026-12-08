"""12/08 全47R反省 P0③（水沢6R）：順序ペアの構造被覆と馬単券の的中を分ける列（証拠のみ）。"""
from runtime.local_autopilot import review


def test_trifecta_only_is_not_exacta_hit():
    t = [('TRIFECTA', [7, 9, 4]), ('EXACTA', [4, 7])]
    c = review.delivered_coverage(t, [7, 9, 4], {'effective_invest': 6000, 'payout': 21340})
    assert c['ordered_pair_ticket_coverage'] is True
    assert c['ordered_pair_coverage_via'] == 'TRIFECTA_ONLY'
    assert c['exacta_ticket_hit'] is False


def test_exacta_hit_via_exacta():
    t = [('EXACTA', [5, 2]), ('TRIFECTA', [5, 2, 8])]
    c = review.delivered_coverage(t, [5, 2, 8], {'effective_invest': 6000, 'payout': 45510})
    assert c['ordered_pair_coverage_via'] == 'EXACTA' and c['exacta_ticket_hit'] is True


def test_no_coverage():
    c = review.delivered_coverage([('EXACTA', [1, 2])], [3, 1, 2], {'effective_invest': 100, 'payout': 0})
    assert c['ordered_pair_ticket_coverage'] is False and c['ordered_pair_coverage_via'] is None
    assert c['exacta_ticket_hit'] is False
