"""Owner 2026-12-07 decision 1: W width (W_PLUS_STATIC2_SAME_BUDGET) adopted for Production."""
from copy import deepcopy
import glob
import json
from pathlib import Path
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'runtime'), str(ROOT / 'runtime/jra_source_runtime'), str(ROOT / 'runtime/analysis'),
                str(ROOT / 'tests')]
import jra_w_width_adoption as W  # noqa: E402
from jra_aki_v21 import apply_authorized_v21  # noqa: E402
from jra_aki_capital_preflight import AKICapitalError, verify_aki_ticket_binding  # noqa: E402
from minimum_efficient_coverage import build_mec_plan  # noqa: E402
from capital_policy import resolve_capital_policy  # noqa: E402
from test_jra_aki_v21_enacted import fixture  # noqa: E402


@pytest.fixture
def adopted_from_october(monkeypatch):
    """The real record starts 2026-12-08; the synthetic AKI fixture is dated 2026-10-11."""
    record = json.loads((ROOT / W.RECORD_PATH).read_text())
    record['effective_from'] = '2026-10-01T00:00:00+09:00'
    monkeypatch.setattr(W, 'load_record', lambda root: deepcopy(record))
    return record


def single_head():
    q, s, a = fixture('solid')
    selected = apply_authorized_v21(q, s, a, root=ROOT)
    assert len(W._live(selected, 'W')) == 1
    return selected, q, s, a


def test_adoption_record_and_ledger_entry_are_consistent():
    record = json.loads((ROOT / W.RECORD_PATH).read_text())
    assert record['profile'] == W.PROFILE and record['arm'] == W.ARM
    # 2026-12-26 の開催日の反省で、登録済みの戻しの条件（適用 31R で最高配当除外の回収率が影より 10 ポイント以上低い）により戻した
    assert record['status'] == 'ROLLED_BACK' and record['effective_until'] == '2026-12-27T00:00:00+09:00'
    assert record['rollback_record']['evidence']['applied_forward_races'] >= 30
    assert record['evidence_at_adoption']['net_diff_ci95_yen_per_race'] == [28, 940]
    prereg = json.loads((ROOT / record['prereg']).read_text())
    assert 'W_PLUS_STATIC2_SAME_BUDGET' in prereg['arms']
    ledger = json.loads((ROOT / 'profiles/KM_JRA_AUTO_ADOPTION_LEDGER.json').read_text())
    entry = [e for e in ledger['entries'] if e['adoption_id'] == 'ADOPT-20261207-WWIDTH-01'][0]
    assert entry['kind'] == 'ROLE_FORMATION_W_WIDTH' and entry['status'] == 'ROLLED_BACK'
    assert entry['rolled_back']['effective_from_race_date'] == '20261227'
    assert entry['adoption_record'] == W.RECORD_PATH and entry['rule']['monitor_races'] == 30


def test_not_in_force_before_the_effective_date_and_never_carries_a_forged_record():
    selected, *_ = single_head()  # prediction_cutoff 2026-10-11, before 2026-12-08
    forged = {**deepcopy(selected), 'w_width_adoption': {'status': 'APPLIED'}}
    out = W.apply(forged, root=ROOT)
    assert 'w_width_adoption' not in out
    assert out['role_registry'] == selected['role_registry']


def test_single_head_is_widened_to_static2_at_the_same_ticket_count(adopted_from_october):
    selected, q, s, a = single_head()
    base_mec = build_mec_plan(selected)
    out = W.apply(selected, root=ROOT)
    rec = out['w_width_adoption']
    assert rec['status'] == 'APPLIED' and rec['added_head'] == '2' and rec['added_head_static_rank'] == 2
    assert W._live(out, 'W') == ['1', '2'] and out['purchased_heads'] == ['1', '2']
    row = [x for x in out['role_registry'] if x['column'] == 'W' and x['runner_id'] == '2'][0]
    assert row['status'] == 'PROTECTED' and row['review_mode'] == 'REVIEW' and row['reason'] == W.REASON
    assert {(p['head'], p['second']) for p in out['pair_dispositions'] if p['reason'] == W.MIRROR_REASON} == \
        {('2', x) for x in W._live(selected, 'P2') if x != '2'}
    # The registered AKI selection record itself is untouched.
    assert out['aki_column_selection'] == selected['aki_column_selection']
    mec = build_mec_plan(out, None, strict_head_closure=True, min_stake=100)
    # The binding verifier recomputes AKI and the widening independently.
    verify_aki_ticket_binding(out, mec, source=s, current_authority=a, root=ROOT)
    plan, final_rec = W.same_budget_plan(out, mec)
    assert rec['baseline_ticket_count'] == base_mec['ticket_count'] == plan['ticket_count']
    assert mec['ticket_count'] > plan['ticket_count']
    assert plan['minimum_required_capital'] <= base_mec['minimum_required_capital']
    assert all(t in mec['tickets'] for t in plan['tickets'])
    # CORE first, then MEC order (replay rule). Whether the new head's tickets survive the cut depends
    # on their tier: in the forward 41 applied races they did in 15 (the others keep the old tickets).
    assert plan['tickets'] == W.cap_tickets(mec['tickets'], base_mec['ticket_count'])
    assert final_rec['baseline_tickets'] == base_mec['tickets']   # old method kept as a shadow record
    assert final_rec['dropped_ticket_count'] == mec['ticket_count'] - plan['ticket_count']
    capital = resolve_capital_policy(out, plan)
    assert capital['required_capital'] == plan['minimum_required_capital']


