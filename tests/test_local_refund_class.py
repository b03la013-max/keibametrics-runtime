"""ChatGPT 12/07 P0-01/02/05: non-starters reach the review; full refund is not NO_TICKETS; stat-model exclusions listed."""
import json

from runtime.local_autopilot import review


def test_outcome_class_four_cases():
    assert review.outcome_class({'abandoned': True, 'invest': 600}) == 'CALLED_OFF'
    assert review.outcome_class({'invest': 0, 'refund': 0, 'effective_invest': 0}) == 'NO_BET_PRESTART'
    assert review.outcome_class({'invest': 700, 'refund': 700, 'effective_invest': 0, 'payout': 0}) == 'FULL_REFUND'
    assert review.outcome_class({'invest': 6000, 'refund': 3900, 'effective_invest': 2100, 'payout': 1110}) \
        == 'PARTIAL_REFUND_HIT'
    assert review.outcome_class({'invest': 6000, 'refund': 0, 'effective_invest': 6000, 'payout': 0}) == 'MISS'


def test_zero_reason():
    assert review._zero_reason({'invest': 700, 'refund': 700}, 0) == 'FULL_REFUND_NON_STARTER'
    assert review._zero_reason({'invest': 0}, 0) == 'NO_TICKETS'
    assert review._zero_reason({'invest': 600}, 600) is None


def test_non_starters_from_result_files(tmp_path):
    (tmp_path / 'formal').mkdir()
    (tmp_path / 'formal' / 'NGY_07.result.json').write_text(json.dumps({'non_starters': [2, 5]}))
    st = review._with_non_starters(tmp_path, 'NGY_07', {'order': [7, 9, 4]})
    assert st['non_starters'] == [2, 5] and st['order'] == [7, 9, 4]
    assert review._with_non_starters(tmp_path, 'X_01', {'order': [1]}) == {'order': [1]}


def test_stat_model_lists_excluded(monkeypatch, tmp_path):
    from runtime.local_autopilot import stat_model as m
    r = m.Race()
    r.day, r.key, r.lp, r.static, r.paper, r.delivered = '2026-12-07', 'MIZ_01', None, [1], [1], [('三連複', [1, 2, 3])]
    monkeypatch.setattr(m, '_load', lambda p: {'status': 'OK'})
    ev = m.evaluate(tmp_path, races=[r], models={m.monday(r.day): {'status': 'OK'}})
    assert ev['races'] == 0
    assert ev['excluded'] == [{'day': '2026-12-07', 'key': 'MIZ_01', 'reasons': ['NO_FROZEN_MARKET_ODDS']}]


def test_excl_family_drops_bottom_horses_and_refills():
    from runtime.local_autopilot import formal_mix as fm
    summ = {'ranking': [str(i) for i in range(1, 11)], 'roles': {str(i): ['W', 'P2'] if i <= 2 else ['P3'] for i in range(1, 11)},
            '_stat': {'both': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]}, '_market_order': [10, 1, 2, 3],
            'signed_final_tickets': [{'bet_type': 'TRIO', 'selection': [1, 2, c]} for c in range(3, 11)]}
    base = [('TRIO', [1, 2, 9]), ('TRIO', [1, 2, 3])]
    out = fm.gen_variant(summ, 'GEN:EXCL:k=3', base)
    flat = {h for _, s in out for h in s}
    assert 9 not in flat and 8 not in flat and 7 not in flat   # bottom 3 excluding the market head 10
    assert out == [('TRIO', [1, 2, 3]), ('TRIO', [1, 2, 4])]   # 60-point base, 1-2-9 replaced from the signed MEC
