from runtime.local_autopilot import key_audit as ka


def _race(rid, d, src, runners):
    return {'race_id': rid, 'date': d, 'venue': 'OHI', 'race_no': 1, 'source': src, 'runners': runners}


def _r(no, name, hk, status='RAN'):
    return {'no': no, 'name': name, 'horse_key': hk, 'status': status}


def test_cross_namespace_gap_is_counted():
    races = {
        'a': _race('a', '2026-10-01', 'NAR_OFFICIAL_CSV', [_r(1, 'アオ', 'アオ|2023/03/01'), _r(2, 'アカ', 'アカ|2023/04/01')]),
        'b': _race('b', '2026-11-05', 'RAKUTEN_RESULT_PAGE', [_r(1, 'アオ', 'RKT:1'), _r(2, 'キイ', 'RKT:2'),
                                                            _r(3, 'アカ', 'RKT:3', 'SCRATCH')]),
        'c': _race('c', '2026-11-20', 'RAKUTEN_RESULT_PAGE', [_r(1, 'アオ', 'RKT:1'), _r(2, 'キイ', 'RKT:2')]),
    }
    a = ka.audit(races)
    rows = {(r['ns'], r['month']): r for r in a['rows']}
    nov = rows[('RKT', '2026-11')]
    assert nov['starts'] == 4                       # scratched horse excluded
    assert nov['prev_by_key'] == 2                  # race c, both horses (Rakuten history)
    assert nov['prev_by_name'] == 3                 # + アオ in race b via the NAR start
    assert nov['cross_ns_only'] == 1
    assert rows[('NAR', '2026-10')]['prev_by_key'] == 0


def test_same_name_other_horse_is_ambiguous_and_same_race_not_history():
    races = {
        'a': _race('a', '2026-10-01', 'NAR_OFFICIAL_CSV', [_r(1, 'アオ', 'アオ|2020/01/01'), _r(2, 'アオ', 'アオ|2023/03/01')]),
        'b': _race('b', '2026-10-10', 'NAR_OFFICIAL_CSV', [_r(1, 'アオ', 'アオ|2023/03/01')]),
    }
    a = ka.audit(races)
    r = {(x['ns'], x['month']): x for x in a['rows']}[('NAR', '2026-10')]
    assert r['prev_by_key'] == 1 and r['name_ambiguous'] == 1     # same-race twin is not history
    assert a['names_with_multiple_keys'] == 1


def test_write_never_raises(tmp_path):
    assert ka.write(tmp_path, {'x': {'date': None}}) is None
    a = ka.write(tmp_path, {})
    assert a['total']['starts'] == 0 and (tmp_path / 'hist_key_audit.md').exists()
