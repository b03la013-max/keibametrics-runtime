"""2026-12-04 反省会: 影の候補 FD_MAJORITY（本命禁止が出走の半数以上なら◎は勝ち順位1位）と、結果既知の参考値の
再計算（challengers.replay）が凍結時の本命禁止（5-2・MOP・POF）を落としていた欠陥の修正。本番の値・券面は変えない。"""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import challengers  # noqa: E402
import engine  # noqa: E402
import formula_ledger  # noqa: E402
import tickets  # noqa: E402
from test_banei_v4_engine import _race  # noqa: E402

QUEUE = Path(tickets.__file__).with_name('candidates_queue.json')


def _heavy_race():
    """11R の型: ペースH・先行多数・負担重量690kg以上が全頭（7番だけ680kg）→ 7番以外が 5-2 で本命禁止。"""
    race = _race()
    race['pace'] = 'H'
    race['moisture'] = 3.0                                          # WET（DRY だと 7番も3項目）
    for h in race['horses']:
        h['front_ok'] = True
    return race


def _ev(race, cfg=None):
    with challengers.applied(cfg or {}):
        ev = engine.evaluate(race)
        return ev, tickets.compile_race(ev)


def _by_win(ev):
    return [r['no'] for r in sorted(ev['rows'], key=lambda r: r['win_rank'])]


def test_production_default_off_and_formula_unchanged():
    assert engine.NO_HONMEI_MAJORITY_IGNORE is False
    assert 'engine.NO_HONMEI_MAJORITY_IGNORE' not in formula_ledger.constants()   # 本番の算式の版は変わらない


def test_majority_ban_production_vs_candidate():
    race = _heavy_race()
    ev0, tk0 = _ev(race)
    banned = [r['no'] for r in ev0['rows'] if r['no_honmei']]
    assert len(banned) * 2 >= len(ev0['rows']) and 7 not in banned
    assert ev0['honmei'] == 7                                       # 本番: 禁止を免れた1頭が◎（勝ち順位に関係なく）
    ev1, tk1 = _ev(race, {'patch': {'NO_HONMEI_MAJORITY_IGNORE': True}})
    assert ev1['honmei'] == _by_win(ev1)[0]                         # 候補: 勝ち順位1位
    assert 0 < tk1['points'] <= tickets.CAP_TOTAL and not tk1.get('exacta')   # 同じ30点上限・毎レース・券種は本番のまま


def test_minority_ban_unchanged():
    race = _race()                                                  # 禁止が少数のレースは本番と同じ
    ev0, tk0 = _ev(race)
    ev1, tk1 = _ev(race, {'patch': {'NO_HONMEI_MAJORITY_IGNORE': True}})
    assert sum(r['no_honmei'] for r in ev0['rows']) * 2 < len(ev0['rows'])
    assert ev1['honmei'] == ev0['honmei'] and tk1['trio'] == tk0['trio'] and tk1['exact'] == tk0['exact']


def test_replay_keeps_frozen_bans():
    race = _heavy_race()
    ev, tk = _ev(race)
    rec = json.loads(json.dumps({'race': {}, 'moisture': race['moisture'], 'pace': 'H', 'evaluation': ev, 'tickets': tk},
                                ensure_ascii=False, default=list))
    ev2, tk2 = challengers.replay(rec, {})
    assert ev2['honmei'] == ev['honmei'] == 7                       # 凍結時の 5-2 の本命禁止を落とさない
    assert sorted(map(tuple, tk2['trio'])) == sorted(map(tuple, tk['trio']))
    assert [tuple(e) for e in tk2['exact']] == [tuple(e) for e in tk['exact']]
    ev3, _ = challengers.replay(rec, {'patch': {'NO_HONMEI_MAJORITY_IGNORE': True}})
    assert ev3['honmei'] == _by_win(ev3)[0]


def test_candidate_queued_and_replayable():
    q = json.loads(QUEUE.read_text())['candidates']
    c = q['FD_MAJORITY']
    assert c['config'] == {'patch': {'NO_HONMEI_MAJORITY_IGNORE': True}}
    assert challengers.replayable(c['config'])
    assert all(hasattr(engine, k) for k in c['config']['patch'])
    same = [k for k, v in q.items() if k != 'FD_MAJORITY' and v.get('config') == c['config']]
    assert not same                                                 # 同じ設定の候補は無い


def test_red_rule_new_version_flags_low_ranked_honmei():
    import governance
    assert governance.RULES_AT == governance.RULES_HISTORY[-1][0] > governance.RULES_HISTORY[0][0]
    ev, tk = _ev(_heavy_race())                                     # 本番: 禁止を免れた7番（勝ち順位4位以下）が◎
    rec = {'feeds_present': ['kintaro', 'sbo', 'keibabook'], 'moisture': 3.0, 'evaluation': ev, 'tickets': tk}
    g = governance.pre_race(rec)
    hrank = next(r['win_rank'] for r in ev['rows'] if r['no'] == ev['honmei'])
    ids = [c['id'] for c in g['challenges']]
    assert ('P3_HONMEI_LOW_RANK' in ids) == (hrank >= 4)
    assert g['rules_at'] == governance.RULES_AT and g['production_changed'] is False
    ev2, tk2 = _ev(_race())
    g2 = governance.pre_race(dict(rec, evaluation=ev2, tickets=tk2))
    assert 'P3_HONMEI_LOW_RANK' not in [c['id'] for c in g2['challenges']]   # ◎が上位なら出ない
