"""n523 (Drive HQ3_LOCAL_CP090 / L105): the stat-model freeze records which runners had no win price
(MKT_RAW fills them with the longest-shot level). Record only: probabilities and tickets are unchanged."""
import json

from runtime.local_autopilot import stat_model as sm
from tests.test_local_stat_model import _write_day


def _freeze(tmp_path, monkeypatch, drop=()):
    monkeypatch.setattr(sm, 'MIN_TRAIN_RACES', 40)
    for day in ('2026-11-17', '2026-11-18', '2026-11-19', '2026-11-20'):
        _write_day(tmp_path, day, races=12)
    _write_day(tmp_path, '2026-11-24', races=1)
    fd = tmp_path / '2026-11-24' / 'formal'
    if drop:
        p = fd / 'OHI_01.source_receipt.json'
        rc = json.loads(p.read_text())
        for r in rc['artifact']['declared_runner_universe']['runners']:
            if r['horse_no'] in drop:
                r['win_odds'] = None
        p.write_text(json.dumps(rc))
    return sm.freeze(tmp_path, fd, 'OHI_01', '2026-11-24', '2099-01-01T10:00:00+09:00')


def test_complete_market_records_empty_list(tmp_path, monkeypatch):
    rec = _freeze(tmp_path, monkeypatch)
    assert rec['status'] == 'OK' and rec['mkt_imputed'] == []


def test_missing_prices_are_listed(tmp_path, monkeypatch):
    rec = _freeze(tmp_path, monkeypatch, drop=(3, 7))
    assert rec['status'] == 'OK' and rec['mkt_imputed'] == [3, 7]
    raw = rec['win_prob']['MKT_RAW']
    assert abs(raw[2] - raw[6]) < 1e-6 and abs(sum(raw) - 1) < 1e-5      # still filled as before
