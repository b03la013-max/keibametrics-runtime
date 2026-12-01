import json

from runtime.local_autopilot import double_count as dcn


def _doc(vmi, kba, tmi=None, edition='前日版'):
    rk = []
    for i, (v, k) in enumerate(zip(vmi, kba)):
        rk.append({'no': i + 1, 'VMI': v, 'KBA': k, 'TMI': (tmi[i] if tmi else None)})
    return {'edition': edition, 'prediction': {'ranking': rk}}


def test_spearman_basic_and_ties():
    assert dcn.spearman([1, 2, 3, 4, 5], [10, 20, 30, 40, 50]) == 1.0
    assert dcn.spearman([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]) == -1.0
    assert dcn.spearman([1, 1, 1, 1, 1], [1, 2, 3, 4, 5]) is None      # no spread
    assert dcn.spearman([1, 2, 3, 4], [1, 2, 3, 4]) is None            # below MIN_N
    r = dcn.spearman([1, 2, 2, 3, 4], [1, 2, 3, 3, 5])
    assert r is not None and 0.8 < r < 1.0


def test_missing_values_are_skipped_not_zero():
    o = dcn.race_overlap(_doc([50, None, 55, 60, 45, 52], [48, 50, 56, 61, None, 53]))
    p = o['pairs']['VMI-KBA']
    assert p['n'] == 4 and p['rho'] is None      # only 4 common runners -> unmeasured
    assert o['pairs']['VMI-TMI'] == {'rho': None, 'n': 0}
    assert o['flags'] == []


def test_high_overlap_flag():
    o = dcn.race_overlap(_doc([40, 45, 50, 55, 60, 65], [41, 44, 52, 54, 61, 66], [60, 40, 55, 45, 50, 65]))
    assert o['pairs']['VMI-KBA']['rho'] == 1.0
    assert 'HIGH_OVERLAP_VMI_KBA' in o['flags']
    assert 'HIGH_OVERLAP_VMI_TMI' not in o['flags']


def test_write_daily(tmp_path):
    d = tmp_path / '2026-12-01'
    d.mkdir()
    (d / 'OHI_01.json').write_text(json.dumps(_doc([40, 45, 50, 55, 60], [41, 44, 52, 54, 61])))
    (d / 'OHI_02.json').write_text(json.dumps(_doc([40, 45, 50, 55, 60], [61, 54, 52, 44, 41])))
    (d / 'OHI_02.result.json').write_text(json.dumps({'order': [1, 2, 3]}))   # ignored (not a KEY)
    o = dcn.write_daily(d)
    s = o['summary']['VMI-KBA']
    assert o['races_total'] == 2 and s['races_measured'] == 2 and s['high_overlap_races'] == 1
    assert s['median_rho'] == 0.0
    assert o['production_effect'].startswith('NONE')
    assert (d / 'review' / 'double_count.md').read_text().startswith('# 2026-12-01')
