import json

from runtime.local_autopilot import model_eligibility as me


def _full(flat=(), n=4, unresolved=0):
    req = ['HPI-L', 'CFIg-L', 'TRI', 'CCI', 'BVIg-L', 'NCI', 'HCS', 'RSI', 'PRI']
    rs = []
    for i in range(1, n + 1):
        rs.append({'no': i, 'indices': {k: (50.0 if k in flat else 40.0 + i) for k in req}})
    return {'required_indices': req, 'runners': rs, 'full_numerical_closure': True,
            'numeric_coverage': {'unresolved_count': unresolved, 'ruled_hold_count': 0}}


KRS_OK = {'receipt': {'status': 'EXECUTED'}}
PRED = {'saved_at': '2026-12-01T13:25:17+09:00', 'ticket_sha256': 'a'}
RES = {'prediction_saved_at': '2026-12-01T13:25:17+09:00', 'ticket_sha256': 'a',
       'settled_at': '2026-12-01T15:00:00+09:00', 'order': [1, 2, 3]}


def test_clean_race_is_eligible_and_common_flat_sources_do_not_exclude():
    e = me.race_eligibility(PRED, _full(flat=('TRI', 'CCI', 'BVIg-L')), KRS_OK, RES)
    assert e['eligible'] and e['reasons'] == []
    assert set(e['flat']) == {'TRI', 'CCI', 'BVIg-L'}
    # RISK / DIAG indices are never counted as flat ability indices
    e = me.race_eligibility(PRED, _full(flat=('RSI', 'PRI')), KRS_OK, RES)
    assert e['flat'] == []


def test_reasons():
    assert 'CORE_INDEX_FLAT' in me.race_eligibility(PRED, _full(flat=('HPI-L',)), KRS_OK, RES)['reasons']
    many = me.race_eligibility(PRED, _full(flat=('TRI', 'CCI', 'BVIg-L', 'NCI', 'HCS')), KRS_OK, RES)
    assert many['reasons'] == ['INDEX_FLAT_MANY']
    assert 'INDEX_UNRESOLVED' in me.race_eligibility(PRED, _full(unresolved=1), KRS_OK, RES)['reasons']
    assert 'KRS_NOT_EXECUTED' in me.race_eligibility(PRED, _full(), None, RES)['reasons']
    assert 'KRS_NOT_EXECUTED' in me.race_eligibility(PRED, _full(), {'receipt': {'status': 'FAILED'}}, RES)['reasons']
    bad = dict(RES, ticket_sha256='b')
    assert 'FREEZE_MISMATCH' in me.race_eligibility(PRED, _full(), KRS_OK, bad)['reasons']
    early = dict(RES, settled_at='2026-12-01T13:00:00+09:00')
    assert 'FREEZE_MISMATCH' in me.race_eligibility(PRED, _full(), KRS_OK, early)['reasons']
    # missing full29 stays UNKNOWN, never treated as clean
    assert me.race_eligibility(PRED, None, KRS_OK, RES)['reasons'] == ['INDEX_UNKNOWN']


def test_day_split_and_files(tmp_path):
    d = tmp_path / '2026-12-01'
    (d / 'formal').mkdir(parents=True)
    for key, flat, pfs in (('KNZ_01', (), 80.0), ('KNZ_02', ('HPI-L',), 20.0)):
        (d / f'{key}.json').write_text(json.dumps(PRED))
        (d / f'{key}.result.json').write_text(json.dumps(dict(RES, pfs=pfs, win_hit=key == 'KNZ_01')))
        (d / 'formal' / f'{key}.full29.json').write_text(json.dumps(_full(flat=flat)))
        (d / 'formal' / f'{key}.krs_run_receipt.json').write_text(json.dumps(KRS_OK))
    o = me.write_daily(d)
    assert o['settled'] == 2 and o['eligible'] == 1
    assert o['eligible_only']['pfs_mean'] == 80.0 and o['ineligible_only']['pfs_mean'] == 20.0
    assert o['all']['races'] == 2 and o['production_effect'].startswith('NONE')
    assert (d / 'review' / 'model_eligibility.md').read_text().count('KNZ_02') == 1
