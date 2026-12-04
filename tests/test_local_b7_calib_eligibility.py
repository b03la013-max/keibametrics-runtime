import copy
import json

from runtime.local_autopilot import calib_eligibility as ce


def _rec(n=6, odds=True, pwin=True, dist=1400, saved='2026-12-03T10:00:00'):
    rk = [{'no': i, 'win': (2.0 + i) if odds else None, 'p_win': (1 / n) if pwin else None} for i in range(1, n + 1)]
    return {'saved_at': saved, 'ticket_sha256': 'a', 'race': {'distance': dist},
            'prediction': {'ranking': rk, 'race_cond': {'distance': dist}}}


def _krs(n=6):
    return {'summary': [{'horse_no': i} for i in range(1, n + 1)]}


OK_RCPT = {'receipt': {'status': 'EXECUTED'}}


def test_race_row_reasons_and_input_untouched():
    rec, res = _rec(), {'order': [1, 2, 3, 4, 5, 6], 'ticket_sha256': 'a', 'settled_at': '2026-12-03T12:00:00'}
    before = copy.deepcopy((rec, res))
    r = ce.race_row(rec, res, None, _krs(), OK_RCPT)
    assert (rec, res) == before
    assert r['paper_ok'] and r['krs_ok'] and r['runners'] == 6 and r['band'] == 'M'
    # odds missing on one runner -> MARKET_MISSING; a non-starter without odds is not counted
    rec2 = _rec()
    rec2['prediction']['ranking'][0]['win'] = None
    assert 'MARKET_MISSING' in ce.race_row(rec2, res, None, _krs(), OK_RCPT)['paper_reasons']
    r3 = ce.race_row(rec2, dict(res, non_starters=[1]), None, _krs(), OK_RCPT)
    assert r3['paper_ok'] and r3['runners'] == 5
    # no result anywhere -> NO_RESULT both sides; backfill order is used when result.json is absent
    r4 = ce.race_row(_rec(), None, None, _krs(), OK_RCPT)
    assert 'NO_RESULT' in r4['paper_reasons'] and 'NO_RESULT' in r4['krs_reasons']
    assert ce.race_row(_rec(), None, {'result': {'order': [1, 2, 3, 4, 5]}}, _krs(), OK_RCPT)['paper_ok']
    # KRS: missing output / not executed / small field
    assert ce.race_row(_rec(), res, None, None, None)['krs_reasons'][0] == 'KRS_NO_OUTPUT'
    assert 'KRS_NOT_EXECUTED' in ce.race_row(_rec(), res, None, _krs(), {'receipt': {'status': 'HOLD'}})['krs_reasons']
    assert 'KRS_FIELD_SMALL' in ce.race_row(_rec(), res, None, _krs(4), OK_RCPT)['krs_reasons']
    # settled before the freeze -> FREEZE_MISMATCH on both sides
    bad = ce.race_row(_rec(), dict(res, settled_at='2026-12-03T09:00:00'), None, _krs(), OK_RCPT)
    assert 'FREEZE_MISMATCH' in bad['paper_reasons'] and 'FREEZE_MISMATCH' in bad['krs_reasons']


def test_strata_thresholds_and_daily_files(tmp_path):
    dd = tmp_path / '2026-12-03'
    (dd / 'formal').mkdir(parents=True)
    for i in range(1, 13):          # 12 races x 10 runners = 120 runners but only 12 win events -> UNCALIBRATED
        key = f'OHI_{i:02d}'
        (dd / f'{key}.json').write_text(json.dumps(_rec(10)))
        (dd / f'{key}.result.json').write_text(json.dumps({'order': list(range(1, 11)), 'ticket_sha256': 'a'}))
        if i <= 6:
            (dd / 'formal' / f'{key}.krs_prediction_utility.json').write_text(json.dumps(_krs(10)))
            (dd / 'formal' / f'{key}.krs_run_receipt.json').write_text(json.dumps(OK_RCPT))
    (dd / 'OHI_13.json').write_text(json.dumps(_rec(10, dist=1000)))   # not settled yet
    o = ce.write_daily(dd)[0]['day']
    m = o['strata']['OHI/M']
    assert m['races'] == 12 and m['paper_ok'] == 12 and m['runners'] == 120 and m['win_events'] == 12
    assert m['top3_events'] == 36 and m['krs_ok'] == 6 and m['krs_missing'] == {'KRS_NO_OUTPUT': 6}
    assert m['status'] == 'UNCALIBRATED'
    assert o['strata']['OHI/S']['paper_missing'] == {'NO_RESULT': 1}
    assert o['eligible_strata'] == [] and 'NONE' in o['production_effect']
    assert '較正に使える数の台帳' in (dd / 'review' / 'calib_eligibility.md').read_text()


def test_eligible_when_thresholds_met():
    rows = [dict(ce.race_row(_rec(10), {'order': list(range(1, 11))}, None, _krs(10), OK_RCPT), venue='URW', race=str(i))
            for i in range(ce.MIN_EVENTS)]
    a = ce.agg(rows)
    assert a['runners'] >= ce.MIN_N and a['status'] == 'ELIGIBLE'
