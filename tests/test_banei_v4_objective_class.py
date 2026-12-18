"""Owner 2026-12-15「2a」（OD-BAN-20261208-OBJECTIVE-CLASS）：影の候補を目的別（勝ち順位／2・3着の捕捉／券面）に分けて
昇格・引退を判定する。100R・2開催期間・水分帯2つ・候補数での補正は同じ。登録時刻より前のレースは目的別に数えない。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import pytest  # noqa: E402
import registry  # noqa: E402


@pytest.fixture(autouse=True)
def _class_rules_only(monkeypatch):
    """目的別の条件だけを見る合成データ（設定の指紋なし）。STRICT で数えることは test_banei_v4_strict_forward.py で確かめる。"""
    monkeypatch.setitem(registry.STRICT_PROMOTE, 'enabled', False)

REG = '2026-12-10T10:00:00+09:00'


def _revs(n, cid, cand_fn, start_day=16, before=False):
    out = []
    for i in range(n):
        day = f'2026-12-{start_day + i // 12:02d}' if not before else f'2026-12-{11 + i // 12:02d}'
        post = f'{day}T{13 + (i % 12) // 2:02d}:{(i % 2) * 30:02d}:00+09:00'
        fz = f'{day}T12:00:00+09:00'
        b = {'winner_win_rank': 2, 'top3_in_place5': 0.6, 'stake': 3000, 'return': 2000 + (i % 5) * 100, 'frozen_at': fz}
        c = dict(b, **cand_fn(i), frozen_at=fz)
        out.append({'day': day, 'post': post, 'meeting': '0418' if i % 2 else '0419',
                    'moisture_band': 'WET' if i % 3 else 'MID', 'shadow': {'BASE': b, cid: c}})
    return out


def test_objective_by_config_keys():
    base = {'patch': {'MARKET_W': 0.5}}
    assert registry.objective_of({'config': {'tpatch': {'FORCE_TRIO_AXIS': 2}}}, base) == 'TICKET'
    assert registry.objective_of({'config': {'patch': {'MARKET_W': 0.5, 'SECOND_EVAL': {'a': 1}}}}, base) == 'PLACE'
    assert registry.objective_of({'config': {'patch': {'MARKET_W': 0.3}}}, base) == 'WINNER_RANK'
    assert registry.objective_of({'config': {'patch': {'NEP_RULE': {}}}}, base) == 'WINNER_RANK'
    assert registry.objective_of({'config': {}, 'objective': 'PLACE'}, base) == 'PLACE'


def test_ticket_candidate_promotes_by_objective_after_100R():
    cid = 'T1'
    cand = {'config': {'tpatch': {'X': 1}}, 'registered': REG, 'status': 'SHADOW'}
    revs = _revs(120, cid, lambda i: {'return': 2000 + (i % 5) * 100 + 600})
    t = registry.compare(revs, cid, '2026-12-10', 1, cand=cand, base_cfg={})
    assert t['winner_rank_invariant'] is True          # 従来の条件では昇格できない構造
    assert t['objective'] == 'TICKET'
    assert t['objective_eval']['n_class'] == 120 and t['objective_eval']['promote_class']
    assert t['promote'] and t['promote_reason'] == 'OBJECTIVE_TICKET'


def test_ticket_not_promoted_below_100R_or_when_rank_worsens():
    cid = 'T1'
    cand = {'config': {'tpatch': {'X': 1}}, 'registered': REG}
    t = registry.compare(_revs(96, cid, lambda i: {'return': 2600 + (i % 5) * 100}), cid, '2026-12-10', 1, cand=cand, base_cfg={})
    assert not t['promote']
    t = registry.compare(_revs(120, cid, lambda i: {'return': 2600 + (i % 5) * 100, 'winner_win_rank': 3}),
                         cid, '2026-12-10', 1, cand=cand, base_cfg={})
    assert not t['promote'] and t['objective_eval']['checks']['rank'] is False


def test_races_before_registration_are_not_counted_for_objective():
    cid = 'T1'
    cand = {'config': {'tpatch': {'X': 1}}, 'registered': REG}
    revs = _revs(60, cid, lambda i: {'return': 2600 + (i % 5) * 100}, before=True)   # 12/11〜12/15 の昼（登録 12/15 23:00 より前）
    t = registry.compare(revs, cid, '2026-12-10', 1, cand=cand, base_cfg={})
    assert t['objective_eval']['n_class'] == 0 and not t['promote']


def _pce(x):
    return {'place_capture_excess': x, 'second_in_p2': x > 0, 'third_in_p3': x > 0, 'p2_size': 6, 'p3_size': 8,
            'second_rank_cond': 2, 'third_rank_cond': 3}


def _place_revs(n, cid, cand_x, base_x=0.2):
    revs = _revs(n, cid, lambda i: _pce(cand_x(i)))
    for r in revs:
        r['shadow']['BASE'].update(_pce(base_x))
    return revs


def test_place_candidate_needs_capture_gain_and_multiplicity():
    """司令部3 2026-12-16 P0-2：PLACE は 2着∈P2・3着∈P3 の頭数で補正した捕捉（place_capture_excess）で判定する。
    複勝上位5頭（top3_in_place5）が本番と同じでも、2着・3着の識別が良くなれば昇格できる。"""
    cid = 'P1'
    cand = {'config': {'patch': {'SECOND_EVAL': {'on': 1}}}, 'registered': REG}
    good = _place_revs(120, cid, lambda i: 0.2 + (0.4 if i % 2 else 0.0))
    t = registry.compare(good, cid, '2026-12-10', 1, cand=cand, base_cfg={})
    assert all(r['shadow'][cid]['top3_in_place5'] == r['shadow']['BASE']['top3_in_place5'] for r in good)
    assert t['objective'] == 'PLACE' and t['promote'] and t['promote_reason'] == 'OBJECTIVE_PLACE'
    assert t['objective_eval']['primary'] == 'place_capture_excess_diff' and t['strength'] > 0
    assert t['objective_eval']['place_split_class']['cand']['p2_size'] == 6
    flat = _place_revs(120, cid, lambda i: 0.2 + (0.4 if i % 2 else -0.4))
    assert not registry.compare(flat, cid, '2026-12-10', 1, cand=cand, base_cfg={})['promote']


def test_place_rows_without_frozen_roles_do_not_count():
    """役割の集合を凍結していない古い影の記録は PLACE の判定に数えない（欠測を合格にしない）。"""
    cid = 'P1'
    cand = {'config': {'patch': {'SECOND_EVAL': {'on': 1}}}, 'registered': REG}
    revs = _revs(120, cid, lambda i: {'top3_in_place5': 0.8})
    t = registry.compare(revs, cid, '2026-12-10', 1, cand=cand, base_cfg={})
    assert t['objective_eval']['n_class'] == 0 and not t['promote']


def test_missing_pfs_is_not_a_pass():
    """司令部3 2026-12-16 P0-3：最高1本除き回収率が計算できないときは合格にしない。"""
    cid = 'T1'
    cand = {'config': {'tpatch': {'X': 1}}, 'registered': REG}
    revs = _revs(120, cid, lambda i: {'return': 2600 + (i % 5) * 100})
    for r in revs:                                    # 投資0：回収率が計算できない
        for k in ('BASE', cid):
            r['shadow'][k]['stake'] = 0
    t = registry.compare(revs, cid, '2026-12-10', 1, cand=cand, base_cfg={})
    assert t['objective_eval']['pfs_missing'] and t['objective_eval']['checks']['pfs'] is False and not t['promote']


def test_selection_money_guard_first_then_strength():
    """司令部3 2026-12-16 P0-1：複数の合格候補は 資金の安全弁の PREV → 合格の強さ → 勝ち順位差 の順。"""
    reg = {'candidates': {k: {'config': {}} for k in ('A', 'B', 'C', 'PREV')}}
    table = {'A': {'promote': True, 'promote_reason': 'WINNER_RANK', 'strength': 1.2, 'mean_rank_diff': -0.30},
             'B': {'promote': True, 'promote_reason': 'OBJECTIVE_TICKET', 'strength': 3.5, 'mean_rank_diff': 0.0},
             'C': {'promote': True, 'promote_reason': 'OBJECTIVE_PLACE', 'strength': 2.0, 'mean_rank_diff': -0.05}}
    assert [c for _, c in registry.select_winner(table, reg)] == ['B', 'C', 'A']
    table['PREV'] = {'promote': True, 'promote_reason': 'MONEY_GUARD', 'strength': 0.1, 'mean_rank_diff': 0.4}
    assert registry.select_winner(table, reg)[0][1] == 'PREV'
    table['D'] = {'promote': True, 'promote_reason': 'WINNER_RANK', 'strength': None, 'mean_rank_diff': -1.0}
    reg['candidates']['D'] = {'config': {}}
    assert registry.select_winner(table, reg)[-1][1] == 'D'          # 強さが計算できない候補は後ろ
    table['E'] = {'promote': False, 'strength': 9.9}
    reg['candidates']['E'] = {'config': {}}
    assert 'E' not in [c for _, c in registry.select_winner(table, reg)]


def test_winner_rank_candidates_unchanged():
    cid = 'W1'
    cand = {'config': {'patch': {'MARKET_W': 0.3}}, 'registered': REG}
    t = registry.compare(_revs(120, cid, lambda i: {'return': 2600 + (i % 5) * 100}), cid, '2026-12-10', 1, cand=cand, base_cfg={})
    assert t['objective'] == 'WINNER_RANK' and not t['promote'] and 'promote_class' not in t['objective_eval']


def test_spread_still_required():
    cid = 'T1'
    cand = {'config': {'tpatch': {'X': 1}}, 'registered': REG}
    revs = _revs(120, cid, lambda i: {'return': 2600 + (i % 5) * 100})
    for x in revs:
        x['meeting'] = '0418'
    t = registry.compare(revs, cid, '2026-12-10', 1, cand=cand, base_cfg={})
    assert not t['promote'] and t['objective_eval']['checks']['spread'] is False
