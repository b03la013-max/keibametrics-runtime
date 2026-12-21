"""2026-12-22 Drive 精読（HQ3_LOCAL_CP023 L23_C800・L23_C798、GitHub #800・#798 の追試）。
(1) KRS の候補比較は、どちらかの腕で勝者評価に使えない（SSR-W 全馬0）・対象馬が違う対を両腕から外し、races は実際に比べた対の数。
(2) 通過順の最初の地点は名前があれば名前で読み、1角→4角のように飛ぶ・2周は保留。
(3) 4角の予測が無く3角で代用した馬は同地点の MAE に入れず別に数える。診断のみ（係数・順位・券面は不変）。"""
from runtime.local_autopilot import auto_policy, hist_stats, krs_calib


def _row(i, w, horses=6):
    return {'day': f'2026-12-{1 + i // 10:02d}', 'key': f'XYZ_{1 + i % 10:02d}', 'venue': 'XYZ',
            'order': list(range(1, horses + 1)), 'krs_w': w, 'krs_t3': {h: 0.5 for h in range(1, horses + 1)},
            'pos': {}, 'paper_w': {}, 'mkt_w': {}, 'formal_rank': list(range(1, horses + 1)),
            'first_corner': None, 'last_corner': None, 'first_site': None}


def _uniform():
    return {h: 1 / 6 for h in range(1, 7)}


def test_unusable_pair_dropped_from_both_arms(monkeypatch):
    base = [_row(i, _uniform()) for i in range(100)]
    var = [_row(i, _uniform()) for i in range(100)]
    base[-1]['krs_w'] = {1: 0.05, **{h: 0.19 for h in range(2, 7)}}
    var[-1]['krs_w'] = {h: 0.0 for h in range(1, 7)}
    monkeypatch.setattr(krs_calib, 'races', lambda root, research=None: var if research else base)
    out = krs_calib.compare_variants('x')
    row = out['HOLD15']
    assert row['formal']['races'] == 99 and row['HOLD15']['races'] == 99
    assert row['unusable_pairs_dropped'] == 1
    assert row['formal']['log_loss'] == row['HOLD15']['log_loss']


def test_gate_keeps_with_99_valid_pairs(monkeypatch, tmp_path):
    base = [_row(i, _uniform()) for i in range(100)]
    var = [_row(i, _uniform()) for i in range(100)]
    base[-1]['krs_w'] = {1: 0.05, **{h: 0.19 for h in range(2, 7)}}
    var[-1]['krs_w'] = {h: 0.0 for h in range(1, 7)}
    monkeypatch.setattr(krs_calib, 'races', lambda root, research=None: var if research else base)
    rec = auto_policy.decide_krs(tmp_path, '2026-12-21', krs_calib.compare_variants(tmp_path))
    assert rec['action'] == 'KEEP'


def test_horse_set_mismatch_dropped(monkeypatch):
    base = [_row(i, _uniform()) for i in range(10)]
    var = [_row(i, _uniform()) for i in range(10)]
    var[0]['krs_w'] = {h: 1 / 5 for h in range(1, 6)}
    monkeypatch.setattr(krs_calib, 'races', lambda root, research=None: var if research else base)
    assert krs_calib.compare_variants('x')['HOLD15']['unusable_pairs_dropped'] == 1


def test_named_site():
    assert hist_stats.named_site([['1角', '1,2'], ['2角', '1,2'], ['3角', '1,2'], ['4角', '2,1']]) == '1角'
    assert hist_stats.named_site([['3コーナー', '1,2'], ['4コーナー', '2,1']]) == '3角'
    assert hist_stats.named_site([['1角', '1,2,3,4'], ['4角', '4,3,2,1']]) is None      # 飛び＝保留
    assert hist_stats.named_site([['2周3角', '1,2'], ['4角', '2,1']]) is None             # 2周＝保留
    assert hist_stats.named_site([]) == 'COUNT'


def test_corners_use_names():
    res = {'corners': [['1角', '1,2,3,4'], ['4角', '4,3,2,1']]}
    fc, lc, site = krs_calib._corners(res)
    assert site is None and fc and lc
    res = {'corners': [['3角', '1,2,3,4'], ['4角', '4,3,2,1']]}
    assert krs_calib._corners(res)[2] == '3角'


def test_fourth_corner_substitute_counted_apart():
    r = _row(0, _uniform(), horses=4)
    r.update(first_corner={1: 1, 2: 2, 3: 3, 4: 4}, last_corner={1: 4, 2: 3, 3: 2, 4: 1}, first_site='1角',
             pos={h: {'3角': {'median': 5 - h}} for h in range(1, 5)})
    st = krs_calib._stage([r])
    assert st['4角']['horses'] == 0 and st['4角']['mae_positions'] is None
    assert st['4角_substituted_from_3角'] == {'horses': 4, 'mae_positions': 0.0}
