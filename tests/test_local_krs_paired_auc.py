"""2026-12-22 Drive 精読（HQ3_LOCAL_CP027 ISOLATED.patch・L27_MAIN・L27_MASK、GitHub #800 追試5）。
判定日つきの KRS 候補比較の 3着内 AUC が正式順位の有無に左右されない（正式順位だけ隠すと 0 に落ちた）。
CAL06（正式順位との比較）・閾値・本番 KRS・係数・券面は不変。"""
from runtime.local_autopilot import krs_calib


def _row(i, formal=True, w=None):
    n = 6
    return {'t3_total_ok': True, 'day': f'2026-12-{1 + i // 10:02d}', 'key': f'XYZ_{1 + i % 10:02d}', 'venue': 'XYZ',
            'order': list(range(1, n + 1)), 'krs_w': w or {h: (n + 1 - h) / 21 for h in range(1, n + 1)},
            'krs_t3': {h: (n + 1 - h) / 7 for h in range(1, n + 1)}, 'pos': {}, 'paper_w': {}, 'mkt_w': {},
            'formal_rank': list(range(1, n + 1)) if formal else [], 'first_corner': None, 'last_corner': None,
            'first_site': None}


def test_paired_auc_ignores_hidden_formal_rank(monkeypatch):
    base = [_row(i) for i in range(20)]
    hidden = [_row(i, formal=False) for i in range(20)]
    for B in (base, hidden):
        monkeypatch.setattr(krs_calib, 'races', lambda root, research=None, B=B: B)
        out = krs_calib.compare_variants('x', through='2026-12-31')['HOLD15']
        assert out['formal']['auc_top3'] == 1.0 and out['HOLD15']['auc_top3'] == 1.0
    # 判定日なしの診断は従来どおり（正式順位が無ければ _increment の既定値）
    monkeypatch.setattr(krs_calib, 'races', lambda root, research=None: hidden)
    assert krs_calib.compare_variants('x')['HOLD15']['formal']['auc_top3'] == 0


def test_paired_auc_helper():
    rows = [{'order': [1, 2, 3, 4], 'krs_t3': {1: .1, 2: .1, 3: .1, 4: .1}}]
    assert krs_calib._paired_auc(rows) == 0.5
    assert krs_calib._paired_auc([]) is None
    assert krs_calib._paired_auc([{'order': [1, 2, 3], 'krs_t3': {1: 1, 2: 1, 3: 1}}]) is None


def test_small_fields_dropped_only_with_through(monkeypatch):
    small = {h: 1 / 3 for h in (1, 2, 3)}
    base = [_row(i) for i in range(10)] + [dict(_row(10), order=[1, 2, 3], krs_w=small,
                                                 krs_t3={h: 1.0 for h in (1, 2, 3)})]
    monkeypatch.setattr(krs_calib, 'races', lambda root, research=None: base)
    out = krs_calib.compare_variants('x', through='2026-12-31')['HOLD15']
    assert out['formal']['races'] == 10 and out['formal']['auc_top3'] == 1.0
    assert krs_calib.compare_variants('x')['HOLD15']['formal']['races'] == 11
