"""(m) 直前見直し（Rev2）で良くなる条件・悪くなる条件（2026-12-15）。合成データだけで確かめる（生データは入れない）。"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import rev2_study as m  # noqa: E402


def _rec(honmei, odds, w=(1, 2), p2=(1, 2, 3), p3=(1, 2, 3, 4), shape='STANDARD', trio=((1, 2, 3),), exact=((1, 2, 3),)):
    rows = [{'no': n, 'pop': i + 1, 'odds': o, 'jockey': 'J', 'role_w': n in w, 'role_p2': n in p2, 'role_p3': n in p3}
            for i, (n, o) in enumerate(odds)]
    return {'evaluation': {'rows': rows, 'honmei': honmei, 'aki': 50},
            'tickets': {'shape': shape, 'trio': [list(x) for x in trio], 'exact': [list(x) for x in exact]}}


ODDS = [(1, 2.0), (2, 4.0), (3, 8.0), (4, 20.0)]


def _rv(r1, r2, s=3000):
    return {'rev_audit': {'rev1_return': r1, 'rev2_return': r2, 'rev1_stake': s, 'rev2_stake': s},
            'structure': 'ONE', 'condition': {'age': None}}


def test_no_change():
    a = _rec(1, ODDS)
    c = m.compare(a, json.loads(json.dumps(a)))
    assert c['changed_tickets'] == 0 and c['reasons'] == [] and c['odds_band'] == 'SMALL'


def test_honmei_change_and_odds_move():
    a = _rec(1, ODDS)
    b = _rec(2, [(1, 4.0), (2, 2.0), (3, 8.0), (4, 20.0)], w=(2, 1), trio=((1, 2, 4),), exact=((2, 1, 3),))
    c = m.compare(a, b)
    assert c['reasons'][0] == 'HONMEI' and 'SHAPE' not in c['reasons']
    assert c['changed_tickets'] == 4
    assert abs(c['honmei_odds_logratio'] - 0.693) < 1e-3 and c['odds_band'] == 'LARGE'


def test_odds_only_and_shape():
    a = _rec(1, ODDS)
    b = _rec(1, ODDS, trio=((1, 2, 4),))
    assert m.compare(a, b)['reasons'] == ['ODDS_ONLY']
    b2 = _rec(1, ODDS, shape='SELECT', trio=((1, 2, 4),))
    assert m.compare(a, b2)['reasons'] == ['SHAPE']


def test_summarize_and_keep_rev1_plan():
    a = _rec(1, ODDS)
    hb = _rec(2, ODDS, trio=((1, 2, 4),))
    sb = _rec(1, ODDS, shape='SELECT', trio=((1, 2, 4),))
    V = 'KM-BAN-v4.0-static-r1+MKT50@20261212'
    rows = [m.race_row('2026-12-14', '01', a, hb, _rv(0, 5000), V),        # ◎入れ替わり：良くなった
            m.race_row('2026-12-14', '02', a, sb, _rv(3000, 0), V),        # ◎同じ・型だけ：悪くなった
            m.race_row('2026-12-14', '03', a, json.loads(json.dumps(a)), _rv(100, 100), V),
            m.race_row('2026-12-05', '01', a, hb, _rv(0, 0))]           # MKT50 より前（版の記録なし→日付で BASE）
    assert [r['period'] for r in rows] == ['MKT50', 'MKT50', 'MKT50', 'BASE']
    assert rows[3]['period_source'] == 'INFERRED_DATE'
    s = m.summarize(rows, 'MKT50')
    assert s['ALL']['R'] == 2                                          # 券面が変わったレースだけ
    assert s['HONMEI_CHANGED'] == {'R': 1, 'BETTER': 1, 'WORSE': 0, 'SAME': 0, 'net_diff': 5000, 'rev1': 0, 'rev2': 5000}
    assert s['HONMEI_SAME_SHAPE_CHANGED']['WORSE'] == 1 and s['HONMEI_SAME_SHAPE_CHANGED']['net_diff'] == -3000
    k = m.keep_rev1_unless(rows, 'HONMEI', 'MKT50')
    assert k == {'R': 3, 'rev1': 3100, 'rev2': 5100, 'plan': 8100, 'races_where_plan_differs_from_rev2': 1}
    md = m.summary_md(rows)
    assert '| MKT50 | HONMEI_CHANGED | 1 | 1 | 0 | 0 | 0→5,000 | +5,000 |' in md


def test_collect_reads_public_layout(tmp_path):
    d = tmp_path / '2026-12-14'
    (d / 'review').mkdir(parents=True)
    a, b = _rec(1, ODDS), _rec(2, ODDS, trio=((1, 2, 4),))
    (d / 'R01.json').write_text(json.dumps(a))
    (d / 'R01.rev2.json').write_text(json.dumps(b))
    (d / 'review' / 'R01.review.json').write_text(json.dumps(_rv(0, 900)))
    (d / 'R01.rev2.shadow.json').write_text(json.dumps({'production_version': 'X+MKT50@20261212'}))
    (d / 'R02.rev2.json').write_text(json.dumps(b))                    # Rev1・反省が無いレースは数えない
    rs = m.collect(tmp_path)
    assert len(rs) == 1 and rs[0]['outcome'] == 'BETTER' and rs[0]['production_version'].endswith('20261212')


def test_record_only_does_not_touch_production():
    import engine
    assert not hasattr(engine, 'REV2_POLICY')                          # 本番の見直しの規則は変えていない


def test_period_follows_production_version_not_date():
    """司令部3 2026-12-16 P1：12/13 以降でも本番が変われば別の期間。MKT50_CLOSE を MKT50 と数えない。版が無ければ UNKNOWN。"""
    assert m.period_of('2026-12-20', 'KM-BAN-v4.0-static-r1+MKT50@20261212+PREV@20261220') == ('PREV', 'PRODUCTION_VERSION')
    assert m.period_of('2026-12-20', 'KM-BAN-v4.0-static-r1+MKT50_CLOSE@20261219') == ('MKT50_CLOSE', 'PRODUCTION_VERSION')
    assert m.period_of('2026-12-20', 'KM-BAN-v4.0-static-r1') == ('BASE', 'PRODUCTION_VERSION')
    assert m.period_of('2026-12-20', None) == ('UNKNOWN', 'MISSING')
    assert m.period_of('2026-12-05', None) == ('BASE', 'INFERRED_DATE')


def test_period_prefers_ruleset_version_frozen_in_prediction():
    a = _rec(1, ODDS)
    b = _rec(2, ODDS, trio=((1, 2, 4),))
    for r in (a, b):
        r['evaluation']['ruleset_version'] = 'KM-BAN-v4.0-static-r1+MKT50@20261212'
    row = m.race_row('2026-12-13', '10', a, b, _rv(0, 0))         # shadow の版の記録が無いレース（12/13 10R）
    assert (row['period'], row['period_source']) == ('MKT50', 'RULESET_VERSION')
