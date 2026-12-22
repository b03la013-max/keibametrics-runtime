"""2026-12-22 Drive 精読（HQ3_LOCAL_CP024 L24_ONE・GitHub #800 コメント 7927644396 の追試2）。
(1) 生の SSR 表で1頭の SSR-W が欠けていると、0 として再正規化され他馬の勝率が上がり候補の採否が反転し得る
    → 壊れた表（欠け・重複・範囲外・総和違い）は比較に入れない。実測の 0 は有効。
(2) 判定日より後の日の行が比較に混ざると 99 対でも 100 対になり ADOPT し得る → 両腕に同じ日付上限。
診断・採否の入力の衛生のみ（閾値・本番 KRS・係数・券面は不変）。"""
import json

from runtime.local_autopilot import auto_policy, krs_calib


def _summary(w, t3=0.5, n=6):
    return [{'horse_no': h, 'SSR-W': w[h - 1], 'SSR-T3': t3} for h in range(1, n + 1)]


def test_intact_accepts_measured_zero_and_rejects_broken():
    good = _summary([0.0, 0.2, 0.2, 0.2, 0.2, 0.2])
    assert krs_calib.intact_distribution(good)
    miss = _summary([1 / 6] * 6)
    del miss[5]['SSR-W']
    assert not krs_calib.intact_distribution(miss)                 # 欠けは 0 ではない
    dup = _summary([1 / 6] * 6)
    dup[5]['horse_no'] = 1
    assert not krs_calib.intact_distribution(dup)                  # 馬番の重複
    assert krs_calib.intact_distribution(_summary([0.05] + [0.19] * 5))
    off = _summary([0.05] + [0.18] * 5)
    assert not krs_calib.intact_distribution(off)                  # SSR-W の総和 0.95
    nan = _summary([float('nan')] + [0.2] * 5)
    assert not krs_calib.intact_distribution(nan)
    big = _summary([1 / 6] * 6, t3=0.1)
    assert not krs_calib.intact_distribution(big)                  # SSR-W > SSR-T3 かつ T3 総和違い
    assert not krs_calib.intact_distribution(None)
    assert not krs_calib.intact_distribution(_summary([0.25] * 4, n=4))


def _write(root, day, key, summ, order=(1, 2, 3, 4, 5, 6), research=None):
    d = root / day
    (d / 'formal').mkdir(parents=True, exist_ok=True)
    (d / f'{key}.result.json').write_text(json.dumps({'order': list(order)}))
    name = f'{key}.krs_research_{research}.json' if research else f'{key}.krs_prediction_utility.json'
    (d / 'formal' / name).write_text(json.dumps({'summary': summ}))


def test_races_skips_missing_key_instead_of_renormalising(tmp_path):
    _write(tmp_path, '2026-12-20', 'XYZ_01', _summary([1 / 6] * 6))
    broken = _summary([1 / 6] * 6)
    del broken[5]['SSR-W']
    _write(tmp_path, '2026-12-20', 'XYZ_02', broken)
    keys = [r['key'] for r in krs_calib.races(tmp_path)]
    assert keys == ['XYZ_01']


def _row(i, w, day=None):
    return {'day': day or f'2026-12-{1 + i // 10:02d}', 'key': f'XYZ_{1 + i % 10:02d}', 'venue': 'XYZ',
            'order': list(range(1, 7)), 'krs_w': w, 'krs_t3': {h: 0.5 for h in range(1, 7)}, 'pos': {}, 'paper_w': {},
            'mkt_w': {}, 'formal_rank': list(range(1, 7)), 'first_corner': None, 'last_corner': None,
            'first_site': None}


def test_comparison_rows_date_cap_and_duplicates():
    rows = [_row(0, {}), _row(1, {}), _row(2, {}, day='2026-12-22'), _row(3, {}, day='2026/12/01'), _row(1, {})]
    out = krs_calib._comparison_rows(rows, '2026-12-21')
    assert [r['key'] for r in out] == ['XYZ_01']                    # 翌日・不正な日付・重複キー（両方）は外れる
    assert len(krs_calib._comparison_rows(rows[:3])) == 3


def test_future_row_does_not_reach_gate(monkeypatch, tmp_path):
    uni = {h: 1 / 6 for h in range(1, 7)}
    peaked = {1: 0.05, **{h: 0.19 for h in range(2, 7)}}
    base = [_row(i, uni) for i in range(99)] + [_row(99, peaked, day='2026-12-22')]
    var = [_row(i, uni) for i in range(99)] + [_row(99, {1: 0.01, **{h: 0.198 for h in range(2, 7)}}, day='2026-12-22')]
    monkeypatch.setattr(krs_calib, 'races', lambda root, research=None: var if research else base)
    out = krs_calib.compare_variants('x', through='2026-12-21')
    assert out['HOLD15']['formal']['races'] == 99 and out['HOLD15']['HOLD15']['races'] == 99
    rec = auto_policy.decide_krs(tmp_path, '2026-12-21')
    assert rec['action'] == 'KEEP'
    assert all(not v['passes'] for v in rec.get('evaluated', {}).values())
    # 判定日を翌日にすれば100対目も使う（従来どおり）
    assert krs_calib.compare_variants('x', through='2026-12-22')['HOLD15']['formal']['races'] == 100
