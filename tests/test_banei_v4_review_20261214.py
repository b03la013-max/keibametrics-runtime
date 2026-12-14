"""2026-12-14 反省会（KAG-BAN Purple 自動裁定）: 見分ける力の無い Red 規則の不採用と、効いていない影の候補の不採用。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import governance  # noqa: E402
import registry  # noqa: E402


def _rec():
    rows = [{'no': 1, 'pop': 1, 'role_w': True, 'role_p2': True, 'win_score': 10.0, 'jockey': 'A', 'bta_evidence': 'STABLE', 'nar_starts': 5},
            {'no': 2, 'pop': 2, 'role_w': True, 'role_p2': True, 'win_score': 5.0, 'jockey': 'B', 'bta_evidence': 'STABLE', 'nar_starts': 5},
            {'no': 3, 'pop': 3, 'role_p3': True, 'win_score': 1.0, 'jockey': 'C', 'bta_evidence': 'STABLE', 'nar_starts': 5}]
    return {'evaluation': {'rows': rows, 'honmei': 1}, 'tickets': {'exact': [[1, 2, 3]], 'trio': [[1, 2, 3]], 'universe': {'exact': 6}},
            'feeds_present': ['kintaro', 'sbo', 'keibabook'], 'moisture': 2.0}


def test_retired_rules_new_version_and_not_raised():
    assert governance.RULES_AT == governance.RULES_HISTORY[-1][0] == '2026-12-14T23:30:00+09:00'
    assert set(governance.RETIRED) == {'C1_MULTI_W_SINGLE_HEAD', 'C3_HUB_ALL_TRIO'}
    for cid, d in governance.RETIRED.items():
        assert cid in governance.RED                               # 定義は残す（過去の記録の読み方）
        assert 'KAG-BAN Purple 自動裁定' in d['reason'] and '倍率 1.01' in d['reason']
    g = governance.pre_race(_rec())                                # W2頭・頭1頭・三連複が全て◎を含む＝旧版なら C1・C3 が出る
    ids = {c['id'] for c in g['challenges']}
    assert not ids & set(governance.RETIRED) and g['rules_at'] == governance.RULES_AT and g['production_changed'] is False


def test_old_records_still_counted_and_marked():
    old = {'ffl': 'EXACT', 'cause': 'C4', 'checked': [{'id': 'C1_MULTI_W_SINGLE_HEAD', 'layer': 'RED-4', 'confirmed': True}],
           'any_challenge': True, 'failed': True}
    s = governance.summary([{'governance': old}])
    d = s['challenges']['C1_MULTI_W_SINGLE_HEAD']
    assert d['n'] == 1 and d['confirmed'] == 1 and d['retired_at'].startswith('2026-12-14')   # 過去の記録は書き換えず数える


def test_nep_trim_rejected_keeps_record(tmp_path):
    reg = registry.load(tmp_path)
    if 'NEP_TRIM' not in reg['candidates']:
        return
    reg['candidates']['NEP_TRIM']['status'] = 'SHADOW'
    registry.save(tmp_path, reg)
    r = registry.load(tmp_path)
    c = r['candidates']['NEP_TRIM']
    assert c['status'] == 'REJECTED' and 'KAG-BAN Purple 自動裁定' in c['decision_reason'] and c['config']
    assert '36R 中 35R' in c['decision_reason']
    assert r['production']['config'] == reg['production']['config']          # 本番は変えない
