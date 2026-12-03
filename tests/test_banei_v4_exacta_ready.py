"""2026-12-03 開催の無い日の作業 (b): 馬単の本番対応の準備（楽天の馬単の発走前オッズ・券面ツリー・精算・FORMAL）。
本番（SINGLE_MODE=None）の券面・指紋・取得するオッズは変えない。昇格は registry が統計の条件で行う。"""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import challengers  # noqa: E402
import engine  # noqa: E402
import registry  # noqa: E402
import render  # noqa: E402
import review  # noqa: E402
import run  # noqa: E402
import source  # noqa: E402
import tickets  # noqa: E402
import ticket_tree  # noqa: E402
from test_banei_v4_engine import _race  # noqa: E402

CIRCLED = set('①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳')


def _ev(cfg=None):
    with challengers.applied(cfg or {}):
        ev = engine.evaluate(_race())
        return ev, tickets.compile_race(ev)


def _odds_html(pairs):
    """楽天 /odds/umatan/ の人気順一覧と同じ形の合成 HTML（数値は架空）。"""
    rows = ''.join(f'<tr class=""><td>{i + 1}</td><td>{a}→{b}</td><td class=\'odds\'><span class=\'\'>{o}</span></td></tr>'
                   for i, ((a, b), o) in enumerate(pairs))
    return f'<html><table><tbody class="rank">{rows}</tbody></table></html>'


def test_ready_flag_and_registry_support():
    assert tickets.EXACTA_PRODUCTION_READY is True
    assert registry.needs_support({'tpatch': {'SINGLE_MODE': 'A'}}) is None
    assert tickets.SINGLE_MODE is None                          # 本番は三連複・三連単のまま（昇格は registry だけ）


def test_umatan_odds_parse_is_ordered_pairs():
    html = _odds_html([((4, 9), '7.8'), ((9, 4), '11.0'), ((4, 2), '13.2'), ((2, 4), '0.0')])
    got = source.parse_odds_rank(html, True, 2)
    assert got == {(4, 9): 7.8, (9, 4): 11.0, (4, 2): 13.2}       # 着順どおり、発売前 0.0 は除く
    assert source.parse_odds_rank(html, True) == {}              # 既定（3頭）は従来どおり馬単を拾わない
    a = source.odds_rank_audit(html)
    assert a['tbody_closed'] and a['rows'] == 4


def test_production_ticket_unchanged_by_exacta_support():
    ev, tk = _ev()
    assert 'exacta' not in tk
    import hashlib
    assert run.ticket_sha(tk) == hashlib.sha256(json.dumps([tk['trio'], tk['exact']]).encode()).hexdigest()
    text, total = render.render('帯広1R', ev, tk)
    assert '馬単' not in text and total == tk['points']


def test_single_mode_ticket_tree_formal_and_roundtrip():
    for mode in ('A', 'B', 'C'):
        ev, tk = _ev({'tpatch': {'SINGLE_MODE': mode}})
        assert tk['points'] <= tickets.CAP_TOTAL and tk['points'] > 0
        assert tk['gates']['G-EXACTA'] in ('PASS', 'NOT-APPLICABLE')
        assert tk['formality'] == tickets.formality(tk['gates'])  # 自動検査（馬単を含む）で判定
        text, total = render.render('帯広1R', ev, tk)
        assert total == tk['points']
        assert not (CIRCLED & set(text))
        if tk['exacta']:
            assert text.index('馬単') < text.index('三連複')       # 買い目表記規格 第15項の順
            i = text.index('馬単')
            assert '1着' in text[i:i + 80] and '2着' in text[i:]
        rt = ticket_tree.roundtrip(([('馬単', tk['exacta'], None)] if tk['exacta'] else [])
                                   + [('三連複', tk['trio'], None)] + ([('三連単', tk['exact'], None)] if tk['exact'] else []))
        assert rt['ok'], rt
        assert run.ticket_sha(tk) != run.ticket_sha(dict(tk, exacta=[])) or not tk['exacta']


def test_exacta_gates_fail_on_invalid_pairs():
    rows = {1: {'role_w': 'STRONG', 'role_p2': 'BUY'}, 2: {'role_w': None, 'role_p2': 'BUY'}, 3: {}}
    ok = tickets.exacta_gates([[1, 2, 3]], [(1, 2, 3)], [(1, 2)], rows)
    assert ok == {'G-CAPITAL': 'PASS', 'G-CONNECT': 'PASS', 'G-EXACTA': 'PASS'}
    assert tickets.exacta_gates([[1, 2, 3]], [], [(2, 1)], rows)['G-EXACTA'] == 'FAIL'   # 1着が W でない
    assert tickets.exacta_gates([[1, 2, 3]], [], [(1, 3)], rows)['G-EXACTA'] == 'FAIL'   # 2着に役割なし
    assert tickets.exacta_gates([[1, 2, 3]], [], [(1, 2), (1, 2)], rows)['G-EXACTA'] == 'FAIL'
    assert tickets.exacta_gates([[1, 2, 3]] * 31, [], [(1, 2)], rows)['G-CAPITAL'] == 'FAIL'
    assert tickets.exacta_gates([[1, 2, 3]], [], [], rows)['G-EXACTA'] == 'NOT-APPLICABLE'
    assert tickets.formality(tickets.exacta_gates([[1, 2, 3]], [], [(2, 1)], rows)) == 'REFERENCE-RENDERED'


