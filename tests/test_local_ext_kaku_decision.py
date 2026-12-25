"""OD-LOCAL-20261220-EXT-KAKU: the decision rule the Owner fixed on 2026-12-25 before the comparison."""
import json

from runtime.local_autopilot import ext_connect as ec
from runtime.local_autopilot import table_window as tw

HOLD = ['2026-11-29', '2026-12-27']


def doc(day, ll, status='MEASURED', hold=HOLD, reading=None):
    o = {'day': day, 'hold': hold, 'windows': {'ALL': {'status': status, 'hold_rows': 9900,
                                                       'holdout_logloss': {'candidate': ll} if ll is not None else None}}}
    if reading:
        o['reading'] = reading
    return o


def test_rule_strictly_lower_reads_kaku():
    d = tw.decide_kaku(doc('2026-12-27', 0.449253), doc('2026-12-27', 0.449100, reading='KAKU'))
    assert d['final'] and d['decision'] == 'READ_KAKU'


def test_rule_equal_or_worse_keeps_current():
    assert tw.decide_kaku(doc('2026-12-27', 0.4491), doc('2026-12-27', 0.4491))['decision'] == 'KEEP_CURRENT'
    d = tw.decide_kaku(doc('2026-12-27', 0.49039), doc('2026-12-27', 0.49101))
    assert d['final'] and d['decision'] == 'KEEP_CURRENT'


def test_inconclusive_cases_do_not_decide():
    cases = [
        (doc('2026-12-24', 0.40), doc('2026-12-24', 0.30)),                    # before the decide-from day
        (doc('2026-12-27', None, 'TOO_FEW'), doc('2026-12-27', None, 'TOO_FEW')),  # 12/24 hosted-run shape
        (doc('2026-12-27', 0.45), doc('2026-12-27', 0.44, hold=['2026-11-30', '2026-12-27'])),
        (doc('2026-12-27', 0.45), doc('2026-12-28', 0.44)),
        (None, doc('2026-12-27', 0.44)),
    ]
    for a, b in cases:
        d = tw.decide_kaku(a, b)
        assert d['decision'] == 'INCONCLUSIVE' and not d['final']


def test_record_is_once_and_drives_production_reading(tmp_path, monkeypatch):
    monkeypatch.setenv('KM_PRIVATE_CACHE', str(tmp_path / 'priv'))
    root = tmp_path / 'out'
    (root / 'ext_table_window').mkdir(parents=True)
    assert ec.kaku_reading() is False
    # inconclusive first: nothing private is written
    (root / 'ext_table_window' / '2026-12-27.json').write_text(json.dumps(doc('2026-12-27', None, 'TOO_FEW')))
    assert ec.record_kaku_decision(root, '2026-12-27', doc('2026-12-27', None, 'TOO_FEW'))['final'] is False
    assert ec.kaku_reading() is False
    # the first measured pair decides
    (root / 'ext_table_window' / '2026-12-28.json').write_text(json.dumps(doc('2026-12-28', 0.4500)))
    d = ec.record_kaku_decision(root, '2026-12-28', doc('2026-12-28', 0.4490, reading='KAKU'))
    assert d['decision'] == 'READ_KAKU' and ec.kaku_reading() is True
    assert json.loads((root / 'ext_table_window' / 'kaku_decision.json').read_text())['decision'] == 'READ_KAKU'
    # never re-decided by a later refit
    (root / 'ext_table_window' / '2027-01-04.json').write_text(json.dumps(doc('2027-01-04', 0.4400)))
    assert ec.record_kaku_decision(root, '2027-01-04', doc('2027-01-04', 0.4500))['decision'] == 'READ_KAKU'


def test_keep_current_leaves_production_default(tmp_path, monkeypatch):
    monkeypatch.setenv('KM_PRIVATE_CACHE', str(tmp_path / 'priv'))
    root = tmp_path / 'out'
    (root / 'ext_table_window').mkdir(parents=True)
    (root / 'ext_table_window' / '2026-12-27.json').write_text(json.dumps(doc('2026-12-27', 0.449)))
    assert ec.record_kaku_decision(root, '2026-12-27', doc('2026-12-27', 0.450))['decision'] == 'KEEP_CURRENT'
    assert ec.kaku_reading() is False
