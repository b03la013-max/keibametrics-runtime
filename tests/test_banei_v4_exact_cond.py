"""2026-12-27 開催の無い日の作業 (i)：条件付き着順の三連単・馬単（exact_cond_study.py、tickets.EXACT_COND）。
本番は tickets.EXACT_COND＝None。影の形は圧縮の後に三連単の組だけを同じ点数で選び直し、三連複・点数・閉包は本番のまま
（同じ30点の比較）。結果既知の参考値で回収が本番より下がったので候補には登録しない（記録のみ）。"""
import json
import os
import sys
from itertools import permutations

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import challengers  # noqa: E402
import engine  # noqa: E402
import exact_cond_study  # noqa: E402
import registry  # noqa: E402
import tickets  # noqa: E402
from test_banei_v4_engine import _race  # noqa: E402
from test_banei_v4_offday_20261202 import _write_day  # noqa: E402

PROD = {'patch': {'MARKET_W': 0.5}}
CFG = exact_cond_study.shared_config()


def _ev_with_odds():
    ev = engine.evaluate(_race())
    for i, r in enumerate(sorted(ev['rows'], key=lambda r: r['no'])):
        r['odds'] = r.get('odds') or float(2 + 3 * i)
    return ev


def test_production_is_none_and_not_queued():
    assert tickets.EXACT_COND is None
    q = json.loads(registry.QUEUE.read_text())['candidates']
    assert 'EXACT_COND' not in q                       # 参考値で回収が下がった（登録しない）


def test_shared_config_is_benter_with_stage_discount():
    assert CFG['s1'] == [0.2, 0.69]
    assert CFG['s2'] == [round(0.2 * 0.85, 4), round(0.69 * 0.85, 4)]
    assert CFG['s3'] == [round(0.2 * 0.65, 4), round(0.69 * 0.65, 4)]


def test_scores_need_all_odds():
    rows = [{'no': 1, 'win_score': 3.0, 'odds': 2.0}, {'no': 2, 'win_score': 1.0, 'odds': None},
            {'no': 3, 'win_score': 0.0, 'odds': 9.0}]
    tickets.EXACT_COND = CFG
    try:
        assert tickets.exact_cond_scores(rows, [(1, 2, 3)]) is None
        rows[1]['odds'] = 4.0
        sc = tickets.exact_cond_scores(rows, list(permutations((1, 2, 3))))
    finally:
        tickets.EXACT_COND = None
    assert abs(sum(np.exp(v) for v in sc.values()) - 1) < 1e-9          # 3頭の全順列で和が1（並びにだけ使う）
    assert max(sc, key=sc.get) == (1, 2, 3)


def test_study_scores_match_tickets():
    X = np.array([[1.0, -0.5], [0.0, -1.2], [-1.0, -2.0], [0.3, -1.5]])
    nos = [1, 2, 3, 4]
    sc = exact_cond_study.combo_scores(X, nos, CFG)
    q = np.exp(X[:, 1])
    rows = [{'no': n, 'win_score': float(x[0]), 'odds': float(1 / qi)} for n, x, qi in zip(nos, X, q / q.sum())]
    tickets.EXACT_COND = CFG
    try:
        sc2 = tickets.exact_cond_scores(rows, list(sc))
    finally:
        tickets.EXACT_COND = None
    # tickets は own をレース内で標準化するので、study の X も標準化済みの値で比べる
    Xs = X.copy()
    Xs[:, 0] = (X[:, 0] - X[:, 0].mean()) / X[:, 0].std()
    sc3 = exact_cond_study.combo_scores(Xs, nos, CFG)
    assert all(abs(sc2[c] - sc3[c]) < 1e-9 for c in sc)


def test_same_30_points_and_closure():
    ev = _ev_with_odds()
    base = tickets.compile_race(ev)
    tickets.EXACT_COND = CFG
    try:
        cand = tickets.compile_race(ev)
    finally:
        tickets.EXACT_COND = None
    assert cand['trio'] == base['trio']
    assert len(cand['exact']) == len(base['exact'])
    assert cand['points'] == base['points'] <= tickets.CAP_TOTAL
    assert cand['gates']['G-CONNECT'] == 'PASS'
    assert all(tuple(sorted(e)) in set(map(tuple, cand['trio'])) for e in cand['exact'])


