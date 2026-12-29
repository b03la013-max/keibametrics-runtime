"""Drive HQ3_LOCAL_CP063 L80（2026-12-28, n509）：配信済みのまま結果照会を使い切った RESULT_UNAVAILABLE のレースを
日次監査の P0 に出す（中止＝全額返還か結果未取得かの区別がついていない。記録のみ）。"""
import json

from runtime.local_autopilot import daily_audit as da


def _day(tmp_path, races):
    d = tmp_path / '2026-12-27'
    (d / 'formal').mkdir(parents=True)
    (d / 'queue.json').write_text(json.dumps({'races': races}))
    (d / 'autopilot_log.txt').write_text('')
    return d


SENT = {'status': 'SIGNED_FINAL', 'delivery': {'USER_DELIVERY_SENT': '2026-12-27T05:28:25Z', 'READBACK_VERIFIED': True}}


def test_delivered_result_unavailable_is_p0(tmp_path):
    a = da.audit(_day(tmp_path, {'KNZ_05': {'status': 'RESULT_UNAVAILABLE', 'result_attempts': 8,
                                            'post_current': '2026-12-27T14:40:00+09:00', 'formal': SENT}}))
    assert [x['kind'] for x in a['p0']] == ['配信済みで結果未取得（中止か未確認）']
    assert a['p0'][0]['race'] == 'KNZ_05' and '8回' in a['p0'][0]['detail']
    assert a['settled'] == 0 and '配信済みで結果未取得' in da.md(a)


def test_abandoned_not_delivered_and_no_bet_are_quiet(tmp_path):
    races = {
        'KNZ_01': {'status': 'ABANDONED', 'abandoned': {'refund': 'ALL'}, 'formal': SENT},           # 中止を確認済み
        'KNZ_02': {'status': 'RESULT_UNAVAILABLE', 'abandoned': {'refund': 'ALL'}, 'formal': SENT},  # 返還の記録あり
        'KNZ_03': {'status': 'RESULT_UNAVAILABLE', 'formal': {}},                                     # 未配信
        'KNZ_04': {'status': 'RESULT_UNAVAILABLE', 'formal': dict(SENT, no_bet=True)},               # 見送り
    }
    assert da.audit(_day(tmp_path, races))['p0'] == []
