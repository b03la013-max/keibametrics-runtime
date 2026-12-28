import pytest
import json

from runtime.local_autopilot import krs_calib as kc, settle


def _race(root, day, key, order, ssr, odds, corners=None):
    d = root / day
    (d / 'formal').mkdir(parents=True, exist_ok=True)
    (d / f'{key}.result.json').write_text(json.dumps({'order': order, 'corners': corners or []}))
    (d / 'formal' / f'{key}.krs_prediction_utility.json').write_text(json.dumps({'summary': [
        {'horse_no': h, 'SSR-W': ssr[h], 'SSR-T3': min(1, 3 * ssr[h]),
         'positions': {'1角': {'median': i + 1, 'p25': i + 1, 'p75': i + 2}, '4角': {'median': i + 1, 'p25': i, 'p75': i + 2}}}
        for i, h in enumerate(sorted(ssr))]}))
    (d / f'{key}.json').write_text(json.dumps({'prediction': {'ranking': [
        {'no': h, 'p_win': ssr[h], 'win': odds[h]} for h in ssr]}}))
    (d / 'formal' / f'{key}.summary.json').write_text(json.dumps({'ranking': [str(h) for h in sorted(ssr, key=lambda h: -ssr[h])]}))


def test_baseline_metrics_and_weekly(tmp_path):
    for i in range(20):
        ssr = {1: 0.5, 2: 0.2, 3: 0.15, 4: 0.1, 5: 0.05, 6: 0.0}
        order = [1, 2, 3, 4, 5, 6] if i % 2 else [2, 1, 3, 4, 5, 6]
        cor = [[f'{n}コーナー', '1,2,3,4,5,6'] for n in (1, 2, 3)] + [['4コーナー', '2,1,3,4,5,6']] if i < 5 else None
        _race(tmp_path, f'2026-11-{16 + i % 10:02d}', f'OHI_{i:02d}', order, ssr, {h: 2 + h for h in ssr}, cor)
    rep = kc.evaluate(tmp_path)
    assert rep['races'] == 20 and rep['probability']['krs_w']['winner_at_zero'] == 0
    assert rep['stage']['races_with_passing_order'] == 5 and rep['stage']['1角']['mae_positions'] == 0
    assert rep['stage']['predicted_leader_led_1角'] == 1.0
    assert rep['increment']['same'] == 20 and rep['temperature']['krs_w']['T_fitted_on_train'] > 0
    assert kc.weekly(tmp_path, '2026-11-23') and kc.weekly(tmp_path, '2026-11-25') is None
    assert 'KRS の較正測定' in kc.md(rep)


def test_result_page_corners_parsed():
    html = ('<tbody class="record"><tr class="box"><td class="order">1</td><td class="number">3</td></tr>'
            '<tr class="box"><td class="order">2</td><td class="number">1</td></tr>'
            '<tr class="box"><td class="order">3</td><td class="number">2</td></tr></tbody>'
            '<table summary="払戻金"><tr><th scope="row">単勝</th><td class="number">3</td><td class="money">250円</td></tr></table>'
            '<table summary="コーナー通過順位"><tr><th scope="row">1コーナー</th><td class="time">3,1,2</td></tr>'
            '<tr><th scope="row">4コーナー</th><td class="time">3-1,2</td></tr></table>')
    r = settle.parse_result(html)
    assert r['corners'] == [['1コーナー', '3,1,2'], ['4コーナー', '3-1,2']]


def test_research_rerun_variant_and_compare(tmp_path):
    from runtime.local_autopilot import krs_research as kr
    ssr = {1: 0.5, 2: 0.2, 3: 0.15, 4: 0.1, 5: 0.05}
    _race(tmp_path, '2026-11-27', 'OHI_01', [1, 2, 3, 4, 5], ssr, {h: 2 + h for h in ssr},
          [[f'{n}コーナー', '1,2,3,4,5'] for n in (1, 2, 3, 4)])
    kin = {'race': {'race_id': 'R'}, 'simulation': {'master_seed': 7},
           'horses': [{'horse_no': h, 'hsv': {'early_position_hold': 95.0, 'midrace_hold': 40.0, 'front_friction_tolerance': 10.0}} for h in ssr]}
    (tmp_path / '2026-11-27' / 'formal' / 'OHI_01.krs_input.json').write_text(json.dumps(kin))
    v = kr.variant_input(kin, 'HOLD15')['horses'][0]['hsv']
    assert v == {'early_position_hold': 100.0, 'midrace_hold': 55.0, 'front_friction_tolerance': 25.0}
    seen = []

    def fake(inp, rid, n, seed):
        seen.append((rid, n, seed))
        summ = [{'horse_no': h, 'SSR-W': ssr[h], 'SSR-T3': 0.5,
                 'positions': {'1角': {'median': h, 'p25': h, 'p75': h}, '4角': {'median': h, 'p25': h, 'p75': h}}} for h in ssr]
        return {'http_status': 200, 'receipt_status': 'EXECUTED'}, {'artifact': {'raw_output': {'summary': summ}}}
    assert kr.nightly(tmp_path, '2026-11-27', runner=fake) == 1 and seen == [('R-RESEARCH-HOLD15', 5000, 7)]
    assert kr.nightly(tmp_path, '2026-11-27', runner=fake) == 0           # not run twice
    cv = kc.compare_variants(tmp_path)
    assert cv['HOLD15']['HOLD15']['front3_stays_front3']['predicted'] == 1.0 and cv['HOLD15']['formal']['races'] == 1


