"""Corner names of the result page: '3コーナー' and '3角' are both read by the evidence (2026-12-20, B5)."""
import json

from runtime.local_autopilot import hist_stats as hs
from runtime.local_autopilot import krs_calib as kc

SAG1750 = [['3角', '2,1,3'], ['4角', '2,1,3'], ['1角', '2,3,1'], ['2角', '2,3,1'], ['3角', '3,2,1'], ['4角', '3,1,2']]


def _rec(venue, corners, day='2026-12-20'):
    return {'venue_id': venue, 'race_date': day, 'race_no': 5, 'header': {'distance': 1750, 'corners': corners},
            'result': {'order': [3, 1, 2], 'payouts': {}, 'non_starters': []},
            'rows': [{'number': str(i), 'position': str(i), 'horse': f'h{i}', 'order': str(o), 'state': '牡 4', 'rank': str(i)}
                     for i, o in ((1, 2), (2, 3), (3, 1))]}


def test_names():
    assert len(hs.official_corners(SAG1750)) == 6                       # two laps keep both passes, in running order
    assert hs.official_corners([['正面', '1,2'], ['2周3角', '2,1'], ['直線', '1,2'], ['向正面', '1,2']]) == ['2,1']
    mixed = [['最初の直線', '1,2'], ['第2コーナー', '2,1'], ['第4コーナー', '1,2']]
    assert hs.official_corners(mixed) == hs.official_corners(mixed, kaku=False) == ['2,1', '1,2']
    assert hs.official_corners(None) == []


def test_evidence_reads_kaku_and_production_default_is_unchanged(tmp_path):
    for v, c in (('SAG', SAG1750), ('MIZ', [['3コーナー', '1,2,3'], ['4コーナー', '3,1,2']])):
        d = tmp_path / 'backfill' / 'results' / '2026-12-20'
        d.mkdir(parents=True, exist_ok=True)
        (d / f'{v}_05.json').write_text(json.dumps(_rec(v, c)))
    old, _ = hs.load_sources(tmp_path)                                  # what the production EXT tables read
    new, _ = hs.load_sources(tmp_path, kaku=True)
    assert old['SAG_20261220_R05']['first_corner'] == {} and old['SAG_20261220_R05']['last_corner'] == {}
    assert new['SAG_20261220_R05']['first_corner'] == {2: 1, 1: 2, 3: 3}
    assert new['SAG_20261220_R05']['last_corner'] == {3: 1, 1: 2, 2: 3}
    assert old['MIZ_20261220_R05'] == new['MIZ_20261220_R05']


def test_krs_calib_reads_kaku():
    assert kc._corners({'corners': SAG1750}) == ({2: 1, 1: 2, 3: 3}, {3: 1, 1: 2, 2: 3})
    assert kc._corners({'corners': []}) == (None, None)
