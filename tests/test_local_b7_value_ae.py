import copy
import json

from runtime.local_autopilot import value_ae as va


def _rank(spec):
    imp = {no: 1 / w for no, w, _ in spec if w}
    tot = sum(imp.values())
    return [{'no': no, 'win': w, 'p_win': 0.5 * a + 0.5 * (imp[no] / tot) if no in imp else a} for no, w, a in spec]


def test_honmei_value_matches_engine_formula_and_input_untouched():
    pred = {'ranking': _rank([(3, 6.0, 0.4), (1, 1.5, 0.3), (2, 5.0, 0.3)])}
    before = copy.deepcopy(pred)
    h = va.honmei(pred)
    assert pred == before and h['no'] == 3
    assert abs(h['tan_ev'] - (h['p_win'] * 6.0 - 1)) < 1e-12 and h['value'] is True
    assert va.honmei({'ranking': [{'no': 1, 'win': 0.0, 'p_win': 0.5}]})['value'] is None
    assert va.honmei({'tan_ev': 0.05, 'ranking': _rank([(1, 2.0, 0.6), (2, 2.0, 0.4)])})['value'] is False
    assert va.honmei({}) is None


def test_groups_ae_and_official_payout_only(tmp_path):
    dd = tmp_path / '2026-12-03'
    dd.mkdir()
    bf = tmp_path / 'backfill' / 'results' / '2026-12-03'
    bf.mkdir(parents=True)
    # R01: value ◎ (6.0x) wins, official payout 580
    (dd / 'OHI_01.json').write_text(json.dumps({'prediction': {'ranking': _rank([(3, 6.0, 0.4), (1, 1.5, 0.6)])}}))
    (bf / 'OHI_01.json').write_text(json.dumps({'result': {'order': [3, 1], 'payouts': {'WIN': {'3': 580}}}}))
    # R02: not-value favourite loses (no payout table needed for a loser)
    (dd / 'OHI_02.json').write_text(json.dumps({'prediction': {'ranking': _rank([(1, 1.2, 0.5), (2, 5.0, 0.5)])}}))
    (dd / 'OHI_02.result.json').write_text(json.dumps({'order': [2, 1]}))
    # R03: winner but payout table missing -> payout None (never estimated)
    (dd / 'OHI_03.json').write_text(json.dumps({'prediction': {'ranking': _rank([(1, 1.2, 0.5), (2, 5.0, 0.5)])}}))
    (dd / 'OHI_03.result.json').write_text(json.dumps({'order': [1, 2]}))
    # R04: no result -> skipped
    (dd / 'OHI_04.json').write_text(json.dumps({'prediction': {'ranking': _rank([(1, 2.0, 0.5)])}}))
    o = va.write_daily(dd)[0]['day']
    assert o['races'] == 3
    v, nv = o['by_value']['VALUE'], o['by_value']['NOT_VALUE']
    assert v['n'] == 1 and v['wins'] == 1 and v['pfs_win'] == 5.8
    assert nv['n'] == 2 and nv['wins'] == 1 and nv['pfs_n'] == 1 and nv['pfs_win'] == 0.0
    assert o['ae_market_lift_value_minus_not'] is not None
    assert 'NONE' in o['production_effect']
    assert (dd / 'review' / 'value_ae.md').read_text().count('A/E 市場') >= 1


def test_bands():
    assert va._band(0.05, va.PWIN_BANDS) == '0-0.1' and va._band(0.5, va.PWIN_BANDS) == '0.35-1.01'
    assert va._band(20.0, va.ODDS_BANDS) == '15+' and va._band(None, va.ODDS_BANDS) == 'NA'
