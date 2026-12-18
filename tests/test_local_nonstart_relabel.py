"""取消/除外 horses stored as 競走中止 (records before 2026-12-07) are not starts, in the evidence tables and (Owner 2026-12-18) the EXT inputs."""
import copy
import json

from runtime.local_autopilot import hist_stats as hs
from runtime.local_autopilot import pop_structures as ps


def _rec(no=1):
    def row(n, order, lead, weight='450 +2'):
        return {'horse_id': f'h{n}', 'order': order, 'position': str(n), 'number': str(n), 'horse': f'馬{n}',
                'state': '牡4 /鹿毛', 'weightTax': '55.0', 'weight': weight, 'jockey': '騎手 (所属)', 'time': '1:30.0',
                'lead': lead, 'spurt': '38.0', 'tamer': '師', 'rank': str(n) if order != '-' else '-'}
    return {'venue_id': 'KNZ', 'race_date': '2026-11-16', 'race_no': no,
            'header': {'surface': 'DIRT', 'distance': 1400, 'going': '良', 'race_name': 'C2', 'corners': []},
            'rows': [row(1, '1', ''), row(2, '2', '1'), row(3, '3', '2'), row(4, '-', '取消', '-'), row(5, '-', '中止')],
            'result': {'order': [1, 2, 3], 'non_starters': [], 'did_not_finish': [4, 5],
                       'payouts': {'WIN': {'1': 200}, 'TRIFECTA': {'1-2-3': 900}}}}


def test_only_cancelled_horse_is_moved_and_input_is_untouched():
    rec = _rec()
    before = copy.deepcopy(rec)
    new, gone = hs.relabel_nonstarters(rec)
    assert gone == [4] and rec == before
    assert new['result']['non_starters'] == [4] and new['result']['did_not_finish'] == [5]
    assert hs.relabel_nonstarters(new) == (new, [])          # idempotent
    race = next(iter(hs.from_rakuten_backfill(new).values()))
    assert race['field'] == 4
    assert {r['no']: r['status'] for r in race['runners']} == {1: 'RAN', 2: 'RAN', 3: 'RAN', 4: 'SCRATCH', 5: 'DNF'}


def test_load_sources_drops_cancelled_and_leaves_files_and_nar_races_unchanged(tmp_path):
    d = tmp_path / 'backfill' / 'results' / '2026-11-16'
    d.mkdir(parents=True)
    for n in (1, 2):
        (d / f'KNZ_0{n}.json').write_text(json.dumps(_rec(n), ensure_ascii=False))
    before = [p.read_bytes() for p in sorted(d.glob('*.json'))]
    raw, _ = hs.load_sources(tmp_path)                       # what the production EXT tables read
    assert [r['field'] for r in raw.values()] == [4, 4]
    assert [p.read_bytes() for p in sorted(d.glob('*.json'))] == before
    k1, k2 = sorted(raw)
    raw[k2] = dict(raw[k2], source='NAR_OFFICIAL_CSV', field=5)
    assert hs.relabel_evidence(tmp_path, raw) == {'races': 1, 'horses': 1}
    assert raw[k1]['field'] == 4 and raw[k2]['field'] == 5
    again, _ = hs.load_sources(tmp_path)
    assert [r['field'] for r in again.values()] == [4, 4]


def test_pop_structures_field_excludes_cancelled(tmp_path):
    new, _ = hs.relabel_nonstarters(_rec())
    assert ps.fav_tri2(new)[0]['field'] == 4


def test_race_stored_without_a_result_is_kept(tmp_path):
    d = tmp_path / 'backfill' / 'results' / '2026-12-06'
    d.mkdir(parents=True)
    (d / 'KNZ_01.json').write_text(json.dumps(dict(_rec(), result=None), ensure_ascii=False))
    races, _ = hs.load_sources(tmp_path)
    race = next(iter(races.values()))
    assert race['field'] == 4 and [r['no'] for r in race['runners'] if r['status'] == 'SCRATCH'] == [4]
