"""jra_role_candidate_replay: each stored request file is parsed once and only the keys the arms read are kept.

Before 2026-12-12 every arm re-parsed the whole ~7MB request (≈20 arms × 3.4GB per replay), and the research workflow
hit its 20-minute timeout in the Tests step (runs 48821078661, 48957545016 cancelled)."""
import json
from pathlib import Path

from runtime.analysis import jra_role_candidate_replay as rc


def _write(root, rid, freeze, market_at):
    d = root / 'runtime/requests'
    d.mkdir(parents=True, exist_ok=True)
    ss = {
        'source_freeze_at': freeze,
        'sources': ['x' * 1000],
        'jra_official_race_card_detail': {'race_context': {'a': 1}, 'runners': [{'horse_no': 1, 'horse_name': 'A'}]},
        'jra_calendar_race_context': {'race_class': 'G1'},
        'jra_official_market_observation': {'status': 'PASS', 'captured_at': market_at,
                                            'runners': [{'runner_id': 2, 'popularity_rank': 1},
                                                        {'runner_id': 1, 'popularity_rank': 2}]},
    }
    (d / f'{rid}-LIVE-R1-FORMAL.json').write_text(json.dumps({'source_snapshot': ss}))


def test_snapshot_parsed_once_and_slim(tmp_path, monkeypatch):
    rid = 'KM-JRA-TST-20261212-R01'
    _write(tmp_path, rid, '2026-12-12T01:00:00+00:00', '2026-12-12T01:05:00+00:00')
    f = {'race_id': rid, 'prediction_cutoff': '2026-12-12T01:30:00+00:00'}
    calls = []
    real = json.loads
    monkeypatch.setattr(rc.json, 'loads', lambda s, *a, **k: (calls.append(1), real(s, *a, **k))[1])
    rc._SNAPSHOT_CACHE.clear()
    for _ in range(5):
        assert rc.race_card(f, tmp_path) == ({'a': 1}, {'1': {'horse_no': 1, 'horse_name': 'A'}})
        assert rc.race_grade(f, tmp_path) == 'GⅠ'
        assert rc.market_ranking(f, tmp_path) == ['2', '1']
    assert len(calls) == 1
    (slim,) = rc._SNAPSHOT_CACHE.values()
    assert 'sources' not in slim


def test_cutoff_still_applied(tmp_path):
    rid = 'KM-JRA-TST-20261212-R02'
    _write(tmp_path, rid, '2026-12-12T02:00:00+00:00', '2026-12-12T02:00:00+00:00')
    rc._SNAPSHOT_CACHE.clear()
    f = {'race_id': rid, 'prediction_cutoff': '2026-12-12T01:30:00+00:00'}
    assert rc.race_card(f, tmp_path) is None
    assert rc.market_ranking(f, tmp_path) is None


def test_file_change_invalidates(tmp_path):
    rid = 'KM-JRA-TST-20261212-R03'
    _write(tmp_path, rid, '2026-12-12T01:00:00+00:00', '2026-12-12T01:05:00+00:00')
    rc._SNAPSHOT_CACHE.clear()
    f = {'race_id': rid, 'prediction_cutoff': '2026-12-12T01:30:00+00:00'}
    assert rc.race_card(f, tmp_path) is not None
    _write(tmp_path, rid, '2026-12-12T03:00:00+00:00', '2026-12-12T01:05:00+00:00')
    assert rc.race_card(f, tmp_path) is None
