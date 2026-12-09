"""(c) 反省カードの「同じ条件の直近の成績」（開催の無い日の作業 2026-12-09）。記録のみ・券面は変えない。"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime' / 'banei_autopilot'))
import review as R


def _rv(key, age, struct, stake, ret, w_in=True):
    f = {k: {'no': i, 'mark': '', 'pop': 1, 'win_rank': 1, 'place_rank': 1, 'hole_rank': 1, 'in_role': w_in}
         for i, k in enumerate(('1', '2', '3'), 1)}
    return {'key': key, 'order': [1, 2, 3], 'honmei': 1, 'honmei_finish': 1, 'field': 9, 'stake': stake, 'return': ret,
            'pfs': R._pct(ret, stake), 'trio_hit': ret > 0, 'exact_hit': False, 'ffl': 'NONE', 'finishers': f,
            'proposals': [], 'structure': struct, 'primary': 'OK', 'shadow': {},
            'condition': {'race_name': 'x', 'class': 'C', 'age': age, 'moisture_band': 'WET', 'field_band': '8-9', 'slot': 'MID'}}


def test_weak_condition_only_from_earlier_races():
    hist = [_rv(f'{i:02d}', '2歳', 'MIXED', 3000, 0) for i in range(1, 6)] + \
           [_rv(f'{i:02d}', None, 'ONE', 3000, 9000) for i in range(6, 12)]
    cur = _rv('12', '2歳', 'MIXED', 3000, 30000)       # 当日の結果（大的中）は自分の条件の成績に入らない
    items = R.recent_same_condition(hist, cur)
    by = {(x['dim'], x['value']): x for x in items}
    assert by[('age', '2歳')]['weak'] and by[('age', '2歳')]['total']['races'] == 5
    assert by[('structure', 'MIXED')]['weak'] and by[('structure', 'MIXED')]['total']['return'] == 0
    assert not by[('class', 'C')]['weak']             # C 全体は 11R・PFS 163.6%
    assert ('structure', 'ONE') not in by
    md = '\n'.join(R.recent_condition_md(items))
    assert '世代 2歳' in md and 'レースの型 混戦' in md and 'クラス C' not in md


def test_too_few_races_not_weak_and_recent_window():
    hist = [_rv(f'{i:02d}', '2歳', 'TWO', 3000, 0) for i in range(1, 4)]
    items = R.recent_same_condition(hist, _rv('04', '2歳', 'TWO', 3000, 0))
    assert not any(x['weak'] for x in items)          # 3R では決めない（CARD_WEAK_MIN_RACES）
    hist = [_rv(f'{i:02d}', '2歳', 'TWO', 3000, 0) for i in range(1, 31)]
    x = [x for x in R.recent_same_condition(hist, hist[0]) if x['dim'] == 'age'][0]
    assert x['recent']['races'] == R.CARD_RECENT_N and x['total']['races'] == 30


def test_card_and_ledger_carry_structure_and_tickets_unchanged():
    rv = _rv('01', '2歳', 'THREE', 3000, 0)
    assert 'レースの型' not in R.race_card_md(rv)                   # 渡さなければ従来のカード
    hist = [_rv(f'{i:02d}', '2歳', 'THREE', 3000, 0) for i in range(2, 8)]
    card = R.race_card_md(rv, R.recent_same_condition(hist, rv))
    assert 'レースの型 三強' in card and card.index('同じ条件の直近の成績') < card.index('## P0')
    led = R.condition_ledger(hist)
    assert led['structure']['THREE']['races'] == 6
    assert 'レースの型' in R.condition_ledger_md(led)


def test_daily_cards_use_history_before_day(tmp_path):
    root = tmp_path / 'output_ban'
    for day, ret in (('2026-12-01', 0), ('2026-12-20', 99999)):
        d = root / day / 'review'
        d.mkdir(parents=True)
        for i in range(1, 7):
            (d / f'R{i:02d}.review.json').write_text(json.dumps(_rv(f'{i:02d}', '2歳', 'MIXED', 3000, ret), ensure_ascii=False))
    h = R.history_reviews(root, '2026-12-09')
    assert len(h) == 6 and all(x['return'] == 0 for x in h)      # 後の日付は入らない


def test_second_split_same_p3_count_control():
    """2026-12-09：SECOND_SPLIT の P3 の旗の頭数を本番と同じにそろえる対照（SECOND_P3_SAME_COUNT、本番 False）。
    105R の参考値では券面が SECOND_SPLIT と全レース同じ（MONITOR の旗は券に入らない）ため候補として登録しない。"""
    import challengers, engine, tickets
    from test_banei_v4_engine import _race
    assert engine.SECOND_P3_SAME_COUNT is False
    assert 'SECOND_P3_SAME_COUNT' in challengers.REPLAYABLE['patch']
    split = {'second': {'place': 1.0, 'pop': 1.0}, 'third': {'place': 1.0, 'pop': 0.5, 'picks': 0.5}}
    with challengers.applied({'patch': {'SECOND_EVAL': split}}):
        ev_s = engine.evaluate(_race()); tk_s = tickets.compile_race(ev_s)
    with challengers.applied({'patch': {'SECOND_EVAL': split, 'SECOND_P3_SAME_COUNT': True}}):
        ev_e = engine.evaluate(_race()); tk_e = tickets.compile_race(ev_e)
    ev0 = engine.evaluate(_race())
    n0 = sum(1 for r in ev0['rows'] if r['role_p3'])
    ne = sum(1 for r in ev_e['rows'] if r['role_p3'])
    buy = sum(1 for r in ev_e['rows'] if r['role_p3'] == 'BUY')
    assert ne == max(n0, buy)
    assert [r['role_p3'] == 'BUY' for r in ev_e['rows']] == [r['role_p3'] == 'BUY' for r in ev_s['rows']]
    assert json.dumps(tk_e, sort_keys=True, default=str) == json.dumps(tk_s, sort_keys=True, default=str)
