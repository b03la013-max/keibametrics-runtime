"""GAP n426: record-only audit of champion tickets displaced by an auto-promoted added-head variant."""
from runtime.local_autopilot import auto_promote as ap
from runtime.local_autopilot import formal_mix


def _t(bt, sel, tier='CORE'):
    return {'bet_type': bt, 'selection': [str(x) for x in sel], 'stake': 100, 'mec_tier': tier}


def test_tail_drop_in_mec_order_is_flagged_as_priority_inversion():
    # MEC order: a low-priority TAIL first, a high-priority CORE trifecta last
    champ = [_t('TRIFECTA', [5, 6, 7], 'TAIL'), _t('EXACTA', [1, 2]), _t('TRIFECTA', [1, 2, 3])]
    promoted = [champ[0], champ[1], {'bet_type': 'EXACTA', 'selection': ['8', '1'], 'stake': 100}]
    a = ap.displaced_audit(champ, promoted, ['1', '2', '3', '4', '5', '6', '7', '8'])
    assert a['displaced_n'] == 1 and a['trifecta_displaced_n'] == 1 and a['core_displaced_n'] == 1
    d = a['displaced'][0]
    assert d['selection'] == ['1', '2', '3'] and d['mec_pos'] == 2 and d['priority_pos'] == 1
    assert d['kept_below_n'] == 1 and a['inverted_n'] == 1   # the TAIL 5-6-7 (priority 2) was kept instead


def test_no_displacement_and_unchanged_tickets():
    champ = [_t('TRIFECTA', [1, 2, 3]), _t('TRIO', [1, 2, 3])]
    a = ap.displaced_audit(champ, list(champ), ['1', '2', '3'])
    assert a['displaced_n'] == 0 and a['inverted_n'] == 0 and a['displaced'] == []


def test_apply_to_cap_records_audit_without_changing_tickets(monkeypatch):
    signed = [_t('TRIFECTA', [a, b, c]) for a in (1, 2) for b in (1, 2, 3) for c in (1, 2, 3, 4) if len({a, b, c}) == 3]
    capped = {'max_tickets': 60, 'tickets': signed, 'kept_count': len(signed), 'kept_investment': 100 * len(signed)}
    roles = {'1': ['W', 'P2'], '2': ['W', 'P2'], '3': ['P2'], '4': ['P3']}
    monkeypatch.setattr(formal_mix, 'variant_of', lambda s, v: [('EXACTA', [4, 1])] + [
        (t['bet_type'], [int(x) for x in t['selection']]) for t in signed[:-1]])
    new = ap.apply_to_cap(capped, ['1', '2', '3', '4'], roles, signed, [], {'candidate': 'X', 'variant': 'V'})
    au = new['displaced_audit']
    assert au['displaced_n'] == 1 and au['displaced'][0]['selection'] == signed[-1]['selection']
    assert len(new['tickets']) == len(signed) and new['champion_r54_60_tickets'] == signed


def test_audit_error_never_blocks(monkeypatch):
    monkeypatch.setattr(ap, 'displaced_audit', lambda *a: 1 / 0)
    monkeypatch.setattr(formal_mix, 'variant_of', lambda s, v: [('TRIO', [1, 2, 3])])
    capped = {'tickets': [_t('TRIO', [1, 2, 3])]}
    new = ap.apply_to_cap(capped, ['1', '2', '3'], {}, capped['tickets'], [], {'candidate': 'X', 'variant': 'V'})
    assert new['displaced_audit'] == {'error': 'ZeroDivisionError'} and len(new['tickets']) == 1
