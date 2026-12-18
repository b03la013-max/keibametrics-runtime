import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import registry  # noqa: E402


def _proof(day, cfg):
    """発走前の証跡（STRICT、Owner 2026-12-18）：凍結時刻と設定の指紋。"""
    import challengers
    return {'frozen_at': f'{day}T13:50:00+09:00', 'config_sha': challengers.config_sha(cfg)}


def _write(root, day, n, better, meeting=None, band=None):
    d = root / day / 'review'
    d.mkdir(parents=True)
    if meeting:                                    # 開催期間（Owner 2026-12-07 決定8、楽天の開催コード）
        (root / day / 'queue.json').write_text(json.dumps({'meeting': meeting, 'races': {}}))
    for i in range(n):
        base = {'winner_win_rank': 3, 'top3_in_place5': 2, 'honmei_top3': False, 'trio_hit': False, 'exact_hit': False,
                'stake': 2800, 'return': 1000 if i % 3 == 0 else 0, **_proof(day, {})}
        cand = dict(base, winner_win_rank=1 if better else 3, **_proof(day, {'patch': {'MARKET_W': 0.3}}))
        (d / f'R{i:03d}.review.json').write_text(json.dumps({'post': f'{day}T14:00:00+09:00', 'shadow': {'BASE': base, better: cand} if better else {'BASE': base},
                                                             'moisture_band': band}))


def test_step_promotes_clear_winner_and_registers_guard(tmp_path):
    # 2開催期間・水分帯2つ（Owner 2026-12-07 決定8）。1開催・1水分帯だけの同じ成績は昇格しない（test_banei_v4_owner_20261207）
    _write(tmp_path, '2026-11-22', 60, 'MKT30', meeting='2026112203041702', band='MID')
    _write(tmp_path, '2026-12-05', 60, 'MKT30', meeting='2026120503041802', band='WET')
    ev = registry.step(tmp_path)
    reg = registry.load(tmp_path)
    assert ('PROMOTED' in [e[0] for e in ev]) and reg['production']['id'] == 'MKT30'
    assert reg['production']['config'] == {'patch': {'MARKET_W': 0.3}} and 'PREV' in reg['candidates']
    assert '+MKT30@' in reg['production']['version'] and (tmp_path / 'improvement_status.md').exists()


def test_step_does_not_promote_below_min_races_and_adds_neighbors(tmp_path):
    _write(tmp_path, '2026-11-22', 40, 'MKT30')
    ev = registry.step(tmp_path)
    reg = registry.load(tmp_path)
    assert reg['production']['id'] == 'BASE' and 'PROMOTED' not in [e[0] for e in ev]
    # 自動の近傍候補は MAX_ACTIVE まで。毎晩の反省が積む候補（candidates_queue.json）はその上に乗る（多重比較の補正に含まれる）
    n_queue = len(json.loads(registry.QUEUE.read_text())['candidates'])
    assert sum(1 for v in reg['candidates'].values() if v['status'] == 'SHADOW') <= registry.MAX_ACTIVE + n_queue


def test_compare_needs_significance():
    revs = [{'day': '2026-11-22', 'shadow': {'BASE': {'winner_win_rank': 2, 'top3_in_place5': 2, 'stake': 100, 'return': 0},
                                             'X': {'winner_win_rank': 1 if i % 2 else 3, 'top3_in_place5': 2, 'stake': 100, 'return': 0}}}
            for i in range(200)]
    t = registry.compare(revs, 'X', '2026-11-21', 5)
    assert t['n'] == 200 and not t['promote']                   # same mean, noise only


def test_add_rejects_duplicate_config():
    reg = registry.load('/nonexistent-dir-for-test')
    assert not registry.add(reg, 'DUP', 'x', {'patch': {'MARKET_W': 0.3}}, 'test')
    assert registry.add(reg, 'NEW', 'x', {'patch': {'MARKET_W': 0.45}}, 'test')


def test_kcp_ablation_candidate_only_after_min_races():
    import copy as _c
    revs = [{'component_auc': {'wda': {'top3': 0.45, 'win': 0.5}, 'bta': {'top3': 0.7, 'win': 0.7}}}]
    assert registry.kcp_candidates(revs * (registry.KCP['min_races'] - 1), {}) == {}
    got = registry.kcp_candidates(revs * registry.KCP['min_races'], {})
    assert set(got) == {'KCP_ABLATE_wda'}
    cfg = got['KCP_ABLATE_wda'][1]['patch']['COMP_W']
    assert cfg['wda'] == 0.0 and all(v == 1.0 for k, v in cfg.items() if k != 'wda')