def test_tampering_is_rejected(adopted_from_october):
    selected, q, s, a = single_head()
    out = W.apply(selected, root=ROOT)
    mec = build_mec_plan(out)
    bad = deepcopy(out)
    bad['w_width_adoption']['ticket_cap'] += 5
    with pytest.raises(AKICapitalError, match='w_width_adoption'):
        verify_aki_ticket_binding(bad, mec, source=s, current_authority=a, root=ROOT)
    with pytest.raises(W.WWidthAdoptionError):
        W.same_budget_plan(bad, mec)
    plain = deepcopy(selected)  # widened MEC tickets without the adopted roles
    with pytest.raises(AKICapitalError):
        verify_aki_ticket_binding(plain, mec, source=s, current_authority=a, root=ROOT)


def test_multi_head_races_keep_the_old_method(adopted_from_october):
    q, s, a = fixture('chaotic')
    selected = apply_authorized_v21(q, s, a, root=ROOT)
    assert len(W._live(selected, 'W')) > 1
    out = W.apply(selected, root=ROOT)
    assert out['w_width_adoption']['status'] == 'NOT_APPLICABLE_W_NOT_SINGLE_HEAD'
    assert out['role_registry'] == selected['role_registry']
    mec = build_mec_plan(out)
    plan, rec = W.same_budget_plan(out, mec)
    assert plan is mec and rec['status'] == 'NOT_APPLICABLE_W_NOT_SINGLE_HEAD'


def test_cap_order_is_core_first_then_mec_order():
    t = [{'mec_tier': 'PROTECTION', 'k': 0}, {'mec_tier': 'CORE', 'k': 1}, {'mec_tier': 'TAIL', 'k': 2},
         {'mec_tier': 'CORE', 'k': 3}]
    assert [x['k'] for x in W.cap_tickets(t, 3)] == [0, 1, 3]
    assert W.cap_tickets(t, 9) == t


def test_production_rule_reproduces_the_preregistered_forward_arm_tickets():
    """Same tickets as the replay's frozen W_PLUS_STATIC2_SAME_BUDGET arm on every forward race."""
    compared = applied = 0
    for path in sorted(glob.glob(str(ROOT / 'runtime/jra_role_candidate_forward/*/pre_result.json'))):
        pre = json.loads(Path(path).read_text())
        if 'W_PLUS_STATIC2_SAME_BUDGET' not in pre['arms']:
            continue  # races frozen before the 11/23 pre-registration
        fp = ROOT / 'runtime/final_artifacts' / (pre['race_id'] + '.json')
        if not fp.exists():
            continue
        final = json.loads(fp.read_text())
        if not (final.get('final_ticket') or {}).get('tickets'):
            continue
        arm = pre['arms']['W_PLUS_STATIC2_SAME_BUDGET']
        widened, details = W._widen_roles(deepcopy(final))
        if widened is None:
            mine = None
        else:
            try:
                base = build_mec_plan(final)
                mine = W.cap_tickets(build_mec_plan(widened)['tickets'], base['ticket_count'])
                assert base['ticket_count'] == len(final['final_ticket']['tickets'])
            except ValueError:
                mine = None
        theirs = arm.get('tickets') if isinstance(arm, dict) else None
        assert mine == theirs, pre['race_id']
        compared += 1
        applied += mine is not None
    assert compared >= 75 and applied >= 40


