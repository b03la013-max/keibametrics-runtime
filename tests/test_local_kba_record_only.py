"""OD-KBA-329 (Owner 2026-12-07「本番にはすぐ入れない。取得を始める」): KBA (能力表 RT/CPU) is recorded, not scored."""
from datetime import date

from runtime.local_autopilot import engine

RACE = {'venue_id': 'OHI', 'venue_name': '大井', 'distance': 1200, 'race_name': 'C3', 'class_text': ''}
ODDS = {n: {'win': w} for n, w in ((1, 2.0), (2, 4.0), (3, 8.0))}


def _runners():
    return [{'horse_no': n, 'name': f'H{n}', 'frame_no': n, 'starts': [], 'current_jockey': 'x', 'trainer': 'y'}
            for n in (1, 2, 3)]   # same fixture as selftest step 8


def _f3s(kb):
    rows = engine.predict(RACE, _runners(), ODDS, date(2026, 12, 8), {'kb': kb})['rows']
    return {x['no']: x for x in rows}


def test_kba_recorded_but_not_scored():
    assert engine.KBA_PRODUCTION is False
    a = _f3s({2: {'tm': 60.0}})
    b = _f3s({2: {'tm': 60.0, 'rt': 70.0, 'cpu': 66.0}})
    assert b[2]['KBA'] == 68.0
    assert b[2]['F3S'] == a[2]['F3S']


def test_kba_switch_still_works(monkeypatch):
    monkeypatch.setattr(engine, 'KBA_PRODUCTION', True)
    a = _f3s({2: {'tm': 60.0}})
    b = _f3s({2: {'tm': 60.0, 'rt': 70.0, 'cpu': 66.0}})
    assert b[2]['F3S'] > a[2]['F3S']
