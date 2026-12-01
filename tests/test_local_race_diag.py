import json
from runtime.local_autopilot import race_diag as rd, kiep


def test_line_and_verdict(monkeypatch):
    calls = {}
    def fake_ranking(f, ext, neutral=None, factor=0.0):
        if neutral == 'ASI':
            return [7, 1, 2, 3, 4, 5, 6]
        return [1, 2, 3, 4, 5, 6, 7]
    monkeypatch.setattr(kiep, 'ranking', fake_ranking)
    runners = [{'no': str(h), 'indices': {i: (100 - h if i != 'ASI' else h) for i in kiep.INDEX_IDS}} for h in range(1, 8)]
    r = rd.race({'runners': runners}, {}, [7, 1, 2])
    w = r['finishers'][0]
    assert w['horse'] == 7 and w['formal_rank'] == 7 and w['drag'][0] == ('ASI', 6)
    assert w['verdict'] in ('RANK', 'MIXED', 'INTEGRATION')
    assert '足を引っ張った指数 ASI(+6)' in rd.line(r)


def test_venue_drag(tmp_path):
    for d in ('2026-12-01', '2026-12-02', '2026-12-03'):
        (tmp_path / d / 'review').mkdir(parents=True)
        (tmp_path / d / 'review' / 'race_diag.json').write_text(json.dumps({'races': {
            'OHI_01': {'finishers': [{'pos': 1, 'formal_rank': 9, 'drag': [['ASI', 3]]}]},
            'KNZ_01': {'finishers': [{'pos': 1, 'formal_rank': 9, 'drag': [['CFIg-L', 3]]}]}}}))
    assert rd.venue_drag(tmp_path, '2026-12-03', 'OHI') == [('ASI', 3)]
