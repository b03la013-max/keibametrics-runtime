"""2026-12-30 反省会（KAG-BAN Purple 自動裁定）: 効いていない影の候補 HONMEI_NO_BAN の不採用（記録は残す・本番は不変）。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import registry  # noqa: E402


def test_honmei_no_ban_rejected_keeps_record(tmp_path):
    reg = registry.load(tmp_path)
    if 'HONMEI_NO_BAN' not in reg['candidates']:
        return
    reg['candidates']['HONMEI_NO_BAN']['status'] = 'SHADOW'
    registry.save(tmp_path, reg)
    r = registry.load(tmp_path)
    c = r['candidates']['HONMEI_NO_BAN']
    assert c['status'] == 'REJECTED' and c['config']                      # 設定は消さない
    assert 'KAG-BAN Purple 自動裁定' in c['decision_reason'] and '35R 中 33R' in c['decision_reason']
    assert c['decided_at'] == '2026-12-30T23:30+09:00'
    assert r['production']['config'] == reg['production']['config']        # 本番は変えない
    ev = [h for h in r['history'] if h.get('candidate') == 'HONMEI_NO_BAN' and h['event'] == 'OWNER_REJECTED']
    assert len(ev) >= 1                                                    # 履歴に記録（消さない）


def test_decision_does_not_touch_other_candidates(tmp_path):
    reg = registry.load(tmp_path)
    for cid in ('BENTER_CL', 'COMP_W_RIDGE', 'BENTER_CL_RIDGE'):
        if cid in reg['candidates']:
            assert reg['candidates'][cid]['status'] in ('SHADOW', 'PROMOTED', 'PRODUCTION')
    assert set(registry.OWNER_DECISIONS) >= {'NEP_TRIM', 'HONMEI_NO_BAN'}
