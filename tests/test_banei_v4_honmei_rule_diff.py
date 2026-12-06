"""B8 n336: #606（本命禁止の過半数規則）の旧/新を同じ凍結入力で計算し直し、◎・券面の差と境界を一覧化する（参考値・本番不変）。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import challengers  # noqa: E402
import engine  # noqa: E402


def _race(banned, n=10):
    rows = [{'no': i, 'no_honmei': i <= banned} for i in range(1, n + 1)]
    return {'evaluation': {'rows': rows}}


def _fake_replay(rec, cfg):
    rows = rec['evaluation']['rows']
    new = (cfg.get('patch') or {}).get('NO_HONMEI_MAJORITY_IGNORE', engine.NO_HONMEI_MAJORITY_IGNORE)
    banned = sum(r['no_honmei'] for r in rows)
    if new and banned * 2 >= len(rows):
        h = 1
    else:
        h = next((r['no'] for r in rows if not r['no_honmei']), 1)
    ev = {'rows': [dict(r, win_rank=r['no'], place_rank=r['no']) for r in rows], 'honmei': h}
    return ev, {'trio': [[h, 11, 12]], 'exact': [[h, 11, 12]], 'points': 2}


def _setup(monkeypatch, races):
    monkeypatch.setattr(challengers, 'reference_races', lambda root: races)
    monkeypatch.setattr(challengers, 'replay', _fake_replay)


def test_only_majority_races_change_and_boundary_listed(monkeypatch):
    res = {'order': [1, 2, 3], 'payouts': {'TRIO': {'1-11-12': 500}}}
    races = [('2026-12-01', '01', _race(0), res), ('2026-12-01', '02', _race(4), res),
             ('2026-12-01', '03', _race(5), res), ('2026-12-01', '04', _race(9), res)]
    _setup(monkeypatch, races)
    d = challengers.honmei_rule_diff('x')
    assert d['races'] == 4 and d['majority_races'] == 2
    assert [(r['key'], r['honmei_old'], r['honmei_new']) for r in d['changed']] == [('03', 6, 1), ('04', 10, 1)]
    assert d['unexpected'] == []
    assert [r['key'] for r in d['near_boundary']] == ['02']        # 4/10 は半数の1頭手前
    md = challengers.honmei_rule_diff_md(d)
    assert '| 2026-12-01 | 03 | 10 | 5 | 6→1 | あり |' in md


def test_production_flag_untouched(monkeypatch):
    _setup(monkeypatch, [('d', '01', _race(9), {'order': [1, 2, 3], 'payouts': {}})])
    before = engine.NO_HONMEI_MAJORITY_IGNORE
    challengers.honmei_rule_diff('x')
    assert engine.NO_HONMEI_MAJORITY_IGNORE is before is True


def test_real_replay_respects_patch_on_minimal_flag():
    assert 'NO_HONMEI_MAJORITY_IGNORE' in challengers.REPLAYABLE['patch']
