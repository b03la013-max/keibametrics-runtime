"""stack_audit: promoted variant x budget series measured apart (司令部20 2026-12-09 P0-03, evidence only)."""
import json

from runtime.local_autopilot import stack_audit as sa


def T(bt, *sel):
    return {'bet_type': bt, 'selection': [str(x) for x in sel], 'stake': 100}


R54 = [T('EXACTA', 1, 2), T('TRIFECTA', 1, 2, 3), T('EXACTA', 2, 1)]
PROMO = [T('EXACTA', 1, 3), T('TRIFECTA', 1, 3, 2), T('EXACTA', 1, 2)]
RES = {'payouts': {'EXACTA': {'1-2': 500}, 'TRIFECTA': {'1-2-3': 3000}}, 'non_starters': []}


def _summary(delivered, promo=True, series='B6_ALL30'):
    s = {'ranking': ['1', '2', '3'], 'tickets': delivered, 'tickets_before_budget': PROMO if promo else R54,
         'budget_policy': {'series': series, 'applied': True} if series else None}
    if promo:
        s.update(auto_promotion={'candidate': 'G018-IDXABL-ASI'}, tickets_r54_60=R54)
    return s


def test_four_arms_are_settled_on_the_saved_tickets():
    r = sa.race_row(_summary(PROMO[:2]), RES)
    assert r['stacked'] and r['promotion'] == 'G018-IDXABL-ASI' and r['series'] == 'B6_ALL30'
    assert r['BASE'] == (300, 3500)          # R54_60: exacta 1-2 + trifecta 1-2-3
    assert r['PROMO'] == (300, 500)          # promoted: only exacta 1-2 hits
    assert r['DELIVERED'] == (200, 0)        # budget dropped the hitting exacta
    assert r['BASE_BUDGET'][0] == 300        # 3 tickets <= 30: the budget keeps them all


def test_interaction_and_counts():
    rows = [dict(sa.race_row(_summary(PROMO[:2]), RES), day='2026-12-10', key='MIZ_01'),
            dict(sa.race_row(_summary(R54, promo=False), RES), day='2026-12-10', key='MIZ_02'),
            dict(sa.race_row(_summary(PROMO, series=None), RES), day='2026-12-10', key='MIZ_03')]
    rep = sa.report(rs=rows)
    assert rep['stacked'] == 1 and rep['budget_only'] == 1 and rep['promotion_only'] == 1
    a = rep['arms']
    # (DELIVERED - PROMO) - (BASE_BUDGET - BASE) = (-200 - 200) - (3200 - 3200)
    assert rep['interaction_net'] == (a['DELIVERED']['net'] - a['PROMO']['net']) - (a['BASE_BUDGET']['net'] - a['BASE']['net'])
    assert rep['interaction_net'] == -400
    assert '併用 1R' in sa.md(rep) and '交互作用' in sa.md(rep)


def test_non_starter_refund_and_missing_result():
    res = dict(RES, non_starters=[3])
    r = sa.race_row(_summary(PROMO[:2]), res)
    assert r['PROMO'][0] == 100              # 1-3 and 1-3-2 refunded
    assert sa.race_row(_summary(PROMO), {}) is None
    assert '併用 0R' in sa.md(sa.report(rs=[]))


def test_reads_saved_day_tree(tmp_path, monkeypatch):
    d = tmp_path / '2026-12-10'
    (d / 'formal').mkdir(parents=True)
    (d / 'formal' / 'MIZ_01.summary.json').write_text(json.dumps(_summary(PROMO[:2])))
    (d / 'MIZ_01.result.json').write_text(json.dumps(RES))
    monkeypatch.setattr(sa.five, '_race_rows', lambda root: [])
    rep = sa.report(tmp_path)
    assert rep['stacked'] == 1 and rep['days'] == ['2026-12-10']
