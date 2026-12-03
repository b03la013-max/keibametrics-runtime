import json

from runtime.local_autopilot import position_band as pb


def _run(cp, fs=10, fin=5, surface='DIRT'):
    return {'content_positions': cp, 'field_size': fs, 'finish': fin, 'surface': surface}


def _pred(prior, nos=(1, 2, 3, 4)):
    return {'prediction': {'ranking': [{'no': n} for n in nos], 'prior_runs': {str(k): v for k, v in prior.items()}}}


def test_parse_corner_ties_and_gaps():
    assert pb.parse_corner('(4,3)-7-(8,5)-(2,9,6)') == {4: 1, 3: 1, 7: 3, 8: 4, 5: 4, 2: 6, 9: 6, 6: 6}
    assert pb.parse_corner('4-3,8-9') == {4: 1, 3: 2, 8: 3, 9: 4}
    assert pb.corners_of([['1コーナー', ''], ['3コーナー', '1,2'], ['4コーナー', '2,1']]) == [{1: 1, 2: 2}, {2: 1, 1: 2}]


def test_pre_band_uses_only_frozen_history_and_kms11_scores():
    prior = {1: [_run([1, 1]), _run([1, 2]), _run([2, 1])],           # leader, keeps position
             2: [_run([2, 5]), _run([3, 6])],                          # front, fades
             3: [_run([9, 6]), _run([8, 5])],                          # back, advances
             4: []}                                                    # no history -> no band, never guessed
    pred = _pred(prior)
    pre_only = pb.race_score(pred, None, None)
    assert pre_only['status'] == 'PRE_ONLY' and pre_only['primary_leader'] == [1]
    assert pre_only['pre']['1']['band'] == 'FRONT' and pre_only['pre']['1']['survival_pred'] == 'MAINTAIN'
    assert pre_only['pre']['2']['survival_pred'] == 'FADE' and pre_only['pre']['3']['progression_pred'] == 'ADVANCE'
    assert pre_only['pre']['4'] == {'status': 'NO_HISTORY', 'n_runs': 0}
    corners = [['1コーナー', '1-2-4-3'], ['3コーナー', '1,2,3,4'], ['4コーナー', '1-3-2-4']]
    e = pb.race_score(pred, corners, [1, 3, 2, 4])
    k = e['kms11']
    assert e['status'] == 'OK' and k['11_2']['actual_leaders'] == [1] and k['11_2']['score'] == 8
    assert k['11_1']['n'] == 3 and k['11_1']['hit'] == 2   # horse 2: FRONT history, MID (2/4) today
    assert k['11_5']['score'] is None and k['status'] == 'PARTIAL_HOLD_11_5'
    assert k['available_points'] == 32 or k['available_points'] == 8 * sum(
        1 for x in ('11_1', '11_2', '11_3', '11_4') if k[x]['score'] is not None)
    # the scores never read the finishing order: changing it leaves every 11.x unchanged
    e2 = pb.race_score(pred, corners, [4, 3, 2, 1])
    assert e2['kms11'] == k
    # a leader that only a front candidate (not the primary leader) took -> 4 points; nobody predicted -> 0
    assert pb.race_score(pred, [['1コーナー', '2-1-3-4']], [1])['kms11']['11_2']['score'] == 4
    assert pb.race_score(pred, [['1コーナー', '3-1-2-4']], [1])['kms11']['11_2']['score'] == 0
    # no official corners: HOLD, not 0
    assert pb.race_score(pred, [], [1, 2])['kms11'] == {'status': 'HOLD', 'reason': 'NO_OFFICIAL_CORNERS'}


def test_sand_flag_needs_two_reproduced_runs_on_dirt():
    led = _run([1, 1], fin=1)
    bad = _run([6, 6], fin=9)
    assert pb.sand_flag([led, bad, bad])['label'] == 'KICKBACK_SUSPECT'
    assert pb.sand_flag([led, bad, _run([6, 6], fin=2)])['label'] == 'NO_SIGN'          # only once worse
    assert pb.sand_flag([led, bad])['label'] == 'INSUFFICIENT'                          # one pack run
    assert pb.sand_flag([bad, bad, bad])['label'] == 'INSUFFICIENT'                     # never led
    assert pb.sand_flag([led, _run([6, 6], 10, 9, 'TURF'), bad])['label'] == 'INSUFFICIENT'   # turf ignored


def test_day_reads_backfill_corners_and_writes_review(tmp_path):
    d = tmp_path / 'output' / '2026-12-02'
    d.mkdir(parents=True)
    prior = {1: [_run([1, 1], fin=1), _run([5, 5], fin=9), _run([6, 6], fin=9)], 2: [_run([3, 3])], 3: [_run([8, 8])],
             4: [_run([9, 9])]}
    (d / 'OHI_01.json').write_text(json.dumps(_pred(prior)))
    (d / 'OHI_01.result.json').write_text(json.dumps({'order': [1, 2, 3, 4], 'corners': []}))
    (d / 'OHI_02.json').write_text(json.dumps(_pred(prior)))        # not settled yet: bands only
    bf = tmp_path / 'bf' / '2026-12-02'
    bf.mkdir(parents=True)
    (bf / 'OHI_01.json').write_text(json.dumps({'header': {'corners': [['1コーナー', '1-2-3-4'], ['4コーナー', '1-2-3-4']]}}))
    o = pb.write_daily(d, tmp_path / 'bf')[0]
    assert o['races'] == 2 and o['scored'] == 1 and o['pre_only'] == 1
    r1 = next(r for r in o['detail'] if r['race'] == 'OHI_01')
    assert r1['corner_source'] == 'backfill' and r1['primary_leader'] == [2] and r1['kms11']['11_2']['score'] == 0
    assert o['sand']['suspect'] == 2 and o['sand']['suspect_today_front']['n'] == 1   # counted in both races' pre
    assert (d / 'review' / 'position_band.json').exists() and '第11条' in (d / 'review' / 'position_band.md').read_text()
    assert o['production_effect'] == 'NONE (evidence only)'
