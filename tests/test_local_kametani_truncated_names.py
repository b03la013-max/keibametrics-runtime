"""2026-12-28: NAR cards cut sire names at 11 chars, so long sires never matched the kametani rules."""
from runtime.local_autopilot import bloodline_kametani as bk


def test_truncated_sire_matches_unique_prefix():
    t = bk.table()
    assert 'デクラレーションオブウォー' in t
    assert bk.get(t, 'デクラレーションオブウ') is t['デクラレーションオブウォー']
    assert bk.get(t, 'デクラレーションオブウォー') is t['デクラレーションオブウォー']


def test_short_names_do_not_prefix_match():
    assert bk.get({'ダイワメジャー': 1}, 'ダイワ') is None
    assert bk.get({'ABCDEFGHIJKX': 1, 'ABCDEFGHIJKY': 2}, 'ABCDEFGHIJK') is None   # ambiguous
    assert bk.same('デクラレーションオブウ', 'デクラレーションオブウォー')
    assert not bk.same('ダイワ', 'ダイワメジャー')


def test_race_evidence_covers_truncated_sire():
    race = {'surface': 'D', 'distance': 1400, 'going': '良', 'venue_id': '00', 'race_date': '2026-12-28'}
    runners = [{'horse_no': 1, 'sire': 'デクラレーションオブウ', 'damsire': None, 'starts': []}]
    ev = bk.race_evidence(race, runners)
    assert ev['covered_runners'] == 1
    assert ev['by_horse']['1']['sire'] == 'デクラレーションオブウォー'
