"""Drive n518 (Astra HQ3 FAMILY_PFS CP012 TGT): training targets drop withdrawn runners given as strings."""
from runtime.local_autopilot import stat_rank as sr


def test_string_non_starter_removed():
    assert sr._training_target([1, 2, 3, 4], {'order': [1, 2, 3], 'non_starters': ['2']}) == ({2}, [1, 3])


def test_int_non_starter_unchanged_behaviour():
    assert sr._training_target([1, 2, 3, 4], {'order': ['1', '2', '3', '4'], 'non_starters_inferred': [2]}) == ({2}, [1, 3, 4])


def test_normal_race_unchanged():
    assert sr._training_target([1, 2, 3, 4, 5], {'order': [5, 1, 3, 2]}) == (set(), [5, 1, 3])


def test_duplicate_or_bad_order_skips_race():
    assert sr._training_target([1, 2, 3, 4], {'order': [1, 1, 3]}) is None
    assert sr._training_target([1, 2, 3, 4], {'order': [1, True, 3]}) is None
    assert sr._training_target([1, 2, 3, 4], {'order': [1, 'x', 3]}) is None


def test_unreadable_non_starter_ignored():
    assert sr._training_target([1, 2, 3, 4], {'order': [1, 2, 3], 'non_starters': ['取消', None]}) == (set(), [1, 2, 3])
