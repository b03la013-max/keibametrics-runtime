"""2026-12-24 開催の無い日の作業 (l)：NEP の人気版（engine.NEP_RULE={'pop_bottom': k}、影の研究のみ）。
本番（NEP_RULE=None）は不変。人気の下から k 頭を順位の最下位へ移し、役割の人数・30点上限は同じ。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import challengers  # noqa: E402
import engine  # noqa: E402
import nep_study  # noqa: E402
import tickets  # noqa: E402
from test_banei_v4_engine import _race  # noqa: E402
from test_banei_v4_offday_20261202 import _write_day  # noqa: E402

POP2 = {'patch': {'NEP_RULE': {'pop_bottom': 2}}}


def _rows(pops):
    return [{'no': i + 1, 'pop': p} for i, p in enumerate(pops)]


def test_pop_bottom_basic_and_guards():
    assert engine.nep_pop_bottom(_rows([1, 2, 3, 4, 5, 6]), 2) == {5, 6}
    assert engine.nep_pop_bottom(_rows([6, 5, 4, 3, 2, 1]), 1) == {1}
    assert engine.nep_pop_bottom(_rows([1, 2, 3, None, 5, 6]), 2) == set()      # 人気の欠け → 外さない
    assert engine.nep_pop_bottom(_rows([1, 2, 3, 4]), 2) == set()               # 頭数が k+3 未満
    assert engine.nep_pop_bottom(_rows([1, 2, 3, 4, 5, 5]), 1) == set()          # 境目の同値は外さない
    assert engine.nep_pop_bottom(_rows([1, 2, 3, 4, 5, 5]), 2) == {5, 6}
    assert engine.nep_pop_bottom(_rows([1, 2, 3, 4, 4, 4]), 2) == set()
    assert engine.nep_pop_bottom(_rows([1, 2, 3, 4, 5, 6]), None) == set()


def test_production_off_and_demote_keeps_roles_and_cap():
    assert engine.NEP_RULE is None
    with challengers.applied({}):
        ev0 = engine.evaluate(_race())
    with challengers.applied(POP2):
        ev1 = engine.evaluate(_race())
        tk1 = tickets.compile_race(ev1)
    n = len(ev1['rows'])
    bottom = engine.nep_pop_bottom(ev1['rows'], 2)
    assert len(bottom) == 2
    for r in ev1['rows']:
        if r['no'] in bottom:
            assert r['nep'] and r['win_rank'] > n - 2 and r['place_rank'] > n - 2
            assert not r['role_w'] and not r['role_p2']
    for role in ('role_w', 'role_p2'):
        assert sum(1 for r in ev1['rows'] if r[role]) == sum(1 for r in ev0['rows'] if r[role])
    assert 0 < tk1['points'] <= tickets.CAP_TOTAL


def test_comment_rule_unchanged():
    assert engine.nep_excluded({'cci': -1.0}, {'comment_neg': True})
    assert not engine.nep_excluded({'no': 3, 'pop': 9}, {'pop_bottom': 2})         # 集合が無ければ外さない
    assert engine.nep_excluded({'no': 3, 'pop': 9}, {'pop_bottom': 2}, bottom={3})


def test_study_runs_on_reference(tmp_path):
    _write_day(tmp_path)
    assert challengers.replayable(POP2)
    s = nep_study.study(str(tmp_path), {'patch': {'MARKET_W': 0.5}}, ks=(2,), ref_ks=(2,))
    t = s['exclusion'][2]
    assert t['races'] == 1 and t['excluded'] == 2 and 0 <= t['in_top3'] <= 2
    a = s['reference'][2]['all']
    assert a['races'] == 1 and a['max_points_cand'] <= tickets.CAP_TOTAL
    rb = s['reference'][2]['robustness']
    assert rb['races'] == 1 and 'net_ex_top1' in rb and len(rb['day_boot_90']) == 2
    assert '前向き' in s['note']
