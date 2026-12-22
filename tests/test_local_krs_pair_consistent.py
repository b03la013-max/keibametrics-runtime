"""2026-12-22 Drive 精読（HQ3_LOCAL_CP025 ISOLATED.patch・L25_C800、GitHub #800 追試3）。
正式 KRS と研究版を同じレースで比べるとき、両腕の結果（着順）や対象馬が食い違う対が件数だけ揃うと、
架空100対で公開判定 ADOPT・隔離案 KEEP と判定が分かれた → 両腕の着順が同じ・重複なし・着順の馬が対象内・
SSR-T3 の対象馬が同じ対だけを使い、外した数を inconsistent_pairs_dropped に残す。診断・採否の入力の衛生のみ
（閾値・最低件数・本番 KRS・係数・券面は不変）。"""
from runtime.local_autopilot import krs_calib


def _row(i, order=None, t3=None, w=None):
    ids = range(1, 7)
    return {'day': f'2026-12-{1 + i // 10:02d}', 'key': f'XYZ_{1 + i % 10:02d}', 'venue': 'XYZ',
            'order': list(order or range(1, 7)), 'krs_w': w or {h: 1 / 6 for h in ids},
            'krs_t3': t3 or {h: 0.5 for h in ids}, 'pos': {}, 'paper_w': {}, 'mkt_w': {},
            'formal_rank': list(ids), 'first_corner': None, 'last_corner': None, 'first_site': None}


def test_pair_consistent_cases():
    a = _row(0)
    assert krs_calib._pair_consistent(a, _row(0))
    assert not krs_calib._pair_consistent(a, _row(0, order=[2, 1, 3, 4, 5, 6]))        # 結果の定義が違う
    assert not krs_calib._pair_consistent(_row(0, order=[1, 1, 3, 4, 5]), _row(0, order=[1, 1, 3, 4, 5]))  # 重複
    assert not krs_calib._pair_consistent(_row(0, order=[1, 2, 3, 4, 9]), _row(0, order=[1, 2, 3, 4, 9]))  # 対象外の馬
    assert not krs_calib._pair_consistent(a, _row(0, t3={h: 0.5 for h in range(1, 6)}))   # T3 の対象が違う
    assert krs_calib._pair_consistent(_row(0, order=[3, 1, 2, 4, 5]), _row(0, order=[3, 1, 2, 4, 5]))   # 中止馬は着順外でよい


def test_inconsistent_pairs_dropped_from_both_arms(monkeypatch):
    base = [_row(i) for i in range(10)]
    var = [_row(i) for i in range(9)] + [_row(9, order=[6, 5, 4, 3, 2, 1])]
    monkeypatch.setattr(krs_calib, 'races', lambda root, research=None: var if research else base)
    out = krs_calib.compare_variants('x', through='2026-12-31')
    for name, row in out.items():
        assert row['formal']['races'] == 9 and row[name if name != 'BASE' else 'BASE']['races'] == 9
        assert row['inconsistent_pairs_dropped'] == 1 and row['unusable_pairs_dropped'] == 1


def test_consistent_pairs_unchanged(monkeypatch):
    rows = [_row(i) for i in range(10)]
    monkeypatch.setattr(krs_calib, 'races', lambda root, research=None: rows)
    out = krs_calib.compare_variants('x')
    assert all(r['inconsistent_pairs_dropped'] == 0 and r['formal']['races'] == 10 for r in out.values())