def test_comp_w_production_is_identity():
    import engine
    assert set(engine.COMP_W.values()) == {1.0}


def test_formula_ledger_covers_tpi_components_and_is_stable():
    import formula_ledger, engine
    a, b = formula_ledger.build(), formula_ledger.build()
    assert a['formula_sha'] == b['formula_sha'] and len(a['formula_sha']) == 64
    assert {'bsi', 'bta', 'mpa', 'brs', 'wda', 'jbr', 'adf', 'bwl', 'cci', 'cpu', 'tpi'} <= set(a['components'])
    assert a['constants']['engine.COMP_W'] == engine.COMP_W


def test_kiep_health_and_redundancy():
    import review
    rows = [{'no': i, 'tpi': 20 - i, 'bta': 20 - i, 'wda': (i % 2) * 1.0, 'pop': i} for i in range(1, 10)]
    h = review.component_health(rows, [1, 2, 3])
    assert h['tpi']['high'][0] == 3 and h['tpi']['low'][0] == 0
    c = review.component_corr(rows)
    assert c['bta~pop'] == 1.0                                     # 人気は小さいほど良いので向きをそろえる
    s = review.kiep_summary([{'component_health': h, 'component_corr': c, 'feeds_present': ['kintaro']}] * 5)
    assert s['components']['tpi']['monotonic'] is True and 'bta~pop' in s['redundant_pairs']
    assert s['feed_rate'] == {'kintaro': 1.0}


def test_intel_structure_risk_drift():
    import intel
    rows = lambda g: [{'win_score': v} for v in g]
    assert intel.race_structure(rows([20, 10, 9, 8])) == 'ONE'
    assert intel.race_structure(rows([20, 19, 10, 9])) == 'TWO'
    assert intel.race_structure(rows([20, 19, 18, 10])) == 'THREE'
    assert intel.race_structure(rows([20, 19, 18, 17])) == 'MIXED'
    assert intel.race_structure(rows([20, 19])) is None
    revs = [{'day': f'2026-11-2{d}', 'key': f'{k:02d}', 'stake': 3000, 'return': (9000 if k == 1 else 0)}
            for d in range(1, 5) for k in range(1, 4)]
    r = intel.risk_summary(revs)
    assert r['races'] == 12 and r['net'] == 4 * 9000 - 12 * 3000 and r['longest_losing_streak'] == 2
    assert r['hit_but_loss'] == 0 and 'var' in r and 0 <= r['ruin_rate'] <= 1
    assert intel.risk_summary(revs) == r                                 # 乱数の種を固定（毎晩同じ入力なら同じ結果）
    assert intel.drift_summary(revs)['status'] == 'WAITING'


def test_governance_pre_race_post_result_summary():
    import governance
    rows = [{'no': 1, 'pop': 1, 'role_w': False, 'role_p2': True, 'win_score': 10.0, 'jockey': 'A', 'bta_evidence': 'STABLE', 'nar_starts': 5},
            {'no': 2, 'pop': 2, 'role_w': True, 'win_score': 9.5, 'jockey': None, 'bta_evidence': 'STABLE', 'nar_starts': 5},
            {'no': 3, 'pop': 3, 'role_w': True, 'win_score': 5.0, 'jockey': 'C', 'bta_evidence': 'STABLE', 'nar_starts': 5},
            {'no': 4, 'pop': 4, 'win_score': 1.0, 'jockey': 'D', 'bta_evidence': 'STABLE', 'nar_starts': 5}]
    rec = {'evaluation': {'rows': rows, 'honmei': 2}, 'tickets': {'exact': [[2, 3, 1]], 'trio': [[1, 2, 3]], 'universe': {'exact': 20}},
           'feeds_present': ['kintaro', 'sbo', 'keibabook'], 'moisture': 2.0}
    g = governance.pre_race(rec)
    ids = {c['id'] for c in g['challenges']}
    assert {'E3_JOCKEY_MISSING', 'P1_FAVORITE_OUT_OF_W', 'P2_LOW_DISCRIMINATION', 'C2_HEAVY_COMPRESSION'} <= ids \
        and g['production_changed'] is False
    assert not ids & set(governance.RETIRED)            # 2026-12-14 RED-5 で不採用にした規則は新しい版では出さない
    assert all(c['purple'] in ('ADOPT-BEFORE-FREEZE', 'REJECT-WITH-REASON', 'SHADOW', 'EXISTING-RULE-ABSORBED', 'REGRESSION-ONLY', 'NO-CHANGE')
               for c in g['challenges'])
    pr = governance.post_result(g, {'ffl': 'ROLE', 'cause': 'C2'})
    assert pr['failed'] and any(c['confirmed'] for c in pr['checked'] if c['id'] == 'P1_FAVORITE_OUT_OF_W')
    s = governance.summary([{'governance': pr}, {'governance': governance.post_result({'challenges': []}, {'ffl': 'NONE', 'cause': 'C0'})}])
    assert s['races_with_challenge'] == 1 and s['races_without_challenge'] == 1
    assert s['challenges']['P1_FAVORITE_OUT_OF_W']['base_rate'] == 0.5


