import json

from runtime.local_autopilot import checkpoint10 as c10


def test_roles_and_ticket_diff():
    r = c10._roles_from_ranking(list(range(1, 12)))
    assert r['W'] == {'1', '2', '3'} and len(r['P3']) == 9
    old = [{'bet_type': 'TRIO', 'selection': [1, 2, 3]}, {'bet_type': 'EXACTA', 'selection': [1, 2]}]
    new = [{'bet_type': 'TRIO', 'selection': [1, 2, 3]}, {'bet_type': 'EXACTA', 'selection': [2, 1]}]
    d = c10.ticket_diff(old, new)
    assert d['added'] == [('EXACTA', '2-1')] and d['removed'] == [('EXACTA', '1-2')]


def test_effective_dir_prefers_signed_rev2(tmp_path):
    f = tmp_path / 'formal'
    (f / 'rev2').mkdir(parents=True)
    (f / 'OHI_01.summary.json').write_text('{"status": "SIGNED_FINAL"}')
    assert c10.effective_dir(tmp_path, 'OHI_01') == f
    (f / 'rev2' / 'OHI_01.summary.json').write_text(json.dumps({'status': 'HOLD'}))
    assert c10.effective_dir(tmp_path, 'OHI_01') == f            # a held Revision 2 never replaces Revision 1
    (f / 'rev2' / 'OHI_01.summary.json').write_text(json.dumps({'status': 'SIGNED_FINAL'}))
    assert c10.effective_dir(tmp_path, 'OHI_01') == f / 'rev2'


def test_stage_role_diff_uses_the_ranking_before_the_external_layer():
    # Rev1's delivered ranking (with EXT) has 4 in W; before EXT it equals the T-10 ranking -> SAME, yet ROLE_SET_CHANGE fires
    new = ['1', '2', '3', '4', '5', '6', '7', '8', '9']
    assert c10.stage_role_diff(['3', '2', '1', '4', '5', '6', '9', '8', '7', '10'], new) == {'status': 'SAME', 'role_diff': {}}
    d = c10.stage_role_diff(['1', '2', '4', '3', '5', '6', '7', '8', '9'], new)
    assert d['status'] == 'CHANGED' and d['role_diff'] == {'W': {'in': ['3'], 'out': ['4']}}
    assert c10.stage_role_diff(None, new) == {'status': 'UNKNOWN_NO_BASE_RANKING'}
    for bad in ([], None, ['1', '1', '2'], ['1', '2', '99']):       # not a role change (n387)
        assert c10.stage_role_diff(new, bad) == {'status': 'UNKNOWN_INVALID_RANKING'}
    assert c10.stage_role_diff(['1', '2', '3', '4', '5'], ['1', '2', '4', '5'])['status'] == 'CHANGED'   # a scratch still compares
