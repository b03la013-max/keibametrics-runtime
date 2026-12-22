"""2026-12-22 Drive 精読（HQ3_LOCAL_CP029 ISOLATED.patch・L29_TYPES、GitHub #800 追試6）。
着順・取消・正式順位の馬番の型が混ざると、取消の 6 と '6' が別物になり、取消馬が KRS の表に残る（架空100対で
数値なら KEEP・文字列なら ADOPT）。同じ規則で読み、壊れた値は推測で補わずに外す。保存済みの実データ（地方 1,289R・
HOLD15 857R）では races() の出力は変わらない（閾値・本番 KRS・係数・券面は不変）。"""
import json

from runtime.local_autopilot import krs_calib


def test_labels_rule():
    L = krs_calib._labels
    assert L([1, 2, 3]) == [1, 2, 3] and L(['6', 2]) == [6, 2] and L([]) == []
    for bad in ([True, 2], [1.0, 2], [' 6', 2], ['６', 2], ['12345'], [0, 1], [-1], [1, 1], ['1', 1], None, '1,2'):
        assert L(bad) is None, bad


def _write(root, day, key, order, scratched, ranking, n=7):
    d = root / day
    (d / 'formal').mkdir(parents=True, exist_ok=True)
    summ = [{'horse_no': h, 'SSR-W': 1 / n, 'SSR-T3': 3 / n} for h in range(1, n + 1)]
    (d / 'formal' / f'{key}.krs_prediction_utility.json').write_text(json.dumps({'summary': summ}))
    (d / f'{key}.result.json').write_text(json.dumps({'order': order, 'non_starters': scratched}))
    (d / 'formal' / f'{key}.summary.json').write_text(json.dumps({'ranking': ranking}))


def test_string_scratch_is_removed_like_int(tmp_path):
    _write(tmp_path, '2026-12-01', 'XYZ_01', [1, 2, 3, 4, 5, 7], [6], [1, 2, 3, 4, 5, 6, 7])
    _write(tmp_path, '2026-12-01', 'XYZ_02', ['1', '2', '3', '4', '5', '7'], ['6'], ['1', '2', '3', '4', '5', '6', '7'])
    rows = {r['key']: r for r in krs_calib.races(tmp_path)}
    for k in ('XYZ_01', 'XYZ_02'):
        assert 6 not in rows[k]['krs_w'] and rows[k]['order'] == [1, 2, 3, 4, 5, 7]
        assert rows[k]['formal_rank'] == [1, 2, 3, 4, 5, 7]


def test_broken_values_are_excluded_not_guessed(tmp_path):
    _write(tmp_path, '2026-12-01', 'XYZ_01', [1, 2, 3, 4, 5.5, 7], [6], [1, 2, 3, 4, 5, 6, 7])   # 小数の着順
    _write(tmp_path, '2026-12-01', 'XYZ_02', [1, 2, 3, 4, 5, 7], [True], [1, 2, 3, 4, 5, 6, 7])  # 真偽値の取消
    _write(tmp_path, '2026-12-01', 'XYZ_03', [1, 2, 3, 4, 5, 6], [6], [1, 2, 3, 4, 5, 6, 7])     # 取消が着順にも
    _write(tmp_path, '2026-12-01', 'XYZ_04', [1, 2, 3, 4, 5, 7], [6], [1, 2, 'x', 4, 5, 6, 7])   # 壊れた正式順位
    _write(tmp_path, '2026-12-01', 'XYZ_05', [1, 2, 3, 4, 5, 7], [6], [1, 2, 3, 4, 5])           # 表と一致しない順位
    rows = {r['key']: r for r in krs_calib.races(tmp_path)}
    assert set(rows) == {'XYZ_04', 'XYZ_05'}
    assert rows['XYZ_04']['formal_rank'] == [] and rows['XYZ_05']['formal_rank'] == []