def test_strict_forward_counts_only_prerace_and_same_config():
    import challengers
    cand = {'config': {'tpatch': {'SINGLE_MODE': 'A'}}, 'registered': '2026-11-29T20:27+09:00'}
    sha = challengers.config_sha(cand['config'])
    early = {'post': '2026-11-29T14:00:00+09:00'}
    late = {'post': '2026-11-29T20:45:00+09:00'}
    # 指紋が無い古い記録：登録より前に発走したレースは数えない
    assert not registry.counts_forward(early, {'frozen_at': '2026-11-29T13:30:00+09:00'}, sha, cand['registered'])
    assert registry.counts_forward(late, {'frozen_at': '2026-11-29T20:10:00+09:00'}, sha, cand['registered'])
    # 指紋がある記録：同じ設定なら登録時刻に関係なく数える、違う設定は数えない
    assert registry.counts_forward(early, {'frozen_at': '2026-11-29T13:30:00+09:00', 'config_sha': sha}, sha, cand['registered'])
    assert not registry.counts_forward(early, {'frozen_at': '2026-11-29T13:30:00+09:00', 'config_sha': 'x'}, sha, cand['registered'])
    # 発走後に凍結した券は数えない
    assert not registry.counts_forward(late, {'frozen_at': '2026-11-29T20:50:00+09:00', 'config_sha': sha}, sha, None)


def test_kcp_full_ablation_also_removes_direct_win_score_path():
    import engine
    assert registry.KCP_DIRECT_SCORE['brs'] == 'win_brs' and 'win_brs' in engine.SCORE
    import json
    q = json.loads(registry.QUEUE.read_text())['candidates']['KCP_ABLATE_brs_FULL']['config']['patch']
    assert q['COMP_W']['brs'] == 0.0 and q['SCORE']['win_brs'] == 0.0
    assert all(q['COMP_W'][k] == v for k, v in engine.COMP_W.items() if k != 'brs')
    assert all(q['SCORE'][k] == v for k, v in engine.SCORE.items() if k != 'win_brs')


def test_bta_full_ablation_candidate_20261206():
    """12/06 反省会：12月の環境変化（KAP CONCEPT:bta）を確かめる BTA の完全除外。本番の値は不変、他の重みは本番と同じ。"""
    import engine
    import json
    q = json.loads(registry.QUEUE.read_text())['candidates']['KCP_ABLATE_bta_FULL']['config']
    assert set(q) == {'patch'}
    p = q['patch']
    assert p['COMP_W']['bta'] == 0.0 and p['SCORE']['win_bta'] == 0.0
    assert all(p['COMP_W'][k] == v for k, v in engine.COMP_W.items() if k != 'bta')
    assert all(p['SCORE'][k] == v for k, v in engine.SCORE.items() if k != 'win_bta')
    assert engine.COMP_W['bta'] == 1.0 and engine.SCORE['win_bta'] == 0.5          # 本番は不変
    # registry.KCP の自動登録と同じ名前・同じ設定（自動でも登録されたら重複にならない）
    assert registry.KCP_DIRECT_SCORE['bta'] == 'win_bta'


