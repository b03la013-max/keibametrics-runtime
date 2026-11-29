import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "runtime/analysis"))
import jra_drive03_calibration as D  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def _row(i, asi, field, w, s1, paid=False):
    return {'race_id': 'R%02d' % i, 'ASI': asi, 'field': field, 'winner_in_W': w, 'winner_static1': s1,
            'invested': True, 'paid': paid}


def test_asi_band_edges():
    assert D.asi_band(None) is None
    assert D.asi_band(49.9) == 'ASI<50'
    assert D.asi_band(50) == 'ASI50-79'
    assert D.asi_band(79.9) == 'ASI50-79'
    assert D.asi_band(80) == 'ASI>=80'


def test_calibration_candidate_and_same_size_control():
    rows = [_row(1, 90, 8, True, True), _row(2, 85, 10, True, True),
            _row(3, 60, 12, False, False), _row(4, 30, 16, False, False), _row(5, 20, 18, False, False),
            _row(6, None, 14, True, True)]
    out = D.asi_calibration(rows)
    c, k = out['ASI_BAND_CALIBRATION'], out['ASI_BLIND_SAME_SIZE_CONTROL']
    assert out['races'] == 5                      # ASI None is not banded
    assert [c[b]['races'] for b in D.BANDS] == [k[b]['races'] for b in D.BANDS] == [2, 1, 2]
    assert c['ASI>=80']['winner_in_W'] == 1.0 and c['ASI<50']['winner_in_W'] == 0.0
    assert out['w_capture_spread']['candidate'] == 1.0
    # control groups by field size only: the two largest fields form the "low" group
    assert k['ASI<50']['winner_in_W'] == 0.0 and k['ASI>=80']['winner_in_W'] == 1.0


def test_trio_box_coverage_budget_cut():
    cols = [['1', '2', '3', '4', '5']] * 3        # BOX5 = 10 nominal combos
    arm = {'trio_type': 'BOX5', 'columns': cols,
           'tickets': [{'bet_type': 'TRIO', 'selection': [1, 2, 3], 'stake': 100},
                       {'bet_type': 'WIDE', 'selection': [1, 2], 'stake': 100}]}
    cut = D.trio_box_coverage(arm, ['4', '5', '1'])
    assert cut['nominal'] == 10 and cut['bought'] == 1 and cut['coverage'] == 0.1
    assert cut['top3_nominal'] and not cut['top3_bought'] and cut['box_budget_cut']
    hit = D.trio_box_coverage(arm, ['3', '1', '2'])
    assert hit['top3_bought'] and not hit['box_budget_cut']
    out = D.trio_box_coverage(arm, ['9', '1', '2'])
    assert not out['top3_nominal'] and not out['box_budget_cut']


def test_production_control():
    t = [{'bet_type': 'TRIO', 'selection': [3, 1, 2]}, {'bet_type': 'EXACTA', 'selection': [4, 5]}]
    assert D.production_trio_hit(t, ['1', '2', '3']) == {'trio_bought': 1, 'top3_bought': True}
    assert D.production_trio_hit([], ['1', '2', '3']) == {'trio_bought': 0, 'top3_bought': False}


def test_prereg_is_record_only_and_paired():
    p = json.loads((ROOT / 'profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_DRIVE03.json').read_text())
    assert p['production_effect'] == 'NONE' and p['first_eligible_card'] == '2026-12-05'
    ids = [a['id'] for a in p['arms']]
    assert 'ASI_BLIND_SAME_SIZE_CONTROL' in ids and 'TRIO_BOX_COVERAGE_PRODUCTION_CONTROL' in ids
    assert D.FIRST_ELIGIBLE == p['first_eligible_card'].replace('-', '')
