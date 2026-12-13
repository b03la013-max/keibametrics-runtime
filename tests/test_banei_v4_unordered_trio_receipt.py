"""司令部3 2026-12-13（Drive q-1195）の接続：三連複の無順序の経路と、凍結 Receipt の本番の版・設定の指紋（記録のみ、券面不変）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime' / 'banei_autopilot'))

import challengers  # noqa: E402
import review  # noqa: E402
import run  # noqa: E402


def _fin(*roles):
    return {str(i + 1): {'in_role': r} for i, r in enumerate(roles)}


def test_unordered_trio_universe_12_13_r4():
    # 12/13 4R：1着8（W なし・P2・P3）、2着2（W・P2）、3着10（W・P3）。着順どおりでは W 外だが無順序では 10-W・2-P2・8-P3
    roles = {8: {'P2', 'P3'}, 2: {'W', 'P2'}, 10: {'W', 'P3'}, 4: {'W'}}
    assert review.trio_in_unordered_universe(roles, (8, 2, 10))
    assert not review.trio_in_unordered_universe({8: {'P3'}, 2: {'P3'}, 10: {'W'}}, (8, 2, 10))
    d = review.drop_path(_fin(False, True, True), (8, 2, 10), {'trio': [], 'exact': [], 'removed': []}, roles=roles)
    assert d['path_trio'] == 'OUT_OF_ROLE'                 # 従来の数え方は不変
    assert d['path_trio_unordered'] == 'NOT_FORMED'


def test_unordered_keeps_selected_and_removed_and_old_calls():
    roles = {1: {'W'}, 2: {'P2'}, 3: {'P3'}}
    d = review.drop_path(_fin(True, True, True), (1, 2, 3), {'trio': [[1, 2, 3]], 'exact': [], 'removed': []}, roles=roles)
    assert d['path_trio'] == d['path_trio_unordered'] == 'SELECTED'
    d = review.drop_path(_fin(True, True, True), (1, 2, 3), {'trio': [], 'exact': [], 'removed': []})
    assert 'path_trio_unordered' not in d                  # roles を渡さない呼び出しは従来どおり


def test_summary_counts_unordered_only_when_present():
    revs = [{'funnel': {'path_trio': 'OUT_OF_ROLE', 'path_trio_unordered': 'NOT_FORMED', 'path_exact': 'OUT_OF_ROLE'}},
            {'funnel': {'path_trio': 'SELECTED', 'path_trio_unordered': 'SELECTED', 'path_exact': 'NOT_FORMED'}}]
    s = review.drop_path_summary(revs)
    assert s['trio'] == {'OUT_OF_ROLE': 1, 'SELECTED': 1}
    assert s['trio_unordered'] == {'NOT_FORMED': 1, 'SELECTED': 1}
    assert 'trio_unordered' not in review.drop_path_summary([{'funnel': {'path_trio': 'SELECTED', 'path_exact': 'NO_EXACT'}}])


def test_production_receipt_names_version_and_config():
    reg = {'production': {'version': 'KM-BAN-v4.0-static-r1+MKT50@20261212', 'config': {'patch': {'MARKET_W': 0.5}}}}
    r = run.production_receipt(reg)
    assert r['production_version'] == 'KM-BAN-v4.0-static-r1+MKT50@20261212'
    assert r['production_config_sha'] == challengers.config_sha({'patch': {'MARKET_W': 0.5}})
    assert r['production_config_sha'].startswith('c2ac18994ce9')   # 12/13 の BASE の config_sha と同じ指紋
    assert run.production_receipt({}) == {'production_version': None, 'production_config_sha': challengers.config_sha({})}
