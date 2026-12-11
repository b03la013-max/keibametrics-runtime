"""ばんえい司令部3 2026-12-11 非開催日研究（Drive q-1153）§3・§4：Freeze Receipt の指紋の作用域。
(A) formula_sha は constants() の列挙分だけを覆う → 全定数の constants_all_sha と実装一式の implementation_sha を別に記録。
(B) input_sha は card・水分・当該Rの feed だけ → source.build_horses の出力（NAR 履歴・騎手集計・race_name を含む）の derived_input_sha。
(D) feeds_present は日単位 → 当該Rの feeds_present_race、intake の FEED_ABSENT はそちらで判定。
いずれも記録のみ。formula_sha・input_sha の意味、対の照合、昇格判定、券面・30点上限は変えない。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import engine  # noqa: E402
import formula_ledger  # noqa: E402
import intake  # noqa: E402
import run  # noqa: E402
import tickets  # noqa: E402

CARD = [{'no': 1, 'name': 'A'}, {'no': 2, 'name': 'B'}]


def test_formula_sha_unchanged_but_all_constants_cover_missing(monkeypatch):
    b0 = formula_ledger.build()
    outside = set(b0['constants_outside_formula_sha'])
    for n in ('engine.SECOND_EVAL', 'engine.SECOND_P3_SAME_COUNT', 'engine.NEP_RULE', 'engine.MARKET_W_PLACE',
              'engine.MARKET_W_CLOSE', 'tickets.SINGLE_MODE', 'tickets.SINGLE_BUDGET', 'tickets.FORCE_TRIO_AXIS_STRUCTS'):
        assert n in outside
    monkeypatch.setattr(engine, 'NEP_RULE', 'TRIM')
    b1 = formula_ledger.build()
    assert b1['formula_sha'] == b0['formula_sha']                # 従来の作用域不足（意味は変えない）
    assert b1['constants_all_sha'] != b0['constants_all_sha']    # 新しい指紋で検知
    monkeypatch.setattr(tickets, 'SINGLE_BUDGET', {'A': (1, 1, 1)})
    assert formula_ledger.build()['constants_all_sha'] != b1['constants_all_sha']


def test_listed_constant_changes_both(monkeypatch):
    b0 = formula_ledger.build()
    monkeypatch.setattr(engine, 'MARKET_W', 0.5)
    b1 = formula_ledger.build()
    assert b1['formula_sha'] != b0['formula_sha'] and b1['constants_all_sha'] != b0['constants_all_sha']


def test_implementation_sha_tracks_source(monkeypatch):
    sha0, parts = formula_ledger.implementation_sha()
    assert set(parts) == set(formula_ledger.IMPLEMENTATION_MODULES) and all(parts.values())
    real = formula_ledger.inspect.getsource

    def fake(m):
        return real(m) + ('\n# changed' if getattr(m, '__name__', '') == 'source' else '')
    monkeypatch.setattr(formula_ledger.inspect, 'getsource', fake)
    sha1, _ = formula_ledger.implementation_sha()
    assert sha1 != sha0


def test_freeze_receipt_derived_input_and_race_feeds():
    feeds = {'kintaro': {'1': {'x': 1}}, 'keibabook': {'2': {'y': 1}}, 'sbo': {}}
    h1 = [{'no': 1, 'hist': [10, 9]}, {'no': 2, 'hist': [3]}]
    h2 = [{'no': 1, 'hist': [10, 8]}, {'no': 2, 'hist': [3]}]     # NAR 履歴だけが違う
    r1 = run.freeze_receipt('2026-12-12', '01', 1, CARD, 2.0, feeds, 1, horses=h1, race_name='C')
    r2 = run.freeze_receipt('2026-12-12', '01', 1, CARD, 2.0, feeds, 1, horses=h2, race_name='C')
    assert r1['input_sha'] == r2['input_sha']                    # 従来の input_sha は履歴の差を見ない
    assert r1['derived_input_sha'] != r2['derived_input_sha']
    assert r1['feeds_present_race'] == ['kintaro']               # keibabook は 2R だけ
    assert r1['formula_sha'] and r1['constants_all_sha'] and r1['implementation_sha']
    old = run.freeze_receipt('2026-12-12', '01', 1, CARD, 2.0, feeds, 1)      # 旧呼び出し：派生入力は None（補完しない）
    assert old['derived_input_sha'] is None and old['input_sha'] == r1['input_sha']


def test_key_order_stable_and_nan_safe():
    a = run.freeze_receipt('d', '01', 1, CARD, 2.0, {}, 1, horses=[{'a': 1, 'b': 2}])
    b = run.freeze_receipt('d', '01', 1, CARD, 2.0, {}, 1, horses=[{'b': 2, 'a': 1}])
    assert a['derived_input_sha'] == b['derived_input_sha']
    c = run.freeze_receipt('d', '01', 1, CARD, 2.0, {}, 1, horses=[{'b': 2, 'a': 1}, {'a': 1}])
    assert c['derived_input_sha'] != a['derived_input_sha']     # 並び（馬の順）は保持


def test_race_feeds_present_rules():
    assert run.race_feeds_present({'kintaro': {'3': {}}, 'sbo': {'1': {'t': 1}}, 'flat': 'x'}, 1) == ['sbo', 'flat']
    assert run.race_feeds_present(None, 1) == []


def test_intake_feed_absent_uses_race_level():
    rows = [{'no': 1}, {'no': 2}]
    base = {'race': {'no': 1}, 'moisture': 2.0, 'evaluation': {'rows': rows},
            'feeds_present': ['kintaro', 'keibabook', 'sbo']}
    old = intake.audit_race(base)
    assert 'FEED_ABSENT' not in old['sources']['keibabook']['race_flags']        # 古い記録：日単位のまま
    new = intake.audit_race(dict(base, feeds_present_race=['kintaro', 'sbo']))
    assert 'FEED_ABSENT' in new['sources']['keibabook']['race_flags']            # 当該Rに供給なし
    assert 'FEED_ABSENT' not in new['sources']['kintaro']['race_flags']