class _Reader:
    def __init__(self, html):
        self.html = html

    def result_page(self, rid):
        return self.html


def _settle(tmp_path, monkeypatch, tk, payouts, ns=()):
    out = tmp_path / '2026-12-04'
    out.mkdir()
    (out / 'R01.json').write_text(json.dumps({'tickets': tk}))
    q = {'races': {'01': {'rid': 'x', 'post': '2026-12-04T13:55:00+09:00'}}}
    monkeypatch.setattr(run.ST, 'parse_result', lambda html: {'order': [4, 9, 2], 'payouts': payouts,
                                                              'non_starters': list(ns), 'did_not_finish': []})
    monkeypatch.setattr(run.source, 'result_non_starters', lambda html: list(ns))
    run.settle_race(_Reader(''), q, '01', out)
    return json.loads((out / 'R01.result.json').read_text())


def test_settle_exacta_payout_refund_and_dead_heat(tmp_path, monkeypatch):
    tk = {'trio': [[2, 4, 9]], 'exact': [(4, 9, 2)], 'exacta': [(4, 9), (9, 4), (4, 7)], 'terminal': {'4': 'HEAD-PURCHASED'},
          'points': 5, 'formality': 'FORMAL'}
    pay = {'TRIO': {(2, 4, 9): 1500}, 'TRIFECTA': {(4, 9, 2): 5000}, 'EXACTA': {(4, 9): 780}}
    r = _settle(tmp_path, monkeypatch, tk, pay)
    assert r['stake'] == 500 and r['return'] == 1500 + 5000 + 780 and r['refund'] == 0
    assert r['payouts']['EXACTA'] == {'4-9': 780}


def test_settle_exacta_dead_heat_pays_both(tmp_path, monkeypatch):
    tk = {'trio': [[2, 4, 9]], 'exact': [], 'exacta': [(4, 9), (9, 4)], 'terminal': {'4': 'HEAD-PURCHASED'},
          'points': 3, 'formality': 'FORMAL'}
    pay = {'TRIO': {(2, 4, 9): 1500}, 'EXACTA': {(4, 9): 600, (9, 4): 900}}     # 1着同着: 両方の並びが払戻
    r = _settle(tmp_path, monkeypatch, tk, pay)
    assert r['return'] == 1500 + 600 + 900


def test_settle_exacta_refund_on_scratch(tmp_path, monkeypatch):
    tk = {'trio': [[2, 4, 9]], 'exact': [], 'exacta': [(4, 9), (4, 7)], 'terminal': {'4': 'HEAD-PURCHASED'},
          'points': 3, 'formality': 'FORMAL'}
    r = _settle(tmp_path, monkeypatch, tk, {'TRIO': {(2, 4, 9): 1500}, 'EXACTA': {(4, 9): 600}}, ns=[7])
    assert r['refund'] == 100 and r['stake'] == 200 and r['return'] == 2100


def test_review_counts_exacta_component_only_when_bought():
    tk = {'trio': [[2, 4, 9]], 'exact': [(4, 9, 2)], 'exacta': [(4, 9)]}
    pay = {'TRIO': {'2-4-9': 1500}, 'TRIFECTA': {'4-9-2': 5000}, 'EXACTA': {'4-9': 780}}
    assert review._ret(tk, pay, 'exacta') == 780 and review._ret(tk, pay, 'exact') == 5000
    assert review._ret({'trio': [], 'exact': []}, pay, 'exacta') == 0
    od = {'sanrenfuku': {}, 'sanrentan': {}, 'umatan': {'4-9': 7.8}}
    oc = review.odds_completeness(od, 4)
    assert oc['umatan']['expected'] == 12
    assert 'umatan' not in review.odds_completeness({'sanrenfuku': {}, 'sanrentan': {}}, 4)


def test_fetch_odds_adds_umatan_only_for_exacta_tickets(tmp_path):
    out = tmp_path / 'd'
    out.mkdir()
    (out / 'R01.json').write_text(json.dumps({'tickets': {'trio': [[1, 2, 3]], 'exact': []}}))
    (out / 'R02.json').write_text(json.dumps({'tickets': {'trio': [[1, 2, 3]], 'exact': [], 'exacta': [[1, 2]]}}))
    got = []

    class C:
        def get(self, url):
            got.append(url.split('/')[2])
            return _odds_html([((1, 2), '5.0')])

    class R:
        client = C()
    for key in ('01', '02'):
        q = {'races': {key: {'rid': 'x', 'post': 'p'}}}
        got.clear()
        run.fetch_odds(R(), q, key, out)
        kinds = list(got)
        assert kinds[:2] == ['sanrenfuku', 'sanrentan']
        assert ('umatan' in kinds) == (key == '02')
    od = json.loads((out / 'R02.odds.json').read_text())
    assert od['umatan'] == {'1-2': 5.0}
