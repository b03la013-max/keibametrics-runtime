"""2026-12-12 帯広反省会 P0：MKT50 昇格の直後、影の候補の設定が本番の変更（MARKET_W=0.5）を含まずに当てられていた。
候補の config は本番からの差分として重ね、同じ本番のもとで候補の狙いだけを比べる。"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import challengers  # noqa: E402
import registry  # noqa: E402

PROD = {'patch': {'MARKET_W': 0.5}}


def test_candidate_is_layered_on_production():
    c = {'config': {'patch': {'COMP_W': {'bta': 0.0}}}}
    eff = challengers.effective_config(c, PROD)
    assert eff == {'patch': {'MARKET_W': 0.5, 'COMP_W': {'bta': 0.0}}}
    assert c['config'] == {'patch': {'COMP_W': {'bta': 0.0}}}           # 登録した差分は書き換えない


def test_candidate_overrides_same_key_and_tpatch_kept():
    assert challengers.effective_config({'config': {'patch': {'MARKET_W': 0.3}}}, PROD) == {'patch': {'MARKET_W': 0.3}}
    eff = challengers.effective_config({'config': {'tpatch': {'SINGLE_MODE': 'A'}}}, PROD)
    assert eff == {'patch': {'MARKET_W': 0.5}, 'tpatch': {'SINGLE_MODE': 'A'}}
    assert challengers.effective_config({'config': {'nopos': True}}, PROD) == {'patch': {'MARKET_W': 0.5}, 'nopos': True}


def test_prev_guard_stays_absolute_and_empty_production_unchanged():
    assert challengers.effective_config({'config': {}, 'guard_of': 'MKT50'}, PROD) == {}
    c = {'config': {'patch': {'SBO_SHARE': 0.0}}}
    assert challengers.effective_config(c, {}) == c['config']           # 本番が {} の間は過去の指紋も変わらない
    assert challengers.config_sha(challengers.effective_config(c, {})) == challengers.config_sha(c['config'])


def test_run_all_uses_layered_config(monkeypatch):
    seen = {}

    def fake_eval(rc):
        import engine
        seen[len(seen)] = (engine.MARKET_W, engine.COMP_W.get('bta'))
        return {'rows': []}
    monkeypatch.setattr(challengers.engine, 'evaluate', fake_eval)
    monkeypatch.setattr(challengers.tickets, 'compile_race', lambda ev: {})
    monkeypatch.setattr(challengers, '_summary', lambda ev, tk: {})
    cands = {'BASE': {'config': {}}, 'ABL': {'config': {'patch': {'COMP_W': dict(challengers.engine.COMP_W, bta=0.0)}}},
             'PREV': {'config': {}, 'guard_of': 'MKT50'}}
    out = challengers.run_all({'horses': []}, lambda: [], cands, PROD)
    assert seen[0] == (0.5, challengers.engine.COMP_W['bta'])           # BASE＝本番
    assert seen[1] == (0.5, 0.0)                                         # 候補＝本番＋差分（同じ本番のもとで比べる）
    assert seen[2][0] == 0.0                                             # PREV＝昇格前の本番
    assert out['ABL']['config_sha'] == challengers.config_sha(
        {'patch': {'MARKET_W': 0.5, 'COMP_W': dict(challengers.engine.COMP_W, bta=0.0)}})


def _write(root, day, n, cid, meeting, band):
    d = root / day / 'review'
    d.mkdir(parents=True)
    (root / day / 'queue.json').write_text(json.dumps({'meeting': meeting, 'races': {}}))
    for i in range(n):
        base = {'winner_win_rank': 3, 'top3_in_place5': 2, 'honmei_top3': False, 'trio_hit': False, 'exact_hit': False,
                'stake': 2800, 'return': 1000 if i % 3 == 0 else 0, 'frozen_at': f'{day}T13:50:00+09:00',
                'config_sha': challengers.config_sha(PROD)}                      # 発走前の証跡（STRICT、Owner 2026-12-18）
        cand = dict(base, winner_win_rank=1, config_sha=challengers.config_sha(
            challengers.effective_config({'config': {'patch': {'PICKS_W': 1.5}}}, PROD)))
        (d / f'R{i:03d}.review.json').write_text(json.dumps({'post': f'{day}T14:00:00+09:00', 'shadow': {'BASE': base, cid: cand},
                                                             'moisture_band': band}))


def test_promotion_keeps_production_change(tmp_path):
    reg = registry.load(tmp_path)
    reg['production'] = dict(reg['production'], id='MKT50', config=PROD, version='KM-BAN-v4.0-static-r1+MKT50@20261212',
                             since='2026-12-13')
    for v in reg['candidates'].values():
        if v['status'] == 'SHADOW':
            v['status'] = 'RETIRED'
    reg['candidates']['ABL'] = {'what': 't', 'config': {'patch': {'PICKS_W': 1.5}}, 'status': 'SHADOW',
                                'registered': '2026-12-12T20:13+09:00'}
    registry.save(tmp_path, reg)
    _write(tmp_path, '2026-12-13', 60, 'ABL', '2026121303041901', 'MID')
    _write(tmp_path, '2026-12-20', 60, 'ABL', '2026122003042001', 'WET')
    ev = registry.step(tmp_path)
    reg = registry.load(tmp_path)
    assert ('PROMOTED', 'ABL') in [(e[0], e[1]) for e in ev]
    assert reg['production']['config'] == {'patch': {'MARKET_W': 0.5, 'PICKS_W': 1.5}}   # 昇格しても MKT50 が消えない
    assert reg['candidates']['PREV']['config'] == PROD                    # 戻し先は昇格前の本番そのもの
