import copy
import json

from runtime.local_autopilot import calibration as cal


def _rank(spec):
    # spec: [(no, win_odds, p_model)] -> frozen ranking mixed exactly as engine.py does
    imp = {no: 1 / w for no, w, _ in spec if w}
    tot = sum(imp.values())
    out = []
    for no, w, a in spec:
        m = imp[no] / tot if no in imp else None
        out.append({'no': no, 'win': w, 'p_win': 0.5 * a + 0.5 * m if m is not None else a})
    return out


def test_derived_p_model_inverts_the_mix_and_input_untouched():
    r = _rank([(1, 2.0, 0.6), (2, 4.0, 0.3), (3, None, 0.1)])
    before = copy.deepcopy(r)
    got = {no: (a, m, src) for no, a, m, _, src in cal.race_probs(r)}
    assert r == before
    assert abs(got[1][0] - 0.6) < 1e-9 and abs(got[2][0] - 0.3) < 1e-9 and got[1][2] == 'DERIVED'
    assert abs(got[1][1] - 2 / 3) < 1e-9 and got[3][1] is None and got[3][2] == 'NO_MARKET'
    stored = [{'no': 1, 'win': 2.0, 'p_win': 0.5, 'p_model': 0.42, 'p_market': 0.58}]
    assert cal.race_probs(stored)[0][1:] == (0.42, 0.58, 0.5, 'STORED')


def test_wilson_and_reliability_bins():
    assert cal.wilson(0, 0) is None
    lo, hi = cal.wilson(10, 100)
    assert lo < 0.1 < hi
    rows = [{'race': f'r{i // 10}', 'p_win': (i % 10) / 10 + 0.05, 'won': i % 10 == 9} for i in range(100)]
    rel = cal.reliability(rows, 'p_win')
    assert rel['n'] == 100 and len(rel['bins']) == 10 and rel['wins'] == 10
    assert rel['bins'][-1]['rate'] == 1.0 and rel['bins'][0]['wins'] == 0
    assert rel['winner_log_loss'] is not None and 0 <= rel['ece'] <= 1


def test_daily_review_and_article12_threshold(tmp_path):
    for i, d in enumerate(('2026-12-01', '2026-12-02')):
        dd = tmp_path / d
        dd.mkdir()
        (dd / 'OHI_01.json').write_text(json.dumps({'prediction': {
            'race_cond': {'distance': 1200}, 'ranking': _rank([(1, 2.0, 0.6), (2, 4.0, 0.3), (3, 8.0, 0.1)])}}))
        (dd / 'OHI_01.result.json').write_text(json.dumps({'order': [2 - i, 3, 1]}))
        (dd / 'OHI_02.json').write_text(json.dumps({'prediction': {'ranking': _rank([(1, 3.0, 0.5)])}}))  # no result
    o = cal.write_daily(tmp_path / '2026-12-02')
    assert len(o) == 2
    day, cum = o[0]['day'], o[0]['cumulative']
    assert day['races'] == 1 and day['runners'] == 3 and cum['races'] == 2 and cum['runners'] == 6
    assert cum['strata']['OHI/S'] == {'n': 6, 'events': 2, 'status': 'UNCALIBRATED', 'brier': None}
    assert (tmp_path / '2026-12-02' / 'review' / 'calibration.md').exists()
    assert 'NONE' in day['production_effect']


def test_review_never_reads_outcome_into_probabilities(tmp_path):
    dd = tmp_path / '2026-12-02'
    dd.mkdir()
    (dd / 'OHI_01.json').write_text(json.dumps({'prediction': {'ranking': _rank([(1, 2.0, 0.6), (2, 4.0, 0.4)])}}))
    probs = []
    for order in ([1, 2], [2, 1]):
        (dd / 'OHI_01.result.json').write_text(json.dumps({'order': order}))
        probs.append([(r['no'], r['p_model'], r['p_market'], r['p_win']) for r in cal.day_rows(dd)])
    assert probs[0] == probs[1]


def test_pwin_mix_forward_prereg():
    """OD-LOCAL-PWIN-MIX (Owner 2026-12-07): fixed mixes compared to MIX50 from the first eligible day only."""
    from runtime.local_autopilot import calibration as cal
    rows = []
    for i in range(4):
        day = '2026-12-07' if i == 0 else '2026-12-08'
        for no, pm, mk, won in ((1, 0.6, 0.3, False), (2, 0.2, 0.5, True), (3, 0.2, 0.2, False)):
            rows.append({'race': f'{day}/{"KOC" if i % 2 else "SAG"}_{i:02d}', 'venue': 'X', 'band': 'S', 'no': no,
                         'p_model': pm, 'p_market': mk, 'p_win': 0.5 * pm + 0.5 * mk, 'src': 'STORED', 'won': won})
    f = cal.pwin_mix_forward(rows)
    assert f['races'] == 3                                   # the 12/07 race is before the first eligible day
    assert f['arms']['MIX50']['d_log_loss_vs_base'] == 0
    assert f['arms']['MKT']['d_log_loss_vs_base'] < 0         # the market had the winner higher in this toy case
    assert f['arms']['MKT']['status'] == 'EVALUATING'          # below 300 races: never eligible
    assert f['production_effect'].startswith('NONE')
    assert cal.pwin_mix_forward([])['races'] == 0