def test_monitor_compares_adopted_with_the_old_method_shadow(tmp_path, monkeypatch):
    import jra_auto_adoption_monitor as M
    import jra_production_postresult as P

    def fake_settle(final, official):
        tickets = final['final_ticket']['tickets']
        win = [int(x) for x in official['finish_order'][:2]]
        return {'total_investment': sum(t['stake'] for t in tickets),
                'total_payout': sum(500 for t in tickets if t['selection'][:2] == win)}
    monkeypatch.setattr(P, 'settle_final', fake_settle)
    (tmp_path / 'profiles').mkdir()
    (tmp_path / M.LEDGER).write_text(json.dumps({'entries': [{
        'adoption_id': 'W1', 'kind': M.W_WIDTH_KIND, 'status': 'ACTIVE', 'effective_from_race_date': '20261208'}]}))
    (tmp_path / 'runtime/final_artifacts').mkdir(parents=True)
    (tmp_path / 'runtime/results').mkdir(parents=True)
    def race(rid, adopted_hits):
        tk = lambda a, b: {'bet_type': 'EXACTA', 'selection': [a, b], 'stake': 100, 'mec_tier': 'CORE'}
        adopted = [tk(2, 1)] if adopted_hits else [tk(3, 1)]
        final = {'race_id': rid, 'final_ticket': {'tickets': adopted, 'total_investment': 100},
                 'final_prediction_package': {'w_width_adoption': {
                     'status': 'APPLIED', 'baseline_tickets': [tk(1, 2)], 'baseline_required_capital': 100}}}
        (tmp_path / f'runtime/final_artifacts/{rid}.json').write_text(json.dumps(final))
        (tmp_path / f'runtime/results/{rid}.json').write_text(json.dumps(
            {'official_result': {'finish_order': ['1', '2', '3']}}))
    race('KM-JRA-TKY-20261206-R01', False)  # before the effective date: ignored
    for i in range(1, 11):
        race(f'KM-JRA-NKY-20261212-R{i:02d}', False)
    r = M.evaluate(tmp_path)['entries'][0]
    assert r['races'] == 10 and r['verdict'] == 'MONITORING'
    for v in ('HSN', 'CHK'):
        for i in range(1, 13):
            race(f'KM-JRA-{v}-20261213-R{i:02d}', False)
    r = M.evaluate(tmp_path)['entries'][0]
    # The old method (shadow) wins 1-2 in every race; the adopted tickets never do.
    assert r['races'] == 34 and r['verdict'] == 'ROLLBACK_DUE' and r['ci95'][1] < 0
    assert r['shadow_net_yen'] > r['adopted_net_yen']


def test_live_mec_with_krs_utility_shadow_is_accepted(adopted_from_october):
    # The Formal Runner builds MEC with the KRS utility (non-capitalized shadow field only). 2026-12-13 CHK R08.
    selected, q, s, a = single_head()
    out = W.apply(selected, root=ROOT)
    util = {"actionable_role_proposals": [{"runner_id": "3", "column": "W"}],
            "actionable_ordered_pair_proposals": [], "actionable_pair_third_proposals": []}
    mec = build_mec_plan(out, util, strict_head_closure=True, min_stake=100)
    assert mec['sha256'] != out['w_width_adoption']['widened_mec_sha256']   # the shadow changes the hash only
    plan, rec = W.same_budget_plan(out, mec)
    assert plan['tickets'] == W.cap_tickets(mec['tickets'], rec['ticket_cap'])
    bad = deepcopy(mec)
    bad['tickets'] = bad['tickets'][:-1]
    with pytest.raises(W.WWidthAdoptionError, match='W_WIDTH_WIDENED_MEC_MISMATCH'):
        W.same_budget_plan(out, bad)


def test_rollback_window_keeps_past_races_and_stops_from_20261227():
    """戻した後も、12/27 より前の締切のレースは採用版のまま検証でき、12/27 以降は旧方式（W幅 v0）になる。"""
    record = json.loads((ROOT / W.RECORD_PATH).read_text())
    selected, *_ = single_head()
    from unittest import mock
    with mock.patch.object(W, 'load_record', lambda root: deepcopy(record)):
        before = {**deepcopy(selected), 'prediction_cutoff': '2026-12-26T15:55:00+09:00'}
        after = {**deepcopy(selected), 'prediction_cutoff': '2026-12-27T15:35:00+09:00'}
        assert W.in_force(before, ROOT) is True
        assert W.in_force(after, ROOT) is False
