"""2026-12-22 Drive 精読（HQ3_BAN_CP013 B13_837・GitHub #837）：人気30%混合の十進同点の食い違いを記録するだけで、
本番・候補の順位と券面は変えないこと。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import blend_ties  # noqa: E402

POP = [2, 3, 8, 4, 5, 1, 6, 7]                     # #837 の架空8頭：素点順位は入力順のまま 1..8


def _rows(pop=POP):
    n = len(pop)
    return [{'no': i + 1, 'win_score': float(n - i), 'place_score': float(n - i), 'pop': p} for i, p in enumerate(pop)]


def test_issue_837_example_detected_for_both_ranks():
    d = blend_ties.decimal_ties(_rows(), 0.3)
    assert [x['rank'] for x in d] == ['win_rank', 'place_rank']
    for x in d:
        assert x['float_order'] == [1, 2, 4, 6, 3, 5, 7, 8]
        assert x['exact_order'] == [1, 2, 4, 3, 6, 5, 7, 8]
        assert x['buy_float'] == [1, 2, 4, 6] and x['buy_exact'] == [1, 2, 3, 4]
        assert x['buy_changed'] is True


def test_negative_controls_half_and_no_market():
    assert blend_ties.decimal_ties(_rows(), 0.5) == []
    assert blend_ties.decimal_ties(_rows(), 0) == []
    assert blend_ties.decimal_ties(_rows(), None) == []


def test_missing_pop_means_no_blend():
    rows = _rows()
    rows[3]['pop'] = None
    assert blend_ties.decimal_ties(rows, 0.3) == []


def test_reversed_input_order_tie():
    # 入力順を逆にした同点：十進の同点は入力順で割るので exact_order は入力順に従う
    rows = list(reversed(_rows()))
    d = blend_ties.decimal_ties(rows, 0.3)
    for x in d:
        assert x['float_order'] != x['exact_order'] or not x['buy_changed']


def test_rows_not_mutated():
    rows = _rows()
    before = [dict(r) for r in rows]
    blend_ties.decimal_ties(rows, 0.3)
    assert rows == before


def test_run_all_records_without_changing_summary(monkeypatch):
    import challengers
    import engine
    import tickets

    ev = {'rows': _rows(), 'honmei': 1, 'marks': {}}
    for r in ev['rows']:
        r.update(win_rank=r['no'], place_rank=r['no'])
    monkeypatch.setattr(engine, 'evaluate', lambda rc: ev)
    monkeypatch.setattr(tickets, 'compile_race', lambda e: {'trio': [], 'exact': [], 'points': 0})
    race = {'horses': []}
    out = challengers.run_all(race, lambda: [], candidates={'MKT30': {'patch': {'MARKET_W': 0.3}, 'status': 'SHADOW'},
                                                           'MKT50': {'patch': {'MARKET_W': 0.5}, 'status': 'SHADOW'}},
                              production={'patch': {'MARKET_W': 0.5}})
    assert 'decimal_tie' in out['MKT30'] and out['MKT30']['decimal_tie'][0]['buy_changed']
    assert 'decimal_tie' not in out['MKT50']
    assert out['MKT30']['win_order'] == out['MKT50']['win_order']    # 要約の順位は engine の値のまま（変えない）


def test_check_failure_is_not_silent(monkeypatch):
    """2026-12-22 Drive 精読（HQ3_BAN_CP014 B14_C838、#838 コメント 7930487361）：計測器の例外は「差なし」と同じ
    無記録だった → decimal_tie_status=CHECK_UNAVAILABLE を残し、要約・券面と他候補の計算は続ける。"""
    import challengers
    import engine
    import tickets

    ev = {'rows': _rows(), 'honmei': 1, 'marks': {}}
    for r in ev['rows']:
        r.update(win_rank=r['no'], place_rank=r['no'])
    monkeypatch.setattr(engine, 'evaluate', lambda rc: ev)
    monkeypatch.setattr(tickets, 'compile_race', lambda e: {'trio': [], 'exact': [], 'points': 0})

    def boom(rows, w):
        raise ValueError('secret detail')
    monkeypatch.setattr(blend_ties, 'decimal_ties', boom)
    out = challengers.run_all({'horses': []}, lambda: [],
                              candidates={'MKT30': {'patch': {'MARKET_W': 0.3}, 'status': 'SHADOW'},
                                          'MKT50': {'patch': {'MARKET_W': 0.5}, 'status': 'SHADOW'}},
                              production={'patch': {'MARKET_W': 0.5}})
    for cid in ('MKT30', 'MKT50'):
        assert out[cid]['decimal_tie_status'] == 'CHECK_UNAVAILABLE'
        assert 'error' not in out[cid] and 'decimal_tie' not in out[cid]
        assert 'secret' not in str(out[cid])
    assert out['MKT30']['win_order'] == out['MKT50']['win_order']


def test_buy_unchanged_disagreement_still_recorded():
    """#838 コメント：buy_changed=False でも券面差が出る例がある → 上位4の集合が同じ食い違いも記録から落とさない。"""
    pop = [1, 3, 4, 5, 7, 6, 8, 2, 9]
    raw = [1, 2, 3, 4, 5, 7, 8, 9, 6]
    n = len(raw)
    rows = sorted(({'no': i + 1, 'win_score': float(n - r), 'place_score': float(n - r), 'pop': p}
                   for i, (r, p) in enumerate(zip(raw, pop))), key=lambda x: x['no'])
    d = blend_ties.decimal_ties(rows, 0.3)
    assert d and all(x['buy_changed'] is False for x in d)
