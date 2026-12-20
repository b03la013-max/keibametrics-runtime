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
    assert kc._corners({'corners': SAG1750}) == ({2: 1, 1: 2, 3: 3}, {3: 1, 1: 2, 2: 3}, None)
    assert kc._corners({'corners': []}) == (None, None, None)


def test_first_site_and_stage_compares_the_same_corner():
    """#798: the first order of a 3角→4角 race is the 3角, not the 1角."""
    assert [hs.first_site([0] * n) for n in (0, 1, 2, 3, 4, 6)] == [None, '4角', '3角', '2角', '1角', None]
    pos = {h: {'1角': {'median': a}, '3角': {'median': b}, '4角': {'median': b}} for h, a, b in ((1, 2, 3), (2, 1, 4), (3, 4, 1), (4, 3, 2))}
    act = {2: 1, 1: 2, 4: 3, 3: 4}
    row = {'pos': pos, 'first_corner': act, 'last_corner': act}
    st = kc._stage([dict(row, first_site='3角')])
    assert st['1角']['horses'] == 0 and st['3角']['mae_positions'] == 2.0 and st['predicted_leader_led_1角'] is None
    st = kc._stage([dict(row, first_site='1角'), dict(row, first_site=None)])
    assert st['1角']['horses'] == 4 and st['1角']['mae_positions'] == 0.0 and st['first_site'] == {'1角': 1, 'AMBIGUOUS': 1}


def test_compare_variants_uses_the_common_races_only(monkeypatch):
    """#800: a race without the formal KRS counts for neither side."""
    from runtime.local_autopilot import krs_research
    base = {'venue': 'MIZ', 'order': [1, 2, 3, 4, 5], 'krs_t3': {h: 0.5 for h in range(1, 6)}, 'pos': {}, 'formal_rank': [1, 2, 3, 4, 5],
            'first_corner': None, 'last_corner': None, 'krs_w': {h: 0.2 for h in range(1, 6)}}
    formal = [dict(base, day='2026-12-01', key=f'MIZ_{i:02d}') for i in range(1, 4)]
    extra = dict(base, day='2026-12-01', key='MIZ_04', krs_w={1: 0.9, 2: 0.025, 3: 0.025, 4: 0.025, 5: 0.025})
    monkeypatch.setattr(kc, 'races', lambda root, research=None: formal if research is None else
                        ([dict(r) for r in formal] + [extra] if research == next(iter(krs_research.VARIANTS)) else []))
    name = next(iter(krs_research.VARIANTS))
    row = kc.compare_variants('x')[name]
    assert row['formal']['races'] == row[name]['races'] == 3 and row['formal']['log_loss'] == row[name]['log_loss']
