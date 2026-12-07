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
