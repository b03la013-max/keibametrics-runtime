"""HQ3 BAN CP052（2026-12-28）：反省会の「最高配当を除いた PFS」が、払戻だけ除くのか、そのレースを投資ごと除くのかが
書かれていなかった（12/28 の 33.9% は丸めで両方に一致）。両方を出し、表示に定義を書く（証拠のみ）。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import review  # noqa: E402


def _r(stake, ret):
    return {'stake': stake, 'return': ret}


def test_two_definitions_are_both_reported():
    revs = [_r(2800, 7710), _r(3000, 0), _r(2800, 5000), _r(3000, 0)]
    r = review.payout_robustness(revs)
    assert r['pfs_without_top1'] == round(100 * 5000 / (11600 - 2800), 1)          # レースを投資ごと除く
    assert r['pfs_without_top1_payout_only'] == round(100 * 5000 / 11600, 1)        # 払戻だけ除く
    assert r['pfs_without_top2_payout_only'] == 0.0
    assert r['pfs_without_top3_payout_only'] == 0.0


def test_payout_only_none_for_small_samples():
    r = review.payout_robustness([_r(1000, 3000)])
    assert r['pfs_without_top1_payout_only'] is None


def test_markdown_names_the_definition():
    revs = [_r(1000, 0), _r(1000, 4000), _r(1000, 0), _r(1000, 1200)]
    s = {'robustness': review.payout_robustness(revs)}
    L = []
    r = s['robustness']
    assert r['pfs_without_top1_payout_only'] == 30.0
    src = open(review.__file__, encoding='utf-8').read()
    assert '最高配当のレースを投資ごと除くと' in src and '払戻だけ除き投資は残す' in src
