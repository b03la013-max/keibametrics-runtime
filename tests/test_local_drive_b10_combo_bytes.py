"""B10（Drive 精読 2026-12-29 の実稼働確認）：12/28 の大井1R は16頭立ての三連単の人気順一覧（約7MB）が共通の 3MB の読み取り上限で
途中で切れ、INVALID（表の閉じタグなし・0行）で保存された。証拠の取得だけ上限を上げる。予想の情報源の取得（get）は 3MB のまま。"""
import io
import urllib.request

from runtime.local_autopilot import combo_odds as co
from runtime.local_autopilot import rakuten as rk
from tests.test_local_drive_b10_n461 import FakeClient


class LargeClient(FakeClient):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.limits = []

    def get_large(self, path, max_bytes):
        self.limits.append((path.split('/')[2], max_bytes))
        return self.get(path)


def test_fetch_uses_the_larger_limit_per_kind():
    c = LargeClient()
    co.fetch(c, '202612282320150101')
    assert dict(c.limits) == co.MAX_BYTES
    assert co.MAX_BYTES['sanrentan'] >= 8_000_000                     # 16頭立て 3,360行（約7MB）が入る


def test_clients_without_get_large_still_work():
    c = FakeClient()
    res = co.fetch(c, '202612282320150101')
    assert len(c.calls) == 3 and set(res['kinds']) == {'sanrentan', 'sanrenfuku', 'umatan'}


def test_rakuten_client_read_limits(tmp_path, monkeypatch):
    seen = []

    class Resp(io.BytesIO):
        status = 200

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def read(self, n=-1):
            seen.append(n)
            return b'x'

    monkeypatch.setattr(urllib.request, 'urlopen', lambda req, timeout=0: Resp())
    c = rk.Client(tmp_path / 's.json')
    c.delay = 0
    monkeypatch.setattr(c, '_allowed', lambda p: True)
    c.get('/odds/sanrentan/RACEID/1')
    c.get_large('/odds/sanrentan/RACEID/1', 9_000_000)
    assert seen == [3_000_000, 9_000_000]                            # 予想の取得は従来の上限のまま
