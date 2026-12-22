"""2026-12-22 Drive 精読（HQ3_BAN_CP015 CLAUDE_HANDOFF 1・2、B15_SELECTION）：
(1) 十進同点の計測で「差なし」を、機能導入前・混合なし・人気の欠け・検査不能と見分けられる状態を残すこと。
(2) 当時の券面と同額のレースだけで候補を比べるとき、比較できる件数・片側だけ同額・両側共通の増減を分けて出すこと。
どちらも記録のみ。本番・候補の順位と券面は変えない。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
sys.path.insert(0, os.path.dirname(__file__))
import blend_ties  # noqa: E402
import challengers  # noqa: E402
import engine  # noqa: E402
import tickets  # noqa: E402
from test_banei_v4_offday_20261202 import _write_day  # noqa: E402

POP = [2, 3, 8, 4, 5, 1, 6, 7]


def _rows(pop=POP):
    n = len(pop)
    return [{'no': i + 1, 'win_score': float(n - i), 'place_score': float(n - i), 'pop': p} for i, p in enumerate(pop)]


def test_check_status_values():
    rows = _rows()
    assert blend_ties.check_status(rows, 0.3, blend_ties.decimal_ties(rows, 0.3)) == 'CHECKED_DIFF'
    assert blend_ties.check_status(rows, 0.5, []) == 'CHECKED_NONE'
    assert blend_ties.check_status(rows, 0, []) == 'NO_MARKET'
    assert blend_ties.check_status(rows, None, []) == 'NO_MARKET'
    gap = _rows(); gap[3]['pop'] = None
    assert blend_ties.check_status(gap, 0.3, blend_ties.decimal_ties(gap, 0.3)) == 'INPUT_MISSING'
    assert blend_ties.check_status([], 0.3, []) == 'INPUT_MISSING'


def test_record_status_reads_old_and_new_records():
    assert blend_ties.record_status({'decimal_tie_status': 'CHECK_UNAVAILABLE'}, '2026-12-22') == 'CHECK_UNAVAILABLE'
    assert blend_ties.record_status({'win_order': [1]}, '2026-12-21') == 'PRE_FEATURE'
    assert blend_ties.record_status({'decimal_tie': [{'rank': 'win_rank'}]}, '2026-12-22') == 'CHECKED_DIFF'
    assert blend_ties.record_status({'win_order': [1]}, '2026-12-22') == 'NO_DIFF_LEGACY'
    assert blend_ties.record_status({'error': 'X'}, '2026-12-22') == 'CANDIDATE_ERROR'
    c = blend_ties.status_counts([('2026-12-21', {'MKT30': {}}), ('2026-12-23', {'MKT30': {'decimal_tie_status': 'CHECKED_NONE'}})])
    assert c == {'MKT30': {'PRE_FEATURE': 1, 'CHECKED_NONE': 1}}


def test_run_all_writes_status_for_every_candidate(monkeypatch):
    ev = {'rows': _rows(), 'honmei': 1, 'marks': {}}
    for r in ev['rows']:
        r.update(win_rank=r['no'], place_rank=r['no'])
    monkeypatch.setattr(engine, 'evaluate', lambda rc: ev)
    monkeypatch.setattr(tickets, 'compile_race', lambda e: {'trio': [], 'exact': [], 'points': 0})
    out = challengers.run_all({'horses': []}, lambda: [],
                              candidates={'MKT30': {'patch': {'MARKET_W': 0.3}, 'status': 'SHADOW'},
                                          'MKT50': {'patch': {'MARKET_W': 0.5}, 'status': 'SHADOW'},
                                          'NOMKT': {'patch': {'MARKET_W': 0.0}, 'status': 'SHADOW'}},
                              production={'patch': {'MARKET_W': 0.5}})
    assert out['MKT30']['decimal_tie_status'] == 'CHECKED_DIFF' and out['MKT30']['decimal_tie']
    assert out['MKT50']['decimal_tie_status'] == 'CHECKED_NONE' and 'decimal_tie' not in out['MKT50']
    assert out['NOMKT']['decimal_tie_status'] == 'NO_MARKET'
    assert out['MKT30']['win_order'] == out['MKT50']['win_order']      # 要約の順位は engine の値のまま


def _ref(rows):
    return {'rows': [{'day': d, 'key': k, 'same_stake': s, 'return_base': rb, 'return_cand': rc,
                      'stake_base': 0, 'stake_cand': 0} for d, k, s, rb, rc in rows]}


def test_bridge_reproduces_cp015_sign_flip():
    """CP015：同じ払戻 37,790円のレースが片側だけ同額群から外れると、同額群の合計の符号が逆転する。共通群の差は 0。"""
    a = _ref([('2026-12-13', '2', True, 0, 37790), ('2026-12-13', '3', True, 1000, 0), ('2026-12-14', '1', False, 0, 500)])
    b = _ref([('2026-12-13', '2', False, 0, 37790), ('2026-12-13', '3', True, 1000, 0), ('2026-12-14', '1', False, 0, 500)])
    br = challengers.same_stake_bridge(a, b)
    assert br['comparable'] == 3 and br['only_in_one_reference'] == 0
    assert br['a_same_stake'] == {'races': 2, 'net_change': 36790}
    assert br['b_same_stake'] == {'races': 1, 'net_change': -1000}
    assert br['both']['races'] == 1 and br['both']['a_minus_b'] == 0
    assert br['a_only']['races'] == 1 and br['a_only']['net_change_a'] == 37790 and br['a_only']['keys'] == ['2026-12-13/2']
    assert br['b_only']['races'] == 0 and br['neither']['races'] == 1


def test_bridge_handles_missing_rows():
    br = challengers.same_stake_bridge({'rows': []}, None)
    assert br['comparable'] == 0 and br['both']['races'] == 0


def test_reference_reports_same_stake_groups(tmp_path):
    _write_day(tmp_path)
    r = challengers.reference(tmp_path, {}, production={'patch': {'MARKET_W': 0.5}}, keep_rows=True)
    a = r['all']
    assert a['same_stake']['races'] + a['stake_changed']['races'] == a['races'] == 1
    assert a['same_stake']['races'] == 1 and a['same_stake']['net_change'] == 0      # 候補＝本番なら全件同額・差 0
    assert len(r['rows']) == 1 and r['rows'][0]['same_stake'] is True
    assert 'rows' not in challengers.reference(tmp_path, {}, production={'patch': {'MARKET_W': 0.5}})


def test_production_values_untouched():
    assert engine.MARKET_W == 0.0 and tickets.CAP_TOTAL == 30