def _x(d, i):
    day = f'2026-12-{16 + d:02d}'
    return {'day': day, 'post': f'{day}T{13 + i // 4:02d}:{(i % 4) * 10:02d}:00+09:00',
            'meeting': '0418' if d % 2 else '0419', 'moisture_band': 'WET' if i % 2 else 'MID'}


def test_money_guard_lets_prev_roll_back_on_money_not_rank():
    def row(ret, rank=3):
        return {'return': ret, 'stake': 3000, 'winner_win_rank': rank, 'top3_in_place5': 0.6}
    # 登録後の6開催日・各20R：PREV は勝ち馬の順位では劣る（+0.5）が、毎日払戻で上回る
    P3 = [(row(2000 if i % 3 else 0, 3), row(2600 if i % 3 else 0, 3.5), _x(d, i)) for d in range(6) for i in range(20)]
    mg = registry.money_guard(P3)
    assert mg['ok'] and mg['days'] == 6 and mg['lower'] > 0 and mg['races_after_registration'] == 120
    assert mg['decision_basis'] == 'after_registration_only' and mg['strength'] > 0
    # 日によって勝ち負けが入れ替わるなら戻さない
    P3b = [(row(2000), row(2600 if (int(x['day'][-2:]) % 2) else 1400), x) for _, _, x in P3]
    assert not registry.money_guard(P3b)['ok']
    assert registry.ROLLBACK_MONEY['min_races'] == 100


def test_money_guard_decides_on_after_registration_races_only():
    """司令部3 2026-12-16 P0-3：安全弁を作るときに見えていた登録前の比較では戻さない（参考として all_period に残す）。"""
    def row(ret):
        return {'return': ret, 'stake': 3000, 'winner_win_rank': 3, 'top3_in_place5': 0.6}
    before = [(row(2000), row(2600), {'day': f'2026-12-{1 + d:02d}', 'post': f'2026-12-{1 + d:02d}T14:00:00+09:00',
                                       'meeting': '0418' if d % 2 else '0419', 'moisture_band': 'WET' if d % 3 else 'MID'})
              for d in range(10) for _ in range(12)]
    mg = registry.money_guard(before)
    assert not mg['ok'] and mg['races_after_registration'] == 0 and mg['all_period']['sum_net_diff'] == 72000
    after = [(row(2000), row(2600), _x(d, i)) for d in range(3) for i in range(20)]       # 登録後 60R：100R に足りない
    mg2 = registry.money_guard(before + after)
    assert not mg2['ok'] and mg2['checks']['races'] is False and mg2['checks']['primary'] is True


def test_money_guard_equal_stake_and_top_race():
    """同額換算の差と最高1本を除いた差を併記する（記録のみ）。"""
    b = {'return': 3000, 'stake': 3000, 'winner_win_rank': 3, 'top3_in_place5': 0.6}
    c = {'return': 4000, 'stake': 6000, 'winner_win_rank': 3, 'top3_in_place5': 0.6}   # 点数を倍にして払戻も増えたが資金効率は悪い
    P3 = [(b, c, _x(d, i)) for d in range(2) for i in range(5)]
    mg = registry.money_guard(P3)
    assert mg['sum_net_diff'] == -10 * 2000 and mg['sum_equal_stake_diff'] == -10 * 1000
    big = dict(c, **{'return': 90000})
    mg2 = registry.money_guard(P3[:-1] + [(b, big, P3[-1][2])])
    assert mg2['sum_net_diff'] > 0 and mg2['net_diff_ex_top_race'] < 0                # 1本の高配当に頼った差


def test_money_guard_uses_net_not_gross_return():
    # ChatGPT 司令部 2026-12-14 の合成反例：候補の払戻は多いが、投資がそれ以上に多く純収支は悪い → 戻さない
    P3 = []
    for d in range(10):
        for i in range(10):
            b = {'return': 2000, 'stake': 2000, 'winner_win_rank': 3, 'top3_in_place5': 0.6}
            c = {'return': 2900, 'stake': 3000, 'winner_win_rank': 3, 'top3_in_place5': 0.6}
            P3.append((b, c, _x(d % 6, i)))
    mg = registry.money_guard(P3)
    assert not mg['ok'] and mg['sum_net_diff'] < 0 and mg['sum_equal_stake_diff'] < 0
