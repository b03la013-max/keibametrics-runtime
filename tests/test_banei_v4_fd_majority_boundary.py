"""2026-12-04 ばんえい反省（司令部3 LEVEL-3 監査 P1・P0-1）: 影の候補 FD_MAJORITY の本命禁止数の境界を人工 fixture で固定する。
禁止 0頭・1頭・半数未満・ちょうど半数・n-1頭・全頭で、本番（NO_HONMEI_MAJORITY_IGNORE=False）と候補（True）の◎を確認する。
本番の値・券面・30点上限は変えない（テストのみ）。"""
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import engine  # noqa: E402

N = 10


def _rows(banned):
    """勝ち順位 1..N（no＝勝ち順位）。勝ち順位の上位から banned 頭に本命禁止。"""
    rows = []
    for i in range(1, N + 1):
        rows.append({'no': i, 'win_rank': i, 'place_rank': i, 'hole_rank': i, 'pop': i, 'odds': float(i + 1),
                     'no_honmei': i <= banned, 'force_up': False, 'role_p3': None, 'tpi_eff': 100 - i,
                     'bta_evidence': 'CONFIRMED', 'age': 5, 'wda': False, 'place_score': 100 - i, 'dcr': 80})
    return rows


def _honmei(banned, ignore, monkeypatch):
    monkeypatch.setattr(engine, 'NO_HONMEI_MAJORITY_IGNORE', ignore)
    return engine._race_level(_rows(banned), {'pace': 'M'})['honmei']


# (禁止頭数, 本番の◎, 候補の◎)
CASES = [
    (0, 1, 1),          # 禁止なし: 両方とも勝ち順位1位
    (1, 2, 2),          # 1頭: 少数なので候補も本番と同じ（禁止を飛ばして2位）
    (4, 5, 5),          # 半数未満（4/10）: 本番と同じ
    (5, 6, 1),          # ちょうど半数（5/10）: 候補は勝ち順位1位へ戻す（banned*2 >= n）
    (9, 10, 1),         # n-1 頭（11R の型）: 本番は唯一免れた最下位が◎、候補は1位
    (10, 1, 1),         # 全頭: 本番も1位へ戻る（不連続の確認）
]


@pytest.mark.parametrize('banned,prod,cand', CASES)
def test_fd_majority_boundary(banned, prod, cand, monkeypatch):
    assert _honmei(banned, False, monkeypatch) == prod
    assert _honmei(banned, True, monkeypatch) == cand


def test_production_discontinuity_recorded(monkeypatch):
    """本番の不連続（n-1頭禁止→最下位が◎、全頭禁止→1位）が残っていることを記録する（直すかは Owner 判断）。"""
    assert _honmei(N - 1, False, monkeypatch) == N
    assert _honmei(N, False, monkeypatch) == 1
    assert engine.NO_HONMEI_MAJORITY_IGNORE is False
