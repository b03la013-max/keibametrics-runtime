"""B5（ChatGPT 2026-11-29 帯広反省）: 事前登録の時刻を queue の main commit・registry 取り込み・最初の影の凍結に分けて記録する。"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import registry  # noqa: E402


def _row(fz, sha='s1'):
    return {'winner_win_rank': 2, 'top3_in_place5': 2, 'stake': 100, 'return': 0, 'config_sha': sha, 'frozen_at': fz}


def test_every_queue_candidate_has_commit_time():
    q = json.loads(registry.QUEUE.read_text())['candidates']
    assert q and all(c.get('queued_at') and c.get('queued_commit') for c in q.values())
    assert all(registry._ts(c['queued_at']) for c in q.values())


def test_merge_queue_carries_queued_at_into_registry_even_if_already_registered():
    reg = registry.load('/nonexistent-dir-for-test')
    q = json.loads(registry.QUEUE.read_text())['candidates']
    cid = next(iter(q))
    assert reg['candidates'][cid]['queued_at'] == q[cid]['queued_at']
    reg['candidates'][cid].pop('queued_at')                     # 古い registry（データブランチ）に欠けていても埋める
    registry._merge_queue(reg)
    assert reg['candidates'][cid]['queued_at'] == q[cid]['queued_at']


def test_shadow_frozen_before_queue_commit_is_not_counted():
    x = {'post': '2026-11-29T15:00:00+09:00'}
    q = '2026-11-28T21:55:25+09:00'
    assert not registry.counts_forward(x, _row('2026-11-28T20:00:00+09:00'), 's1', None, q)
    assert registry.counts_forward(x, _row('2026-11-29T14:00:00+09:00'), 's1', None, q)
    # registry 取り込み（発走後 20:27）は指紋がある記録の比較を止めない
    assert registry.counts_forward(x, _row('2026-11-29T14:00:00+09:00'), 's1', '2026-11-29T20:27+09:00', q)
    # 発走後の凍結は従来どおり数えない
    assert not registry.counts_forward(x, _row('2026-11-29T15:05:00+09:00'), 's1', None, q)


def test_prereg_times_separates_three_times():
    reg = {'candidates': {'C1': {'queued_at': '2026-11-28T21:55:25+09:00', 'queued_commit': 'a5098fa',
                                 'registered': '2026-11-29T20:27+09:00'},
                          'C2': {'registered': '2026-11-29T20:27+09:00'}}}
    revs = [{'shadow': {'C1': _row('2026-11-29T13:00:00+09:00'), 'C2': _row('2026-11-29T12:00:00+09:00')}},
            {'shadow': {'C1': _row('2026-11-29T11:00:00+09:00'), 'C2': {'winner_win_rank': 1}}},
            {'shadow': {'C1': {'error': 'x'}}}]
    t = registry.prereg_times(revs, reg)
    assert t['C1']['first_shadow_frozen_at'] == '2026-11-29T11:00:00+09:00'
    assert t['C1']['forward_from'] == '2026-11-28T21:55:25+09:00'
    assert t['C1']['registered_after_first_shadow'] is True       # 取り込みは影の凍結より後（事前登録の時刻として読まない）
    assert t['C1']['shadow_rows_without_frozen_at'] == 0
    assert t['C2']['queued_at'] is None and t['C2']['forward_from'] == '2026-11-29T12:00:00+09:00'
    assert t['C2']['shadow_rows_without_frozen_at'] == 1
    assert reg['candidates']['C1']['first_shadow_frozen_at'] == '2026-11-29T11:00:00+09:00'


def test_step_writes_prereg_section_and_keeps_counts(tmp_path):
    d = tmp_path / '2026-11-30' / 'review'
    d.mkdir(parents=True)
    for i in range(3):
        base = {'winner_win_rank': 3, 'top3_in_place5': 2, 'stake': 2800, 'return': 0, 'frozen_at': '2026-11-30T13:41:21+09:00'}
        (d / f'R{i:03d}.review.json').write_text(json.dumps({'shadow': {'BASE': base, 'MKT30': dict(base, winner_win_rank=2)}}))
    registry.step(tmp_path)
    reg = json.loads((tmp_path / 'challenger_registry.json').read_text())
    assert 'MKT30' in reg['prereg_times'] and reg['prereg_times']['MKT30']['first_shadow_frozen_at']
    md = (tmp_path / 'improvement_status.md').read_text()
    assert '## 事前登録の時刻（B5、証拠のみ）' in md and '| MKT30 |' in md
