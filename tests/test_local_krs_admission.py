"""2026-12-22 Drive 精読（HQ3_LOCAL_CP026 ISOLATED.patch・L26_NOTE、GitHub #800 追試4）。
件数だけ揃う異常表で採否が ADOPT に振れる架空例：(1) 小数の馬番が int() で切り捨てられて通る、
(2) 生の SSR-T3 の総和が3でない表が判定日つきの比較に入る。入口で外す（閾値・本番 KRS・係数・券面は不変）。"""
from runtime.local_autopilot import krs_calib


def _summary(t3=0.5, n=6):
    return [{'horse_no': h, 'SSR-W': 1 / n, 'SSR-T3': t3} for h in range(1, n + 1)]


def test_fractional_horse_number_is_rejected():
    s = _summary()
    assert krs_calib.intact_distribution(s)
    s[2]['horse_no'] = 3.5
    assert not krs_calib.intact_distribution(s)
    s[2]['horse_no'] = 3.0                      # 整数値の浮動小数・文字列は従来どおり
    assert krs_calib.intact_distribution(s)
    s[2]['horse_no'] = '3'
    assert krs_calib.intact_distribution(s)
    s[2]['horse_no'] = True
    assert not krs_calib.intact_distribution(s)


def test_t3_total():
    assert krs_calib.t3_total_ok(_summary(0.5))
    assert not krs_calib.t3_total_ok(_summary(0.6))
    bad = _summary(0.5)
    del bad[0]['SSR-T3']
    assert not krs_calib.t3_total_ok(bad)


def _row(i, t3ok=True):
    return {'t3_total_ok': t3ok, 'day': f'2026-12-{1 + i // 10:02d}', 'key': f'XYZ_{1 + i % 10:02d}', 'venue': 'XYZ',
            'order': list(range(1, 7)), 'krs_w': {h: 1 / 6 for h in range(1, 7)},
            'krs_t3': {h: 0.5 for h in range(1, 7)}, 'pos': {}, 'paper_w': {}, 'mkt_w': {},
            'formal_rank': list(range(1, 7)), 'first_corner': None, 'last_corner': None, 'first_site': None}


def test_t3_total_gate_only_with_through(monkeypatch):
    base = [_row(i) for i in range(100)]
    var = [_row(i, t3ok=(i != 7)) for i in range(100)]
    monkeypatch.setattr(krs_calib, 'races', lambda root, research=None: var if research else base)
    out = krs_calib.compare_variants('x', through='2026-12-31')
    assert out['HOLD15']['formal']['races'] == 99 and out['HOLD15']['HOLD15']['races'] == 99
    assert out['HOLD15']['inconsistent_pairs_dropped'] == 1
    assert krs_calib.compare_variants('x')['HOLD15']['formal']['races'] == 100   # 診断用（判定日なし）は従来どおり


def test_rows_without_flag_are_kept(monkeypatch):
    base = [{k: v for k, v in _row(i).items() if k != 't3_total_ok'} for i in range(10)]
    monkeypatch.setattr(krs_calib, 'races', lambda root, research=None: base)
    assert krs_calib.compare_variants('x', through='2026-12-31')['HOLD15']['formal']['races'] == 10
