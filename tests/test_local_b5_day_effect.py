"""B5 n379: which race days carry a candidate's lead (evidence only)."""
import inspect

from runtime.local_autopilot import auto_promote, multiplicity as m


def _row(day, c, h):
    return {'day': day, 'key': f'OHI_{day}', 'C': (6000, c, c > 0, 60), 'H': (6000, h, h > 0, 60)}


def _days(diffs):
    return [_row(f'd{i:02d}', 3000 + d, 3000) for i, d in enumerate(diffs)]


def test_few_days_ahead_none_behind():
    rows = _days([2000] * 4 + [0] * 14)
    e = m.day_effect(rows, 'C', 'H')
    assert (e['days'], e['differs'], e['ahead'], e['behind']) == (18, 4, 4, 0)
    assert e['few_differs'] and e['loo_min'] > 0
    assert e['sign_flip_p'] == 1 / 16
    assert abs(e['miss_all'] - (14 / 18) ** 18) < 1e-5


def test_lower_bound_positive_with_seven_days_is_marked():
    rows = _days([2000] * 7 + [0] * 23)   # 7 days ahead, 0 behind, 23 without any difference
    assert m.day_block(rows, 'C', 'H')['lower_fixed_looks'] > 0
    assert not m.day_block(rows, 'C', 'H')['few_days']
    assert m.day_effect(rows, 'C', 'H')['few_differs']


def test_one_day_carries_the_lead():
    e = m.day_effect(_days([9000, -1000, -1000, 0]), 'C', 'H')
    assert (e['ahead'], e['behind'], e['differs']) == (1, 2, 3)
    assert e['loo_min'] < 0 < e['loo_max']


def test_no_difference_and_single_day():
    e = m.day_effect(_days([0, 0, 0]), 'C', 'H')
    assert e['differs'] == 0 and e['sign_flip_p'] is None and e['miss_all'] == 1.0
    assert m.day_effect(_days([100]), 'C', 'H')['loo_min'] is None
    assert m.day_effect([], 'C', 'H')['days'] == 0
    assert m._effect_md(e) and m._effect_md(None) == ''


def test_many_days_use_seeded_draws():
    rows = _days([500, -400] * 10)
    a, b = m.day_effect(rows, 'C', 'H', seed='x'), m.day_effect(rows, 'C', 'H', seed='x')
    assert a == b and a['differs'] == 20 and 0 < a['sign_flip_p'] <= 1


def test_promotion_rules_do_not_read_it():
    src = inspect.getsource(auto_promote)
    assert src.count('day_effect') == 2   # only the line that records it
    for fn in (auto_promote.compare, auto_promote.significance_check, auto_promote.looks_check):
        assert 'day_effect' not in inspect.getsource(fn)
