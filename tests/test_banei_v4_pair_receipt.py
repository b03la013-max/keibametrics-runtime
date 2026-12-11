"""ばんえい司令部3 2026-12-10 非開催日研究（Drive q-1151）§5：strict_forward_summary は BASE 行と候補行を別々に検査し、
対としての同一レース・同一有効Rev・同一凍結・算式の版・発走前入力・重複を照合しない。対の Receipt を別に記録する（記録のみ。
counts_forward・STRICT・昇格判定は不変）。司令部の合成14例（正常、オフセット違い、発走同時、時刻欠測、設定不一致、別凍結、別Rev、
別入力、入力なし、別数式、数式なし、別Race、原本未認証、重複）を再現する。原本未認証は外部の責務で、ここでは検出しない。"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import registry  # noqa: E402

SHA = 'abc'
REG = '2026-12-05T20:00:00+09:00'
FZ = '2026-12-06T13:50:00+09:00'
X = {'day': '2026-12-06', 'key': '01', 'revision': 1, 'post': '2026-12-06T14:00:00+09:00'}


def _row(**kw):
    r = {'frozen_at': FZ, 'config_sha': SHA, 'race_id': '2026-12-06:01', 'shadow_revision': 1,
         'formula_sha': 'f1', 'input_sha': 'i1'}
    r.update(kw)
    return r


def _judge(b, c, x=X, seen=None):
    strict = not registry.strict_forward_reasons(x, c, SHA, REG) and not registry.strict_forward_reasons(x, b, SHA, REG)
    receipt = strict and not registry.pair_receipt_reasons(b, c, x, seen if seen is not None else set())
    return strict, receipt


def test_synthetic_14_cases():
    dup_seen = {'2026-12-06:01'}
    cases = {  # 名前: (b, c, x, seen, 期待 STRICT, 期待 Receipt)
        'normal': (_row(), _row(), X, None, True, True),
        'utc_offset_same_instant': (_row(), _row(frozen_at='2026-12-06T04:50:00+00:00'), X, None, True, True),
        'post_equals_freeze': (_row(frozen_at=X['post']), _row(frozen_at=X['post']), X, None, False, False),
        'no_freeze': (_row(frozen_at=None), _row(frozen_at=None), X, None, False, False),
        'config_mismatch': (_row(), _row(config_sha='zzz'), X, None, False, False),
        'different_freeze': (_row(), _row(frozen_at='2026-12-06T13:40:00+09:00'), X, None, True, False),
        'different_rev': (_row(), _row(shadow_revision=2), X, None, True, False),
        'different_input': (_row(), _row(input_sha='i2'), X, None, True, False),
        'no_input': (_row(input_sha=None), _row(input_sha=None), X, None, True, False),
        'different_formula': (_row(), _row(formula_sha='f2'), X, None, True, False),
        'no_formula': (_row(formula_sha=None), _row(formula_sha=None), X, None, True, False),
        'different_race': (_row(), _row(race_id='2026-12-06:02'), X, None, True, False),
        'original_unauthenticated': (_row(), _row(), X, None, True, True),   # 外部の責務：ここでは検出しない
        'duplicate': (_row(), _row(), X, dup_seen, True, False),
    }
    got = {k: _judge(b, c, x, s) for k, (b, c, x, s, _, _) in cases.items()}
    exp = {k: (v[4], v[5]) for k, v in cases.items()}
    assert got == exp
    narrow_only = sum(1 for k in cases if got[k][0] and not got[k][1])
    assert narrow_only == 8          # 現行の狭い STRICT を通るが対の Receipt で未認証（原本認証を外部に残すので司令部の 9/14 より1少ない）


def test_reason_names():
    why = registry.pair_receipt_reasons(_row(formula_sha=None), _row(input_sha='i9', frozen_at='2026-12-06T13:00:00+09:00'), X, set())
    assert set(why) == {'no_formula_sha', 'input_mismatch', 'frozen_mismatch'}
    why = registry.pair_receipt_reasons(_row(race_id='2026-12-06:05'), _row(race_id='2026-12-06:05'), X, set())
    assert why == ['race_mismatch']                              # 行どうしは一致でも、比較に入ったレースと違う
    assert registry.pair_receipt_reasons({}, {}, {}, None) == ['no_race_id', 'no_race_binding', 'no_rev_binding',
                                                               'no_formula_sha', 'no_input_sha']


def test_summary_counts_receipt_inside_strict_only(monkeypatch):
    import challengers
    cfg = {'patch': {}}
    cand = {'config': cfg, 'registered': REG}
    csha, bsha = challengers.config_sha(cfg), challengers.config_sha({})
    P3 = []
    for i in range(6):
        x = dict(X, key=f'{i:02d}')
        b = _row(config_sha=bsha, race_id=f"2026-12-06:{i:02d}")
        c = _row(config_sha=csha, race_id=f"2026-12-06:{i:02d}")
        if i == 1:
            b, c = dict(b, formula_sha=None), dict(c, formula_sha=None)       # 12/10 以前の影：算式の指紋なし
        if i == 2:
            c = dict(c, config_sha=None)                                    # LEGACY：Receipt の対象外
        P3.append((b, c, x))
    P3.append(P3[0])                                                        # 同じレースの重複
    r = registry.strict_forward_summary(P3, cand, {})
    assert r['strict_forward_n'] == 6 and r['legacy_forward_n'] == 1
    assert r['pair_receipt_n'] == 4
    assert r['pair_receipt_reasons'] == {'no_formula_sha': 1, 'duplicate': 1}


def test_review_rows_carry_receipt_fields(tmp_path):
    import review
    sh = {'frozen_at': FZ, 'race_id': '2026-12-06:01', 'revision': 1, 'formula_sha': 'f1', 'input_sha': 'i1',
          'candidates': {'BASE': {'win_order': [1, 2, 3], 'place_order': [1, 2, 3], 'trio': [], 'exact': [], 'honmei': 1,
                                  'points': 0, 'config_sha': SHA}}}
    (tmp_path / 'R01.shadow.json').write_text(json.dumps(sh))
    m = review.shadow_metrics(tmp_path, '01', '', {'order': [1, 2, 3], 'payouts': {}}, {})
    assert {k: m['BASE'][k] for k in ('race_id', 'shadow_revision', 'formula_sha', 'input_sha')} == \
        {'race_id': '2026-12-06:01', 'shadow_revision': 1, 'formula_sha': 'f1', 'input_sha': 'i1'}


def test_freeze_receipt_is_deterministic_and_never_raises():
    import run
    a = run.freeze_receipt('2026-12-12', '01', 1, {'r': 1}, 1.5, {'sbo': {'1': {'t': 1}, '2': {'t': 2}}}, 1)
    b = run.freeze_receipt('2026-12-12', '01', 1, {'r': 1}, 1.5, {'sbo': {'1': {'t': 1}, '2': {'t': 9}}}, 1)
    c = run.freeze_receipt('2026-12-12', '01', 1, {'r': 1}, 1.6, {'sbo': {'1': {'t': 1}}}, 1)
    assert a['race_id'] == '2026-12-12:01' and a['revision'] == 1
    assert a['input_sha'] == b['input_sha'] != c['input_sha']             # 他のレースの入力は指紋に入らない
    assert a['formula_sha'] and len(a['formula_sha']) == 64
    bad = run.freeze_receipt('d', 'k', 2, object(), None, {'x': object()}, 3)
    assert bad['race_id'] == 'd:k' and {'race_id', 'revision', 'formula_sha', 'input_sha'} <= set(bad)
    assert bad['derived_input_sha'] is None     # 12/11 q-1153 で作用域の項目を追加（記録のみ）


def test_status_md_shows_pair_receipt_table(tmp_path):
    reg = {'production': {'version': 'v', 'id': 'BASE'}, 'candidates': {'AXIS2': {'what': 'x'}}, 'history': []}
    registry._status_md(tmp_path, reg, {'AXIS2': {'n': 96, 'strict_forward_n': 40, 'legacy_forward_n': 56,
                                                  'legacy_reasons': {'cand:no_frozen_at': 56},
                                                  'pair_receipt_n': 0, 'pair_receipt_reasons': {'no_formula_sha': 40}}})
    md = (tmp_path / 'improvement_status.md').read_text()
    assert '対の Receipt' in md and '| AXIS2 | 40 | 0 | no_formula_sha 40 |' in md
