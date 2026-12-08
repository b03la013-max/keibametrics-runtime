"""ばんえい司令部3 2026-12-08 非開催日検収（Drive q-1147）:
§2-2 strict_structure は件数だけでなく集合差も記録する（記録のみ）。
§3 勝ち順位を変えない候補は registry.compare の upper が必ず0で昇格条件を満たせない → winner_rank_invariant を記録・表示（判定は不変）。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import registry  # noqa: E402
import tickets  # noqa: E402


def test_strict_structure_same_count_different_members():
    rows = {1: {'role_p3': 'BUY'}, 2: {'role_p3': 'BUY'}, 3: {'role_p3': 'BUY'}, 4: {'role_p3': None}}
    s = tickets.strict_structure(rows, [1], [2], [1, 2, 3, 4], [(1, 2, 4)])
    assert s['mismatch'] is False                 # 件数は1対1で一致
    assert s['set_mismatch'] is True and s['strict_only'] == 1 and s['compiler_only'] == 1
    s = tickets.strict_structure(rows, [1], [2], [1, 2, 3, 4], [[1, 2, 3]])
    assert s['set_mismatch'] is False and s['strict_only'] == 0 and s['compiler_only'] == 0 and s['record_only']


def _run(monkeypatch, deltas, n=120):
    pairs = []
    for i in range(n):
        b = {'winner_win_rank': 3, 'top3_in_place5': 2, 'stake': 3000, 'return': 2000}
        c = dict(b, winner_win_rank=3 + deltas[i % len(deltas)], **{'return': 6000})
        pairs.append((b, c, {'day': '2026-12-0%d' % (i % 2 + 1)}))
    monkeypatch.setattr(registry, '_pairs', lambda *a, **k: pairs)
    monkeypatch.setattr(registry, 'spread', lambda xs: {'meetings': ['a', 'b'], 'moisture_bands': ['MID', 'WET'], 'spread_ok': True})
    return registry.compare([], 'X', None, 1)


def test_rank_invariant_candidate_cannot_promote_and_is_flagged(monkeypatch):
    r = _run(monkeypatch, [0])
    assert r['winner_rank_invariant'] is True and r['upper'] == 0 and r['promote'] is False


def test_rank_improving_control_unchanged(monkeypatch):
    r = _run(monkeypatch, [-1])
    assert r['winner_rank_invariant'] is False and r['upper'] < 0 and r['promote'] is True


def test_status_md_shows_invariant_label(tmp_path):
    reg = {'production': {'version': 'v', 'id': 'BASE'}, 'candidates': {'SECOND_SPLIT': {'what': 'x'}}, 'history': []}
    registry._status_md(tmp_path, reg, {'SECOND_SPLIT': {'n': 120, 'winner_rank_invariant': True, 'promote': False}})
    md = (tmp_path / 'improvement_status.md').read_text()
    assert '勝ち順位不変' in md