def test_research_rerun_survives_timeout_and_catches_up(tmp_path):
    from runtime.local_autopilot import krs_research as kr
    ssr = {1: 0.5, 2: 0.3, 3: 0.2}
    for day in ('2026-12-02', '2026-12-03'):
        for key in ('OHI_01', 'OHI_02'):
            _race(tmp_path, day, key, [1, 2, 3], ssr, {h: 2 + h for h in ssr},
                  [['1コーナー', '1,2,3'], ['4コーナー', '1,2,3']])
            kin = {'race': {'race_id': f'{day}-{key}'}, 'simulation': {'master_seed': 3},
                   'horses': [{'horse_no': h, 'hsv': {'early_position_hold': 50.0}} for h in ssr]}
            (tmp_path / day / 'formal' / f'{key}.krs_input.json').write_text(json.dumps(kin))
    calls = []

    def flaky(inp, rid, n, seed):
        calls.append(rid)
        if rid.startswith('2026-12-03-OHI_01'):
            raise TimeoutError('The read operation timed out')
        return {'http_status': 200}, {'artifact': {'raw_output': {'summary': []}}}
    assert kr.nightly(tmp_path, '2026-12-03', runner=flaky) == 1          # one timeout does not lose the other race

    def down(inp, rid, n, seed):
        raise TimeoutError('The read operation timed out')
    with pytest.raises(TimeoutError):
        kr.nightly(tmp_path, '2026-12-02', runner=down)                    # all failed -> visible as FAIL
    assert not list((tmp_path / '2026-12-02' / 'formal').glob('*.krs_research_*'))

    def ok(inp, rid, n, seed):
        return {'http_status': 200}, {'artifact': {'raw_output': {'summary': []}}}
    assert kr.catch_up(tmp_path, '2026-12-04', runner=ok) == {'2026-12-03': 1, '2026-12-02': 2}
    assert kr.catch_up(tmp_path, '2026-12-04', runner=ok) == {}


def test_md_skips_variant_counts_and_weekly_rebuilds_missing_md(tmp_path):
    # 2026-12-28 KRS_CALIB_FAIL: variants の行に件数（int）が混ざり md が TypeError、json だけ残って週次 md が欠けた
    for i in range(20):
        ssr = {1: 0.5, 2: 0.2, 3: 0.15, 4: 0.1, 5: 0.05, 6: 0.0}
        order = [1, 2, 3, 4, 5, 6] if i % 2 else [2, 1, 3, 4, 5, 6]
        _race(tmp_path, f'2026-11-{16 + i % 10:02d}', f'OHI_{i:02d}', order, ssr, {h: 2 + h for h in ssr})
    rep = kc.evaluate(tmp_path)
    arm = {'races': 3, 'log_loss': 1.0, 'ece': 0.1, 'front3_stays_front3': {'horses': 6, 'predicted': 0.5, 'actual': 0.6},
           '1角_mae': 1.0, '4角_mae': 1.2, 'auc_top3': 0.7}
    rep['variants'] = {'HOLD15': {'formal': arm, 'HOLD15': dict(arm), 'unusable_pairs_dropped': 2, 'inconsistent_pairs_dropped': 0}}
    text = kc.md(rep)
    assert 'HOLD15' in text and 'unusable_pairs_dropped=2' in text
    d = tmp_path / 'krs_calib'
    d.mkdir()
    rep['day'] = '2026-11-23'
    (d / '2026-11-23.json').write_text(json.dumps(rep, ensure_ascii=False))
    out = kc.weekly(tmp_path, '2026-11-25')
    assert out and (d / '2026-11-23.md').read_text() == out
    assert kc.weekly(tmp_path, '2026-11-26') is None
