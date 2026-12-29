"""Drive n519 (Astra HQ3 LOCAL CP084): a scalar order / non-starter field is not read char by char."""
from runtime.local_autopilot import stat_rank as sr


def test_scalar_non_starter_skips_race_instead_of_removing_runner_1():
    # "10" used to be read as '1','0' and removed runner 1 from the target.
    assert sr._training_target(list(range(1, 13)), {'order': [1, 8, 5, 2], 'non_starters': '10'}) is None
    assert sr._training_target(list(range(1, 13)), {'order': [1, 8, 5], 'non_starters_inferred': '12'}) is None
    assert sr._training_target(list(range(1, 13)), {'order': [1, 8, 5], 'non_starters': 10}) is None


def test_scalar_order_skips_race():
    assert sr._training_target([1, 2, 3, 4], {'order': '123'}) is None
    assert sr._training_target([1, 2, 3, 4], {'order': (1, 2, 3)}) is None
    assert sr._training_target([1, 2, 3, 4], 'not a dict') is None


def test_list_fields_unchanged():
    assert sr._training_target(list(range(1, 13)), {'order': [1, 8, 5, 2], 'non_starters': ['10']}) == ({10}, [1, 8, 5])
    assert sr._training_target(list(range(1, 13)), {'order': [1, 8, 5], 'non_starters': None}) == (set(), [1, 8, 5])
    assert sr._training_target(list(range(1, 13)), {'order': [1, 8, 5], 'non_starters': []}) == (set(), [1, 8, 5])
