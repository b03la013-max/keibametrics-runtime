"""B5 n77 (11/19 PFS P0-2): C7 progress shows races and horses separately; the pre-registered stage is unchanged."""
from datetime import datetime, timedelta, timezone

from runtime.local_autopilot import forward_oos as fo
from runtime.local_autopilot import shadow_measure as sm

P3 = {'first_eligible_post': '2026-11-18T00:00:00+09:00', 'stages': [30, 100, 300],
      'frozen_values': {'benter_weights_model_a': 0.4, 'benter_weights_market_b': 0.8, 'gap12_threshold': 2.5,
                        'harville_discount': [0.81, 0.65]}}


def _row(key, horses):
    res = {'order': ['1', '2', '3'], 'payouts': {'WIN': {'1': 300}, 'PLACE': {'1': 120, '2': 150, '3': 200}}}
    kg = {'profile': 'KM-LOCAL-KAMETANI-PEDIGREE-EVIDENCE-v2', 'by_horse': {
        str(no): {'buy_match': b, 'caution_match': False} for no, b in horses}}
    return {'day': '20261120', 'key': key, 'res': res, 'pred': {'ranking': [], 'kametani': kg}}


def _run(monkeypatch, rows):
    monkeypatch.setattr(sm, 'load', lambda root: rows)
    monkeypatch.setattr(fo, '_post', lambda *a: datetime(2026, 11, 20, 15, 0, tzinfo=timezone(timedelta(hours=9))))
    return fo.evaluate_r3('/nonexistent', P3)['C7-KAMETANI-BUY-MATCH']


def test_races_and_horses_counted_separately(monkeypatch):
    c7 = _run(monkeypatch, [_row('A', [(1, True), (2, True), (3, False)]), _row('B', [(1, True), (4, False)])])
    assert c7['buy_match_horses'] == 3 and c7['buy_match_races'] == 2
    assert c7['control_horses'] == 2 and c7['control_races'] == 2
    assert c7['stage_unit'] == 'horses'


def test_stage_unchanged_horse_based(monkeypatch):
    rows = [_row(f'R{i}', [(1, True), (2, True)]) for i in range(16)]      # 32 horses / 16 races
    c7 = _run(monkeypatch, rows)
    assert c7['stage'] == '30R到達'          # pre-registered (horse-based) value, not changed
    assert c7['stage_by_races'] == '16/30R'
    assert c7['buy_match']['races'] == 32


def test_md_shows_both_units(monkeypatch):
    c7 = _run(monkeypatch, [_row('A', [(1, True), (2, True)])])
    c = {'C7-KAMETANI-BUY-MATCH': c7, 'C8-ODDS-GAP-FAVORITE': {'stage': '0/30R', 'gap12_hi': None, 'gap12_lo': None},
         'C9-BENTER-COMBINATION': {'stage': '0/30R', 'logloss_market': None, 'logloss_model': None, 'logloss_combined': None},
         'C10-HARVILLE-DISCOUNT': {'stage': '0/30R', 'logloss_plain': None, 'logloss_discount': None}}
    line = fo._md_r3(c)[0]
    assert '頭数基準' in line and '2頭／1R' in line and 'レース数基準 1/30R' in line
