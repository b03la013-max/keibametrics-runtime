import json

import pytest

from research.hq22_20261226 import compare as C, forward as F, lineage as L, roles as R

T = lambda bt, *s, **k: dict({'bet_type': bt, 'selection': list(s), 'stake': 100}, **k)


def _s(**k):
    return dict({'signed_final_tickets': [T('TRIFECTA', 5, 6, 2), T('EXACTA', 5, 6), T('TRIFECTA', 9, 1, 12)],
                 'tickets_r54_60': [T('TRIFECTA', 5, 6, 2), T('EXACTA', 5, 6)],
                 'tickets_before_budget': [T('EXACTA', 5, 6), T('TRIO', 6, 2, 5, source='AUTO_PROMOTED:C32')],
                 'tickets': [T('TRIO', 2, 5, 6)], 'auto_promotion': {'candidate': 'C32'}, 'budget_policy': {'series': 'B6_ALL30'}}, **k)


def test_each_loss_is_charged_to_its_own_stage():
    x = {r['ticket']: r for r in L.lineage(_s())}
    assert x['TRIFECTA:5-6-2']['reason'] == 'VENUE_METHOD:C32'      # OHI_02: never the 30-point cut
    assert x['EXACTA:5-6']['reason'] == 'BUDGET:B6_ALL30'
    assert x['TRIFECTA:9-1-12']['reason'] == 'CAP_60_ORDER'         # URW_04
    assert x['TRIO:2-5-6']['reason'] == 'KEPT' and x['TRIO:2-5-6']['added_by'] == 'AUTO_PROMOTED:C32'


def test_order_matters_only_for_ordered_bets():
    assert L.ticket_id('TRIO', [6, 2, 5]) == L.ticket_id('TRIO', ['2', '5', '6'])
    assert L.ticket_id('EXACTA', [5, 6]) != L.ticket_id('EXACTA', [6, 5])


def test_bad_tickets_and_missing_stages():
    with pytest.raises(ValueError):
        L.ticket_id('TRIFECTA', [5, 5, 2])
    with pytest.raises(ValueError):
        L.lineage(_s(tickets=[T('TRIO', 2, 5, 6), T('TRIO', 6, 5, 2)]))
    s = _s(); s.pop('tickets_r54_60')                               # adopted method, base not stored -> UNKNOWN, not removed
    x = {r['ticket']: r for r in L.lineage(s)}
    assert x['TRIFECTA:5-6-2']['unknown_stages'] == ['R54_60']


def _race(**k):
    return dict({'day': '2026-12-27', 'key': 'X_01', 'A': {1: .5, 2: .3, 3: .2}, 'KRS': {1: .1, 2: .1, 3: .8}, 'MKT': None, 'gone': set(),
                 'o3': [1, 2, 3], 'w': [3], 'p2': [3, 1], 'pay': {'EXACTA': {'1-2': 500}},
                 'r54': [('EXACTA', [3, 1])], 'mec': [('EXACTA', [3, 1]), ('EXACTA', [1, 2])]}, **k)


def test_cover_counts_losses_and_reprioritise_keeps_the_mix():
    rows = [_race(), _race(key='X_02', o3=[3, 1, 2], w=[3])]
    c = R.cover(rows, lambda r: r['o3'][0] in r['w'], lambda r: r['o3'][0] in R.top(r['A'], 1))
    assert (c['rescued'], c['lost']) == (1, 1)
    assert R.reprioritise(rows[0], rows[0]['A'], (1, 1)) == [('EXACTA', [1, 2])]
    p = R.cond(rows[0]['A'], [1], .9)
    assert 1 not in p and abs(sum(p.values()) - 1) < 1e-9


def test_comparator_refuses_unequal_budget_duplicates_and_foreign_horses():
    r = [_race()]
    ok = C.compare(r, {'a': lambda x: [('EXACTA', [1, 2])]}, lambda x: 1)['a']
    assert ok['net'] == 400
    for bad in ([('EXACTA', [1, 2]), ('EXACTA', [2, 1])], [('EXACTA', [1, 9])]):
        with pytest.raises(ValueError):
            C.compare(r, {'a': lambda x: bad}, lambda x: 1)
    with pytest.raises(ValueError):
        C.compare(r, {'a': lambda x: [('TRIO', [1, 2, 3]), ('TRIO', [3, 2, 1])]}, lambda x: 2)


def test_forward_ignores_known_days_and_late_records(tmp_path, monkeypatch):
    pre = {'id': 'x', 'forward_from': '2026-12-27', 'harville_lambda': {'P2': .9}, 'decision': {'min_races': 100, 'min_days': 10}}
    monkeypatch.setattr(R, 'load', lambda root, drops: [_race(day='2026-12-25'), _race(), _race(key='X_02')])
    for d, k, w in (('2026-12-25', 'X_01', '09'), ('2026-12-27', 'X_01', '09'), ('2026-12-27', 'X_02', '11')):
        p = tmp_path / d / 'formal'; p.mkdir(parents=True, exist_ok=True)
        (p / f'{k}.statmodel.json').write_text(json.dumps({'written_at': f'{d}T{w}:00:00+09:00', 'post_time': f'{d}T10:00:00+09:00'}))
    x = F.evaluate(tmp_path, pre)
    assert x['races'] == 1 and x['status'] == 'MEASURING'
