"""ばんえい司令部3 2026-12-09 非開催日研究（Drive q-1149）§3：counts_forward は凍結時刻・発走時刻・事前登録が欠けても、
config_sha の一致だけで前向き比較に数え、時刻は文字列で比べる。厳密な前向き比較（事前登録 ≤ 凍結 < 発走、オフセット付き日時、
指紋一致）で影の候補の昇格・引退を数える（Owner 2026-12-18「２揃ったものだけ」。counts_forward は不変）。司令部の合成12例を再現する。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import registry  # noqa: E402

SHA = 'abc'
REG = '2026-12-05T20:00:00+09:00'


def _case(post='2026-12-06T14:00:00+09:00', fz='2026-12-06T13:50:00+09:00', sha=SHA, prereg=REG, queued=None):
    x = {'post': post}
    row = {'frozen_at': fz, 'config_sha': sha}
    cur = registry.counts_forward(x, row, SHA, prereg, queued)
    strict = registry.strict_forward_reasons(x, row, SHA, queued or prereg)
    return cur, not strict, strict


def test_synthetic_12_cases_match_research_expectations():
    exp = {  # 名前: (現行, 厳密の期待)
        'normal': (True, True), 'no_freeze': (True, False), 'no_post': (True, False),
        'before_registration_matching_hash': (True, False), 'before_queued_commit': (False, False),
        'queued_before_freeze_registration_later': (True, True), 'wrong_hash': (False, False),
        'no_hash_legacy': (True, False), 'same_instant_different_offset': (True, False),
        'earlier_instant_lexically_later': (False, True), 'bad_timestamp': (False, False), 'no_preregistration': (True, False)}
    got = {
        'normal': _case(),
        'no_freeze': _case(fz=None),
        'no_post': _case(post=None),
        'before_registration_matching_hash': _case(fz='2026-12-05T19:00:00+09:00', post='2026-12-05T19:10:00+09:00'),
        'before_queued_commit': _case(fz='2026-12-05T19:00:00+09:00', post='2026-12-05T19:10:00+09:00', queued='2026-12-05T19:30:00+09:00'),
        'queued_before_freeze_registration_later': _case(prereg='2026-12-06T20:00:00+09:00', queued='2026-12-05T21:00:00+09:00'),
        'wrong_hash': _case(sha='zzz'),
        'no_hash_legacy': _case(sha=None),
        # 同じ瞬間（05:00Z）を別オフセットで：凍結 = 発走 なので厳密には数えない。文字列比較では '05:00Z' < '14:00+09' で通る
        'same_instant_different_offset': _case(post='2026-12-06T14:00:00+09:00', fz='2026-12-06T05:00:00+00:00'),
        # 凍結 13:50 JST（=04:50Z）は発走 05:00Z より前だが、文字列では '13:50' > '05:00' で現行は数えない
        'earlier_instant_lexically_later': _case(post='2026-12-06T05:00:00+00:00', fz='2026-12-06T13:50:00+09:00'),
        'bad_timestamp': _case(fz='not-a-time', post='2026-12-06T13:00:00+09:00'),
        'no_preregistration': _case(prereg=None),
    }
    strict_ok = sum(got[k][1] == exp[k][1] for k in exp)
    current_diff = sum(got[k][0] != exp[k][1] for k in exp)
    assert strict_ok == 12, {k: (got[k], exp[k]) for k in exp if got[k][1] != exp[k][1]}
    assert current_diff == 7                                  # 司令部の記録「現行厳密要件 FAIL 7/12」
    assert {k: got[k][0] for k in exp} == {k: v[0] for k, v in exp.items()}   # 現行関数の挙動は変えていない


def test_reasons_are_named():
    _, ok, why = _case(fz=None, sha=None, prereg=None)
    assert not ok and {'no_frozen_at', 'no_row_sha', 'no_preregistration'} <= set(why)


def test_compare_promotes_on_strict_races_only(monkeypatch):
    import challengers
    cfg = {'patch': {}}
    cand = {'config': cfg, 'registered': REG}
    sha = challengers.config_sha(cfg)
    bsha = challengers.config_sha({})
    pairs = []
    for i in range(120):
        b = {'winner_win_rank': 3, 'top3_in_place5': 2, 'stake': 3000, 'return': 2000,
             'frozen_at': '2026-12-06T13:50:00+09:00', 'config_sha': bsha}
        c = dict(b, winner_win_rank=2, config_sha=sha if i % 2 == 0 else None)
        pairs.append((b, c, {'day': '2026-12-06', 'post': '2026-12-06T14:00:00+09:00'}))
    monkeypatch.setattr(registry, '_pairs', lambda *a, **k: pairs)
    monkeypatch.setattr(registry, 'spread', lambda xs: {'meetings': ['a', 'b'], 'moisture_bands': ['MID', 'WET'], 'spread_ok': True})
    r = registry.compare([], 'X', None, 1, cand=cand, base_cfg={})
    assert r['strict_forward_n'] == 60 and r['legacy_forward_n'] == 60
    assert r['legacy_reasons'] == {'cand:no_row_sha': 60}
    assert r['n'] == 60 and r['n_counts_forward'] == 120 and r['decision_basis'] == 'STRICT'
    assert r['promote'] is False                              # Owner 2026-12-18：STRICT 60R では 100R に足りない
    guard = registry.compare([], 'PREV', None, 1, cand=dict(cand, guard_of='X'), base_cfg={})
    assert guard['n'] == 120 and guard['decision_basis'] == 'COUNTS_FORWARD'   # 戻す判定は従来のまま
    for _, c, _ in pairs:
        c['config_sha'] = sha
    r = registry.compare([], 'X', None, 1, cand=cand, base_cfg={})
    assert r['n'] == 120 and r['promote'] is True
    for _, c, _ in pairs:
        c['config_sha'] = None
    r = registry.compare([], 'X', None, 1, cand=cand, base_cfg={})
    assert r['n'] == 0 and r['legacy_forward_n'] == 120 and not r.get('promote')
    monkeypatch.setitem(registry.STRICT_PROMOTE, 'enabled', False)            # 元に戻すスイッチ
    assert registry.compare([], 'X', None, 1, cand=cand, base_cfg={})['promote'] is True


def test_status_md_shows_strict_table(tmp_path):
    reg = {'production': {'version': 'v', 'id': 'BASE'}, 'candidates': {'AXIS2': {'what': 'x'}}, 'history': []}
    registry._status_md(tmp_path, reg, {'AXIS2': {'n': 96, 'strict_forward_n': 40, 'legacy_forward_n': 56,
                                                  'legacy_reasons': {'cand:no_frozen_at': 56}}})
    md = (tmp_path / 'improvement_status.md').read_text()
    assert '厳密な前向き比較の検収' in md and '| AXIS2 | 96 | 40 | 56 | cand:no_frozen_at 56 |' in md
