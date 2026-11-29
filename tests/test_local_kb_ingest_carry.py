import gzip, hashlib, json

from runtime.capture import keibabook_local_ingest as ing


def _cap(tmp_path, stamp, races, at):
    doc = {'date': '20261129', 'source': 'test', 'collected_at': at,
           'races': [{'kb_id': f'k{v}{n}', 'venue': v, 'race_no': n, 'title': '', 'pages': {}} for v, n in races],
           'bands': {'races': [{'venue': v, 'race_no': n, 'horses': {'1': {'cci': 'B'}}} for v, n in races]}}
    raw = json.dumps(doc).encode()
    f = tmp_path / f'km_local_kb_20261129_{stamp}.json.gz'
    f.write_bytes(gzip.compress(raw))
    return f, hashlib.sha256(raw).hexdigest()


def _run(tmp_path, f, sha):
    (tmp_path / 'priv').mkdir(exist_ok=True)
    assert ing.main([str(f), '--sha256', sha, '--private', str(tmp_path / 'priv'), '--data', str(tmp_path / 'data')]) == 0
    return json.loads((tmp_path / 'data/output/2026-11-29/external/keibabook_bands.json').read_text())


def test_later_capture_missing_race_keeps_earlier_bands(tmp_path):
    f1, s1 = _cap(tmp_path, '2321', [('金沢', 8), ('金沢', 9)], '2026-11-28T14:21:00Z')
    _run(tmp_path, f1, s1)
    f2, s2 = _cap(tmp_path, '0923', [('金沢', 8)], '2026-11-29T00:23:00Z')
    doc = _run(tmp_path, f2, s2)
    got = {(r['venue'], r['race_no']): r for r in doc['races']}
    assert set(got) == {('金沢', 8), ('金沢', 9)}
    assert got[('金沢', 9)]['carried_from'] == '2026-11-28T14:21:00Z'
    assert 'carried_from' not in got[('金沢', 8)]
    assert doc['captured_at'] == '2026-11-29T00:23:00Z'


def test_other_day_bands_not_carried(tmp_path):
    p = tmp_path / 'data/output/2026-11-29/external/keibabook_bands.json'
    p.parent.mkdir(parents=True)
    p.write_text(json.dumps({'date': '20261128', 'races': [{'venue': '金沢', 'race_no': 9, 'horses': {'1': {}}}]}))
    f, s = _cap(tmp_path, '0923', [('金沢', 8)], '2026-11-29T00:23:00Z')
    doc = _run(tmp_path, f, s)
    assert [(r['venue'], r['race_no']) for r in doc['races']] == [('金沢', 8)]
