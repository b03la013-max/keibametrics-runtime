"""11/30 ChatGPT ばんえい反省 P0-2・P0-3 の読み替え：着順の組が券面に無かった経路（証拠のみ、券面は不変）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime' / 'banei_autopilot'))

import review  # noqa: E402


def _fin(*roles):
    return {str(i + 1): {'in_role': r} for i, r in enumerate(roles)}


def test_selected_removed_not_formed():
    fin = _fin(True, True, True)
    tk = {'trio': [[2, 3, 8]], 'exact': [[5, 1, 8]], 'removed': [['三連単', [8, 3, 2], 'REDUNDANT-THIN-THIRD']]}
    d = review.drop_path(fin, (8, 3, 2), tk)
    assert d == {'path_trio': 'SELECTED', 'path_exact': 'REMOVED:REDUNDANT-THIN-THIRD', 'hit_outside_role': False}
    # 11/30 6R の型：役割の全組合せにあったが、作られず削除の記録も無い
    d = review.drop_path(fin, (8, 3, 2), {'trio': [[1, 5, 8]], 'exact': [[5, 1, 8]], 'removed': []})
    assert d['path_trio'] == 'NOT_FORMED' and d['path_exact'] == 'NOT_FORMED'


def test_trio_removed_matches_unordered_and_out_of_role():
    tk = {'trio': [], 'exact': [], 'removed': [('三連複', (2, 3, 8), 'LOW-MATERIALITY')]}
    assert review.drop_path(_fin(True, True, True), (8, 3, 2), tk)['path_trio'] == 'REMOVED:LOW-MATERIALITY'
    assert review.drop_path(_fin(True, False, True), (8, 2, 3), {'trio': [], 'exact': [], 'removed': []}) == {
        'path_trio': 'OUT_OF_ROLE', 'path_exact': 'NO_EXACT', 'hit_outside_role': False}


def test_hit_outside_role_is_flagged():
    # 11/30 2R の型：3着馬に役割が無いのに穴印の線で三連複・三連単が当たった
    tk = {'trio': [[3, 6, 9]], 'exact': [[9, 3, 6]], 'removed': []}
    d = review.drop_path(_fin(True, True, False), (9, 3, 6), tk)
    assert d == {'path_trio': 'SELECTED', 'path_exact': 'SELECTED', 'hit_outside_role': True}


def test_summary_counts_and_skips_old_reviews():
    revs = [{'funnel': {'path_trio': 'SELECTED', 'path_exact': 'REMOVED:CAP-STOP-EXACT', 'hit_outside_role': True}},
            {'funnel': {'path_trio': 'NOT_FORMED', 'path_exact': 'NOT_FORMED', 'hit_outside_role': False}},
            {'funnel': {'winner_in_W': True}}]                         # 旧い反省（経路なし）は数えない
    s = review.drop_path_summary(revs)
    assert s == {'trio': {'SELECTED': 1, 'NOT_FORMED': 1}, 'exact': {'REMOVED': 1, 'NOT_FORMED': 1}, 'hit_outside_role': 1}
