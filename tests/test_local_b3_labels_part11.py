"""B3 eleventh part (2026-12-19 15): FORMAGE（近走の古さ）at weight 0 (n374)."""
from runtime.local_autopilot import b3_labels as b3
from runtime.local_autopilot import ext_connect as ec
from runtime.local_autopilot import ext_model as em

DAY = '2026-12-19'
OLD_GOOD = [{'date': '2026-01-10', 'finish': 1, 'field': 11}, {'date': '2026-12-01', 'finish': 11, 'field': 11}]
OLD_BAD = [{'date': '2026-01-10', 'finish': 11, 'field': 11}, {'date': '2026-12-01', 'finish': 1, 'field': 11}]
FRESH = [{'date': '2026-11-20', 'finish': 1, 'field': 11}, {'date': '2026-12-01', 'finish': 6, 'field': 11}]


def test_direction_and_bands():
    assert b3.labels11({'date': DAY}, OLD_GOOD) == [('FORMAGE', 'DN')]
    assert b3.labels11({'date': DAY}, OLD_BAD) == [('FORMAGE', 'UP')]
    assert b3.labels11({'date': DAY}, FRESH) == [('FORMAGE', 'EQ')]


def test_value_by_hand():
    w1, w2 = 0.30 * 2 ** (-18 / 180), 0.25 * 2 ** (-343 / 180)      # last start 18 days ago (0.0), older 343 days (1.0)
    assert abs(b3.form_age_shift(DAY, OLD_GOOD) - (w2 / (w1 + w2) - 0.25 / 0.55)) < 1e-12


def test_same_gap_changes_nothing_and_future_is_never_read():
    same = [{'date': '2026-12-01', 'finish': f, 'field': 9} for f in (1, 5, 9)]
    assert abs(b3.form_age_shift(DAY, same)) < 1e-12
    future = OLD_GOOD + [{'date': DAY, 'finish': 1, 'field': 11}, {'date': '2026-12-25', 'finish': 1, 'field': 11}]
    assert b3.form_age_shift(DAY, future) == b3.form_age_shift(DAY, OLD_GOOD)


def test_needs_two_placed_starts():
    assert b3.labels11({'date': DAY}, []) == [] and b3.labels11({'date': DAY}, OLD_GOOD[:1]) == []
    dnf = [OLD_GOOD[0], {'date': '2026-12-01', 'finish': None, 'field': 11}]
    assert b3.labels11({'date': DAY}, dnf) == [] and b3.labels11({}, OLD_GOOD) == []


def test_own_component_at_zero():
    c = b3.COMPONENTS11['FORMAGE']
    assert em.CAND_COMPONENTS['FORMAGE'] == c and c in ec.MEASURED and c in ec.FIT_NAMES and ec.DEFAULT_BETA[c] == 0.0
    cur = {'date': DAY, 'venue': 'OHI', 'distance': 1200, 'going': '良', 'sex': '牡', 'pop': 3, 'age': 4}
    h = [dict(p, venue='OHI', distance=1200) for p in OLD_GOOD]
    assert dict(em.cand_labels(cur, h))['FORMAGE'] == 'DN' and 'FORMAGE' not in {n for n, _ in em.labels(cur, h)}
    assert len(set(em.CAND_COMPONENTS.values())) == len(em.CAND_COMPONENTS)


def test_prereg_states_seen_period():
    assert b3.PREREG11['labels'] == ['FORMAGE'] and b3.PREREG11['seen_before'] == '2026-12-19'
    assert 'weight 0.0' in b3.PREREG11['rule']
