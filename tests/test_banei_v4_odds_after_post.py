"""n505（Drive HQ3_LOCAL_CP057 l71 の読み替え）：ばんえいの組合せオッズが発走以降に届いていないかの判定（証拠のみ）."""
from runtime.banei_autopilot import review

POST = '2026-12-28T16:15:00+09:00'


def od(fetched, **audit):
    return {'post': POST, 'fetched_at': fetched, 'sanrenfuku': {}, 'sanrentan': {}, 'audit': audit}


def test_before_post_is_usable():
    assert review.odds_after_post(od('2026-12-28T16:09:40+09:00')) is False
    assert review.odds_after_post(od('2026-12-28T16:09:40+09:00', sanrentan={
        'requested_at': '2026-12-28T16:07:00+09:00', 'received_at': '2026-12-28T16:08:02+09:00'})) is False
    assert review.odds_after_post(None) is False


def test_after_post_flagged():
    assert review.odds_after_post(od('2026-12-28T16:15:00+09:00')) is True               # 旧形式：保存時刻が発走ちょうど
    assert review.odds_after_post(od('2026-12-28T16:14:00+09:00', sanrentan={            # 新形式：券種ごとの受信
        'requested_at': '2026-12-28T16:14:20+09:00', 'received_at': '2026-12-28T16:15:22+09:00'})) is True


def test_unverifiable_time():
    assert review.odds_after_post(od('2026-12-28T16:09:40')) is None                      # 時差なし
    assert review.odds_after_post({'post': POST}) is None                                  # 保存時刻なし
    assert review.odds_after_post(od('2026-12-28T16:09:40+09:00', sanrentan={
        'requested_at': '2026-12-28T16:09:00+09:00', 'received_at': '2026-12-28T16:08:00+09:00'})) is None


def test_fetch_odds_records_received_per_kind(tmp_path, monkeypatch):
    from datetime import datetime, timedelta, timezone
    from runtime.banei_autopilot import run
    t = [datetime(2026, 12, 28, 16, 5, tzinfo=timezone(timedelta(hours=9)))]

    def now():
        return t[0]

    class C:
        def get(self, path):
            t[0] += timedelta(seconds=62)
            return '<html><table><tbody class="rank"></tbody></table></html>'

    class R:
        client = C()

    monkeypatch.setattr(run, 'now_jst', now)
    monkeypatch.setattr(run, '_has_exacta', lambda *a: False)
    q = {'races': {'01': {'rid': 'X', 'post': POST, 'state': 'PREDICTION_COMPLETE'}}}
    run.fetch_odds(R(), q, '01', tmp_path)
    import json
    d = json.loads((tmp_path / 'R01.odds.json').read_text())
    a = d['audit']
    assert a['sanrenfuku']['received_at'] == '2026-12-28T16:06:02+09:00'
    assert a['sanrentan']['requested_at'] == '2026-12-28T16:06:02+09:00'
    assert a['sanrentan']['received_at'] == '2026-12-28T16:07:04+09:00'
    assert review.odds_after_post(d) is False
