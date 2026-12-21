"""B5 n264: 組合せオッズの取得完全性（件数照合・途中切れ検出）。証拠のみ。"""
import itertools
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import review  # noqa: E402
import source  # noqa: E402


def _od(n, drop_trio=0, drop_exact=0, audit=None):
    tri = {'-'.join(map(str, c)): 10.0 for c in itertools.combinations(range(1, n + 1), 3)}
    exa = {'-'.join(map(str, c)): 50.0 for c in itertools.permutations(range(1, n + 1), 3)}
    for k in list(tri)[:drop_trio]:
        del tri[k]
    for k in list(exa)[:drop_exact]:
        del exa[k]
    o = {'fetched_at': '2026-12-03T15:00:00+09:00', 'sanrenfuku': tri, 'sanrentan': exa}
    if audit:
        o['audit'] = audit
    return o


def _html(rows, closed=True, vals=None):
    tr = ''.join(f'<tr><td>{i + 1}</td><td>1-2-{i + 3}</td><td class="x"><span>{(vals or {}).get(i, "12.3")}</span></td></tr>'
                 for i in range(rows))
    return '<html><body><table><tbody class="rank">' + tr + ('</tbody></table></body></html>' if closed else '')


def test_counts_against_combinatorics():
    c = review.odds_completeness(_od(10), 10)
    assert c['sanrenfuku']['expected'] == 120 and c['sanrentan']['expected'] == 720
    assert c['status'] == 'COMPLETE' and c['sanrentan']['missing'] == 0
    u = review.odds_completeness(_od(10, drop_exact=6), 10)        # 旧形式（行数の記録なし）
    assert u['sanrentan']['status'] == 'UNVERIFIED' and u['status'] == 'PARTIAL_OK'
    big = review.odds_completeness(_od(10, drop_exact=100), 10)
    assert big['sanrentan']['status'] == 'INCOMPLETE' and big['status'] == 'INCOMPLETE'
    assert review.odds_completeness(None, 10) is None and review.odds_completeness(_od(3), 2) is None


def test_audit_detects_truncation_and_no_vote():
    a = source.odds_rank_audit(_html(5))
    assert a['tbody_closed'] and a['html_closed'] and a['rows'] == 5 and len(a['sha256']) == 64 and a['bytes'] > 0
    t = source.odds_rank_audit(_html(5, closed=False))
    assert not t['tbody_closed']
    ok = {'tbody_found': True, 'tbody_closed': True, 'html_closed': True}
    nv = review.odds_completeness(dict(_od(10, drop_exact=3), audit={'sanrenfuku': dict(ok, rows=120),
                                                                     'sanrentan': dict(ok, rows=720)}), 10)
    assert nv['sanrentan']['status'] == 'NO_VOTE' and nv['status'] == 'PARTIAL_OK'   # 行はあるが票数なし
    cut = review.odds_completeness(dict(_od(10), audit={'sanrenfuku': dict(ok, rows=120),
                                                        'sanrentan': dict(ok, tbody_closed=False, rows=700)}), 10)
    assert cut['sanrentan']['status'] == 'INCOMPLETE' and cut['status'] == 'INCOMPLETE'   # 件数が揃っても途中切れは不可
    # 票数なし（0.0）の行は parse では落ちるが行数には数える
    h = _html(3, vals={1: '0.0'})
    assert len(source.parse_odds_rank(h, True)) == 2 and source.odds_rank_audit(h)['rows'] == 3


def test_summary_and_markdown_line():
    revs = [{'odds_completeness': review.odds_completeness(_od(9), 9)},
            {'odds_completeness': review.odds_completeness(_od(10, drop_exact=100), 10)},
            {'odds_completeness': None}]
    s = review.odds_completeness_summary(revs)
    assert s['races'] == 2 and s['status'] == {'COMPLETE': 1, 'INCOMPLETE': 1} and s['missing']['sanrentan'] == 100
    assert review.odds_completeness_summary([{}]) is None


def test_fetch_odds_saves_audit(tmp_path):
    import json
    import run as R

    class C:
        def get(self, path):
            return _html(4)

    class Rd:
        client = C()
    q = {'races': {'01': {'rid': 'X', 'post': '15:00'}}}
    R.fetch_odds(Rd(), q, '01', tmp_path)
    o = json.loads((tmp_path / 'R01.odds.json').read_text())
    assert set(o['audit']) == {'sanrenfuku', 'sanrentan'} and o['audit']['sanrentan']['rows'] == 4
    assert q['races']['01']['odds_at']


def test_unlisted_rows_are_not_a_fetch_failure():
    """12/19 1R：HTML は完全、一覧の 714 行は全部読めたが、720 組のうち6組が一覧に無い → 取得の欠けではない（UNLISTED）。"""
    ok = {'tbody_found': True, 'tbody_closed': True, 'html_closed': True}
    un = review.odds_completeness(dict(_od(10, drop_exact=6), audit={'sanrenfuku': dict(ok, rows=120),
                                                                     'sanrentan': dict(ok, rows=714)}), 10)
    assert un['sanrentan']['status'] == 'UNLISTED' and un['status'] == 'PARTIAL_OK'
    lost = review.odds_completeness(dict(_od(10, drop_exact=6), audit={'sanrenfuku': dict(ok, rows=120),
                                                                       'sanrentan': dict(ok, rows=720)}), 10)
    assert lost['sanrentan']['status'] == 'NO_VOTE'          # 行はあるのに読めない＝0.0（票なし）の行
    cut = review.odds_completeness(dict(_od(10, drop_exact=6), audit={'sanrenfuku': dict(ok, rows=120),
                                                                      'sanrentan': dict(ok, html_closed=False, rows=714)}), 10)
    assert cut['sanrentan']['status'] == 'INCOMPLETE'        # HTML の途中切れは従来どおり取得の欠け


def test_half_below_with_missing_prices():
    """#803：値の無い券があるとき、値のある券だけを分母にして「券の半数」と言わない。"""
    assert review.half_below(5, 4, 2) is None            # 以前は 2/4 で「半数以上」
    assert review.half_below(5, 4, 3) is True and review.half_below(5, 4, 1) is False
    assert review.half_below(30, 30, 15) is True and review.half_below(30, 30, 14) is False
    assert review.half_below(5, 0, 0) is None and review.half_below(0, 0, 0) is None
    for n in range(1, 31):                               # どう埋めても同じ答えになるときだけ言い切る
        for k in range(1, n + 1):
            for b in range(k + 1):
                got = {(b + x) * 2 >= n for x in range(n - k + 1)}
                assert review.half_below(n, k, b) == (got.pop() if len(got) == 1 else None)
