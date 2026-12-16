"""(n) 昇格制度の反証：繰り返し判定の偽陽性シミュレーション（seqtest_sim）と、開催日ブロックの判定の逐次補正（registry.SEQUENTIAL）。"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import registry  # noqa: E402
import seqtest_sim as S  # noqa: E402


def test_looks_cover_100_to_300_races_once_per_day():
    L = S.looks()
    assert L[0] >= registry.PROMOTE['min_races'] and L[0] - S.RACES_PER_DAY < registry.PROMOTE['min_races']
    assert L[-1] >= registry.RETIRE_AT and all(b - a == S.RACES_PER_DAY for a, b in zip(L, L[1:]))


def test_null_stream_has_zero_true_difference():
    s = S.gen_stream(np.random.default_rng(0), 400, stake_c=2400)
    net = (s['rc'] - s['sc']) - (s['rb'] - s['sb'])
    assert abs(net.mean()) < 0.1 * net.std()          # 期待値0（4,800R の平均が標準偏差の1割以内）
    assert s['d_rank'].sum() == 0 and s['d_t3'].sum() == 0


def test_numpy_judge_agrees_with_registry_functions():
    """シミュレーションの判定が registry の money_guard・objective_eval と同じ合否になる（強い効果・差なしの両方）。"""
    rng = np.random.default_rng(5)
    for eff, want in ((0, False), (3000, True)):
        s = S.gen_stream(rng, 20, money_effect=eff, share=0.9)
        P = S.to_p3(s, 240)
        mg = registry.money_guard(P)
        ok, _, lower = S.judge(np.random.default_rng(1), s, 240, 'MONEY_GUARD', 1, seq={})
        mg_ok = mg['checks']['primary'] and mg['checks']['pfs_ex_top1'] and mg['checks']['spread']
        assert ok == mg_ok == want
        assert np.sign(lower) == np.sign(mg['lower'])
        oe = registry.objective_eval(P, 'TICKET', 1)
        ok2, _, _ = S.judge(np.random.default_rng(1), s, 240, 'TICKET', 1, seq={})
        assert ok2 == oe['promote_class'] == want


def test_sequential_rule_is_stricter_only():
    seq = registry.SEQUENTIAL
    assert seq['looks_div'] >= 1 and seq['ex_top'] and seq['equal_stake']
    assert set(seq['applies_to']) == {'TICKET', 'MONEY_GUARD'}
    assert seq['registered_at'] > registry.OBJECTIVE_CLASS['registered_at']
    assert seq['registered_at'] > registry.ROLLBACK_MONEY['registered_at']


def _p3(n_days=20, eff=0.0, stake_c=3000, seed=3, share=0.6):
    s = S.gen_stream(np.random.default_rng(seed), n_days, money_effect=eff, stake_c=stake_c, share=share)
    return S.to_p3(s, n_days * S.RACES_PER_DAY, start='2026-12-19')


def test_money_guard_requires_equal_stake_and_ex_top_after_sequential_registration():
    """候補の投資を減らして平時の節約で勝つ（同額換算では負ける）形は、補正の後は安全弁を通らない。"""
    P = _p3(eff=0.0, stake_c=1500, share=1.0)        # 同じ券を半分の点数：払戻は k 倍、純収支の期待値は本番と同じ
    mg = registry.money_guard(P)
    assert mg['sequential']['applied'] is True
    assert mg['checks']['equal_stake'] is False or mg['checks']['primary'] is False
    assert mg['ok'] is False


def test_sequential_not_applied_to_races_before_its_registration():
    P = _p3()
    early = [(b, c, dict(x, post='2026-12-15T13:00:00+09:00', day='2026-12-15')) for b, c, x in P]
    sq = registry._sequential_info(early)
    assert sq['applied'] is False and sq['races_after'] == 0


def test_strong_true_improvement_still_passes_with_sequential_rule():
    P = _p3(n_days=25, eff=4000, share=0.9)
    mg = registry.money_guard(P)
    assert mg['sequential']['applied'] and mg['ok'] is True
    oe = registry.objective_eval(P, 'TICKET', 1)
    assert oe['promote_class'] is True and oe['sequential']['applied']


def test_false_pass_rate_runs_small():
    r = S.false_pass_rate('PLACE', n_sims=3, seed=1)
    assert 0 <= r['any_look'] <= 1 and r['looks'] == len(S.looks())
