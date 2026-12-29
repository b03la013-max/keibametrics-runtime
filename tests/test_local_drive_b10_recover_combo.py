"""B10 n461（Drive KM_LOCAL_20261225_47R 反省 P0）: 発走前の組合せオッズを Recoverability Q の組合せ版に使う（証拠のみ）."""
import inspect

from runtime.local_autopilot import review, robustness

POST = '2026-12-28T15:30:00+09:00'


def _combo(**over):
    c = {'race': 'OHI_20261228_R01', 'post': POST,
         'kinds': {'sanrentan': 'OK', 'sanrenfuku': 'OK', 'umatan': 'MISSING'},
         'audit': {'sanrentan': {'received_at': '2026-12-28T15:22:00+09:00'},
                   'sanrenfuku': {'received_at': '2026-12-28T15:23:10+09:00'}},
         'odds': {'sanrentan': {'1-2-3': 50.0, '2-1-3': 80.0}, 'sanrenfuku': {'1-2-3': 9.5, '1-2-4': 12.0}}}
    c.update(over)
    return c


def test_no_file_keeps_the_win_only_behaviour():
    assert robustness.combo_recover_odds(None) == (None, None)


def test_ok_kinds_received_before_post_are_used():
    odds, st = robustness.combo_recover_odds(_combo())
    assert odds == {'TRIFECTA': {'1-2-3': 50.0, '2-1-3': 80.0}, 'TRIO': {'1-2-3': 9.5, '1-2-4': 12.0}}
    assert st['TRIO']['used'] and st['TRIFECTA']['used']
    assert st['EXACTA'] == {'class': 'MISSING', 'used': False, 'reason': 'MISSING', 'pairs': 0}


def test_received_at_or_after_post_or_untimed_or_rejected_is_not_used():
    c = _combo()
    c['audit']['sanrentan']['received_at'] = POST
    c['audit']['sanrenfuku'] = {}
    odds, st = robustness.combo_recover_odds(c)
    assert odds == {}
    assert st['TRIFECTA']['reason'] == 'RECEIVED_AT_OR_AFTER_POST'
    assert st['TRIO']['reason'] == 'TIME_UNVERIFIED'
    c = _combo()
    c['audit']['sanrentan']['rejected'] = 'RECEIVED_AT_OR_AFTER_POST'
    _, st = robustness.combo_recover_odds(c)
    assert st['TRIFECTA']['reason'].startswith('REJECTED:')
    c = _combo(post=None)
    odds, st = robustness.combo_recover_odds(c)
    assert odds == {} and st['TRIO']['reason'] == 'TIME_UNVERIFIED'


def test_invalid_and_naive_times_are_not_used():
    c = _combo(kinds={'sanrentan': 'INVALID', 'sanrenfuku': 'PARTIAL', 'umatan': 'MISSING'})
    c['audit']['sanrenfuku']['received_at'] = '2026-12-28T15:23:10'   # no timezone
    odds, st = robustness.combo_recover_odds(c)
    assert odds == {} and st['TRIFECTA']['reason'] == 'INVALID' and st['TRIO']['reason'] == 'TIME_UNVERIFIED'


def test_trio_odds_turn_unknown_into_computed():
    tickets = [{'bet_type': 'TRIO', 'selection': [1, 2, 3], 'stake': 100}]
    before = robustness.recoverability(tickets, [1, 2, 3], win_odds={1: 2.0})
    assert before['status'] == 'UNKNOWN' and before['missing'] == {'NO_PRE_RACE_ODDS_TRIO': 6}
    odds, _ = robustness.combo_recover_odds(_combo())
    after = robustness.recoverability(tickets, [1, 2, 3], win_odds={1: 2.0}, odds=odds)
    assert after['status'] == 'COMPUTED' and after['q_min'] == 9.5 and after['evidence_only']


def test_partial_odds_leave_the_missing_outcomes_unknown():
    tickets = [{'bet_type': 'TRIFECTA', 'selection': [1, 2, 3], 'stake': 100},
               {'bet_type': 'TRIFECTA', 'selection': [3, 2, 1], 'stake': 100}]
    odds, _ = robustness.combo_recover_odds(_combo())
    q = robustness.recoverability(tickets, [1, 2, 3], odds=odds)
    assert q['status'] == 'PARTIAL' and q['missing'] == {'NO_PRE_RACE_ODDS_TRIFECTA': 1}


def test_review_reads_the_saved_combo_file_and_never_fails_on_it():
    src = inspect.getsource(review.build)
    assert "odds' / f'{key}.combo.json'" in src
    assert 'combo_recover_odds' in src and "'combo_odds_status'" in src
    assert "except Exception" in src.split('combo_recover_odds', 1)[1][:400]
