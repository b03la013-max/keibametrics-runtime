"""B5 n84（08_Authority_Noninterference）：影・証拠モジュールの ON/OFF で正式券面 hash が変わらないことの A/B テスト。

run.py の予測経路では engine.predict が券面（tickets）を作った後に、render（exposure 監査を含む）と
証拠モジュール（danger_fav / bloodline_kametani / kametani_v2c / class_move / sire_stats）が同じ
race・runners・res を受け取る。ここでは
  OFF：engine.predict だけ → 券面 hash H_off
  ON ：同じ入力で engine.predict → render と全ての証拠モジュールを通す → 券面 hash H_on
を比べ、H_on == H_off、かつ入力（race・runners）と予測結果（res の order・tickets）が影の実行で
書き換わっていないことを確かめる。証拠のみ（本番の点数・券面には触れない）。
"""
import copy
import hashlib
import json
from datetime import date

from runtime.local_autopilot import engine, run


TODAY = date(2026, 11, 16)


def _fixture(n=10):
    runners = [{'horse_no': i, 'name': f'H{i}', 'frame_no': (i + 1) // 2, 'starts': [], 'current_jockey': f'J{i}',
                'trainer': f'T{i}', 'win_odds': round(1.6 * i + 0.4, 1), 'current_body_weight': 440 + 3 * i,
                'current_body_weight_change': i - 5, 'sire': f'S{i % 3}'} for i in range(1, n + 1)]
    race = {'venue_id': 'OHI', 'venue_name': '大井', 'distance': 1200, 'race_name': 'C3', 'class_text': 'C3',
            'race_no': 5, 'race_date': '2026-11-16', 'rid': 'TEST', 'surface': 'ダート', 'going': '良',
            'scratched': [], 'newcomers': n, 'post_current': '2026-11-16T15:00:00+09:00'}
    odds = {x['horse_no']: {'win': x['win_odds'], 'place_low': None, 'cancelled': False} for x in runners}
    return race, runners, odds


def _ticket_sha(tickets):  # run.py と同じ定義
    return hashlib.sha256(json.dumps(tickets, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def _shadow_on(race, runners, res):
    """run.py の予測経路で券面の後に走る影・証拠の呼び出しを、同じ例外処理（握りつぶし）で再現する。"""
    from runtime.local_autopilot import danger_fav, bloodline_kametani, kametani_v2c, class_move, sire_stats
    sbo_meta = {'status': 'NOT_PROVIDED', 'fetched_at': None, 'sha256': None, 'coverage': 0, 'active': len(runners),
                'keibabook': {}}
    out = {}
    for name, fn in (('render', lambda: run.render(race, res, '直前版', '2026-11-16T14:00:00+09:00', None, None, sbo_meta)),
                     ('danger_fav', lambda: danger_fav.flags(race, runners, None)),
                     ('prior_runs', lambda: {str(x['horse_no']): danger_fav.prior_record(x) for x in runners}),
                     ('kametani', lambda: bloodline_kametani.race_evidence(race, runners)),
                     ('kametani_v2c', lambda: kametani_v2c.race_evidence(race, runners)),
                     ('class_move', lambda: class_move.race_evidence(race, runners)),
                     ('bvi_r2', lambda: sire_stats.race_evidence(race, runners, None))):
        try:
            out[name] = fn()
        except Exception as exc:  # run.py も同様に記録だけして続行する
            out[name] = {'status': 'ERROR', 'error': type(exc).__name__}
    return out


def test_ticket_hash_identical_with_shadows_on_and_off():
    race, runners, odds = _fixture()
    off = engine.predict(copy.deepcopy(race), copy.deepcopy(runners), copy.deepcopy(odds), TODAY)
    h_off = _ticket_sha(off['tickets'])

    race2, runners2, odds2 = copy.deepcopy(race), copy.deepcopy(runners), copy.deepcopy(odds)
    on = engine.predict(race2, runners2, odds2, TODAY)
    h_before = _ticket_sha(on['tickets'])
    ev = _shadow_on(race2, runners2, on)
    assert isinstance(ev['render'], str) and ev['render']  # render は実際に走った
    assert _ticket_sha(on['tickets']) == h_before == h_off


def test_shadows_do_not_mutate_inputs_or_prediction():
    race, runners, odds = _fixture(8)
    res = engine.predict(race, runners, odds, TODAY)
    snap = copy.deepcopy((race, runners, res['tickets'], [x['no'] for x in res['order']], res.get('quad')))
    _shadow_on(race, runners, res)
    assert (race, runners, res['tickets'], [x['no'] for x in res['order']], res.get('quad')) == snap


def test_repredict_after_shadows_gives_same_tickets():
    """影を通した後の runners で予測し直しても券面は同じ（影が入力を通じて次の版を変えない）。"""
    race, runners, odds = _fixture(12)
    first = engine.predict(race, runners, odds, TODAY)
    _shadow_on(race, runners, first)
    again = engine.predict(race, runners, odds, TODAY)
    assert _ticket_sha(again['tickets']) == _ticket_sha(first['tickets'])
