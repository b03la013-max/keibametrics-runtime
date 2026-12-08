"""2026-12-08 開催の無い日の作業 (l)：来ない馬の識別（逆方向の予測 NEP）の影の候補 NEP_TRIM。
本番（NEP_RULE=None）の順位・役割・券面は変えない。同じ人数の役割・同じ30点上限・毎レース購入・三連複/三連単のまま。
除外はコメントの否定（能力・状態の理由）だけで、情報不足・人気薄・総合指数下位だけでは外さない。"""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import challengers  # noqa: E402
import engine  # noqa: E402
import tickets  # noqa: E402
from test_banei_v4_engine import _race  # noqa: E402
from test_banei_v4_offday_20261202 import _write_day  # noqa: E402

QUEUE = Path(tickets.__file__).with_name('candidates_queue.json')
NEP = {'patch': {'NEP_RULE': {'comment_neg': True}}}


def _ev(cfg=None, race=None):
    with challengers.applied(cfg or {}):
        ev = engine.evaluate(race or _race())
        return ev, tickets.compile_race(ev)


def _weak_race(no=2):
    race = _race()
    h = race['horses'][no - 1]
    h['comment_weak'] = True                     # BWL 信号（厩舎コメントの否定）
    return race


def _order(ev, key):
    return [r['no'] for r in sorted(ev['rows'], key=lambda r: r[key])]


def test_production_off():
    assert engine.NEP_RULE is None
    ev, _ = _ev(None, _weak_race())
    assert all('nep' not in r for r in ev['rows'])


def test_excluded_horse_goes_to_bottom_others_keep_order():
    ev0, tk0 = _ev(None, _weak_race(2))
    ev1, tk1 = _ev(NEP, _weak_race(2))
    n = len(ev1['rows'])
    x = next(r for r in ev1['rows'] if r['no'] == 2)
    assert x['nep'] is True
    for key in ('win_rank', 'place_rank', 'hole_rank'):
        assert x[key] == n
        assert [k for k in _order(ev1, key) if k != 2] == [k for k in _order(ev0, key) if k != 2]
    assert not x['role_w'] and not x['role_p2'] and x['role_p3'] is None
    # 役割の人数は同じ（空いた役割は次の馬へ）
    for role in ('role_w', 'role_p2'):
        assert sum(1 for r in ev1['rows'] if r[role]) == sum(1 for r in ev0['rows'] if r[role])
    assert 0 < tk1['points'] <= tickets.CAP_TOTAL
    assert all(2 not in t for t in tk1['trio']) and all(2 not in e for e in tk1['exact'])


def test_no_exclusion_without_negative_comment():
    ev0, tk0 = _ev()
    ev1, tk1 = _ev(NEP)
    assert not any(r['nep'] for r in ev1['rows'])
    assert tk1['trio'] == tk0['trio'] and tk1['exact'] == tk0['exact']


def test_not_excluded_for_unknown_or_longshot_alone():
    r = {'cci': 0.0, 'bwl_signals': ['consecutive_loss'], 'pop': 10, 'nar_starts': 0, 'place_rank': 10}
    assert not engine.nep_excluded(r, {'comment_neg': True})
    assert engine.nep_excluded({'cci': -1.5}, {'comment_neg': True})
    assert not engine.nep_excluded({'cci': -1.5}, {})


def test_queue_entry_and_reference(tmp_path):
    q = json.loads(QUEUE.read_text())['candidates']
    assert q['NEP_TRIM']['config'] == NEP
    assert challengers.replayable(NEP)
    _write_day(tmp_path)
    ref = challengers.reference(str(tmp_path), NEP)
    a = ref['all']
    assert a['races'] == 1 and '前向きの比較・昇格には数えない' in ref['note']
    assert a['max_points_cand'] <= tickets.CAP_TOTAL
