import json

from runtime.local_autopilot import data_coverage as dc


def _doc(n=6, newcomers=0, prior_have=6, bw_have=6, edition='直前版', dup=False):
    nos = list(range(1, n + 1))
    if dup:
        nos[-1] = 1
    rk = [{'no': x, 'bw': (450 if i < bw_have else None)} for i, x in enumerate(nos)]
    prior = {str(x): ([{'finish': 1}] if i < prior_have else []) for i, x in enumerate(range(1, n + 1))}
    return {'edition': edition, 'active_runners': n, 'newcomers': newcomers,
            'prediction': {'ranking': rk, 'prior_runs': prior, 'kametani': {'by_horse': {'1': {'sire': 'X'}}}}}


def _full(n, have):
    return {'production_numerical_summary': {'bloodline_bvi_research': [
        {'runner_id': str(i), 'sire': ('S' if i <= have else None)} for i in range(1, n + 1)]}}


def test_clean_race_has_no_flags():
    c = dc.race_coverage(_doc(), _full(6, 6))
    assert c['prior_rate'] == 1.0 and c['blood_rate'] == 1.0 and c['bw_rate'] == 1.0
    assert c['flags'] == []
    # Kametani dictionary coverage is shown but never flagged
    assert c['kametani_rate'] == round(1 / 6, 4)


def test_newcomers_excluded_from_prior_denominator():
    c = dc.race_coverage(_doc(newcomers=2, prior_have=4), _full(6, 6))
    assert c['prior_rate'] == 1.0 and 'PRIOR_LOW' not in c['flags']
    c = dc.race_coverage(_doc(newcomers=0, prior_have=4), _full(6, 6))
    assert c['prior_rate'] == round(4 / 6, 4) and 'PRIOR_LOW' in c['flags']


def test_missing_sources_stay_unknown_not_zero():
    c = dc.race_coverage(_doc(), None)
    assert c['blood_rate'] is None and 'BLOOD_LOW' not in c['flags']
    d = _doc()
    del d['prediction']['prior_runs']
    assert dc.race_coverage(d, _full(6, 6))['prior_rate'] is None


def test_bw_only_flagged_on_chokuzen_and_dup_no():
    assert 'BW_LOW' in dc.race_coverage(_doc(bw_have=0), _full(6, 6))['flags']
    assert 'BW_LOW' not in dc.race_coverage(_doc(bw_have=0, edition='前日版'), _full(6, 6))['flags']
    assert 'BLOOD_LOW' in dc.race_coverage(_doc(), _full(6, 2))['flags']
    assert 'DUP_NO' in dc.race_coverage(_doc(dup=True), _full(6, 6))['flags']


def test_write_daily_splits_settled_with_and_without_thin(tmp_path):
    d = tmp_path / '2026-12-01'
    (d / 'formal').mkdir(parents=True)
    (d / 'OHI_01.json').write_text(json.dumps(_doc()))
    (d / 'formal' / 'OHI_01.full29.json').write_text(json.dumps(_full(6, 6)))
    (d / 'OHI_01.result.json').write_text(json.dumps({'order': [1, 2, 3], 'pfs': 80.0, 'win_hit': True}))
    (d / 'OHI_02.json').write_text(json.dumps(_doc(bw_have=0)))
    (d / 'formal' / 'OHI_02.full29.json').write_text(json.dumps(_full(6, 6)))
    (d / 'OHI_02.result.json').write_text(json.dumps({'order': [4, 5, 6], 'pfs': 20.0, 'win_hit': False}))
    (d / 'OHI_03.json').write_text(json.dumps(_doc()))          # not settled
    (d / 'queue.json').write_text('{}')                           # not a race file
    o = dc.write_daily(d)
    assert o['races_total'] == 3 and o['flag_counts'] == {'BW_LOW': 1}
    assert o['settled_all'] == {'races': 2, 'pfs_mean': 50.0, 'pfs_n': 2, 'win_rate': 0.5}
    assert o['settled_without_thin']['pfs_mean'] == 80.0
    assert o['settled_thin_only']['win_rate'] == 0.0
    assert o['production_effect'].startswith('NONE')
    assert (d / 'review' / 'data_coverage.md').read_text().count('OHI_02') == 1
    # the race files are not modified
    assert json.loads((d / 'OHI_02.json').read_text()) == _doc(bw_have=0)