def test_missing_odds_keeps_production():
    ev = engine.evaluate(_race())
    for r in ev['rows']:
        r['odds'] = None
    base = tickets.compile_race(ev)
    tickets.EXACT_COND = CFG
    try:
        cand = tickets.compile_race(ev)
    finally:
        tickets.EXACT_COND = None
    assert cand['exact'] == base['exact'] and cand['trio'] == base['trio']


def test_replayable_and_restored():
    cfg = {'tpatch': {'EXACT_COND': CFG}}
    assert challengers.replayable(cfg)
    with challengers.applied(challengers.effective_config({'config': cfg}, PROD)):
        assert tickets.EXACT_COND == CFG
    assert tickets.EXACT_COND is None


def test_study_runs_time_ordered(tmp_path):
    for d in ('2026-11-21', '2026-11-22', '2026-11-23'):
        _write_day(tmp_path, day=d)
    s = exact_cond_study.study(str(tmp_path), PROD)
    assert '前向きの比較・昇格には数えない' in s['note']
    assert s['defined_at'].startswith('2026-12-27')


def test_exact_cond_provenance(monkeypatch):
    import review
    ev = _ev_with_odds()
    base = tickets.compile_race(ev)
    assert 'conditional_status' not in base['compression']['exact']
    assert base['exact']
    monkeypatch.setattr(tickets, 'EXACT_COND', CFG)
    cand = tickets.compile_race(ev)
    c = cand['compression']['exact']
    assert c['conditional_status'] == 'RESELECTED'
    assert c['universe'] == sum(c[k] for k in ('universe_kept', 'universe_removed',
                                                'universe_not_formed', 'universe_reselected_out'))
    before, after = (set(map(tuple, s['exact'])) for s in (base, cand))
    assert before != after
    assert set(c['reselection']['dropped']) == before - after
    assert set(c['reselection']['added']) == after - before
    assert before | set(c['reselection']['added']) == after | set(c['reselection']['dropped'])
    assert base['removed'] == cand['removed']
    assert '再選定' in '\n'.join(review.compression_md(cand))
    path = 'RESELECTED_OUT:EXACT_COND'
    fin = {str(i): {'in_role': True} for i in range(1, 4)}
    for t in before - after:
        trace = review.drop_path(fin, t, json.loads(json.dumps(cand)))
        assert trace['path_exact'] == path
        assert review.compression_loss_stage(trace['path_trio'], path) == 'RESELECTION'
        assert '再選定' in review.compression_loss_what(trace['path_trio'], path)
    for t in after:
        assert review.drop_path(fin, t, cand)['path_exact'] == 'SELECTED'


def test_exact_cond_invalid_numbers_and_ids(monkeypatch):
    monkeypatch.setattr(tickets, 'EXACT_COND', CFG)
    rows = [dict(no=n, odds=2.0 + n, win_score=1.0 + n) for n in range(1, 4)]
    wanted = [(1, 2, 3)]
    for field, v in [('odds', -1), ('odds', '0'), ('odds', float('inf')), ('odds', True),
                     ('odds', 5e-324), ('win_score', float('nan')), ('win_score', 1e307),
                     ('win_score', None), ('no', 2), ('no', True)]:
        bad = [dict(rows[0], **{field: v})] + rows[1:]
        assert tickets.exact_cond_scores(bad, wanted) is None
    for c in [(1, 2, 2), (1, 2, 4), (True, 2, 3), (1, 2)]:
        assert tickets.exact_cond_scores(rows, [c]) is None
    for coef in ([1, float('nan')], [1], [True, 0], None):
        monkeypatch.setattr(tickets, 'EXACT_COND', dict(CFG, s2=coef))
        assert tickets.exact_cond_scores(rows, wanted) is None


def test_held_input_cannot_claim_reselection(monkeypatch):
    ev = _ev_with_odds()
    ev['rows'][0]['odds'] = None
    base = tickets.compile_race(ev)
    monkeypatch.setattr(tickets, 'EXACT_COND', CFG)
    cand = tickets.compile_race(ev)
    assert cand['exact'] == base['exact']
    assert cand['removed_ext'] == base['removed_ext']
    assert cand['compression']['exact']['conditional_status'] == 'HELD_INPUT'
