"""Owner 2026-12-15「2a」（OD-BAN-20261208-OBJECTIVE-CLASS）：影の候補を目的別（勝ち順位／2・3着の捕捉／券面）に分けて
昇格・引退を判定する。100R・2開催期間・水分帯2つ・候補数での補正は同じ。登録時刻より前のレースは目的別に数えない。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import registry  # noqa: E402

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


def test_place_candidate_needs_capture_gain_and_multiplicity():
    cid = 'P1'
    cand = {'config': {'patch': {'SECOND_EVAL': {'on': 1}}}, 'registered': REG}
    good = _revs(120, cid, lambda i: {'top3_in_place5': 0.6 + (0.2 if i % 2 else 0.0)})
    t = registry.compare(good, cid, '2026-12-10', 1, cand=cand, base_cfg={})
    assert t['objective'] == 'PLACE' and t['promote'] and t['promote_reason'] == 'OBJECTIVE_PLACE'
    flat = _revs(120, cid, lambda i: {'top3_in_place5': 0.6 + (0.2 if i % 2 else -0.2)})
    assert not registry.compare(flat, cid, '2026-12-10', 1, cand=cand, base_cfg={})['promote']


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
