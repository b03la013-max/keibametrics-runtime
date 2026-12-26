"""GAP n470 (record only): an auto-promoted GEN variant that falls back to R54_60 is visible in the cap record."""
import itertools

from runtime.local_autopilot import auto_promote as ap
from runtime.local_autopilot import formal_mix as fm


def _payload(variant='GEN:STATRANK:v=1', stat=None):
    horses = list(range(1, 10))
    ranking = [str(h) for h in horses]
    cards = [{'bet_type': 'EXACTA', 'selection': list(p), 'stake': 100, 'mec_tier': 'CORE'}
             for p in itertools.permutations(ranking, 2)]
    return dict(capped={'tickets': cards[:60], 'kept_count': 60, 'kept_investment': 6000},
                ranking=ranking, roles={i: (['W'] if int(i) <= 3 else []) + ['P2', 'P3'] for i in ranking},
                signed_tickets=cards, market_order=horses,
                promo={'candidate': 'C38-STATRANK-BENTER-60', 'variant': variant},
                abl_src={'stat': {'both': horses, 'own': horses[::-1]} if stat is None else stat})


def test_generator_exception_falls_back_to_r54_and_is_recorded(monkeypatch):
    p = _payload()
    ref = fm._fixed_variants({'ranking': p['ranking'], 'roles': p['roles'], 'tickets': p['capped']['tickets'],
                              'signed_final_tickets': p['signed_tickets'], '_market_order': p['market_order']})['R54_60']

    def boom(*a, **k):
        raise RuntimeError('engine')
    monkeypatch.setattr(fm, 'gen_variant', boom)
    new = ap.apply_to_cap(**p)
    au = new['promotion_generator_audit']
    assert au['executed'] is False and au['fallback'] == 'exception' and au['error'] == 'RuntimeError'
    assert au['equal_to_r54'] is True
    assert [(t['bet_type'], [int(x) for x in t['selection']]) for t in new['tickets']] == [(b, list(s)) for b, s in ref]
    assert new['auto_promotion']['variant'] == 'GEN:STATRANK:v=1'   # label kept as before (record only)


def test_tickets_unchanged_versus_old_variant_of():
    for v in ('GEN:STATRANK:v=0', 'GEN:STATRANK:v=1'):
        p = _payload(v)
        new = ap.apply_to_cap(**p)
        summ = {'ranking': p['ranking'], 'roles': p['roles'], 'tickets': p['capped']['tickets'],
                'signed_final_tickets': p['signed_tickets'], '_market_order': p['market_order'], '_krs': fm.krs_view(None),
                '_abl_src': p['abl_src'], '_stat': p['abl_src']['stat'], '_statpl': None, '_paper_aki': {}, '_statwin': {},
                '_jracls': None, '_narcls': None}
        old = fm.variant_of(summ, v)
        assert [(t['bet_type'], [int(x) for x in t['selection']]) for t in new['tickets']] == [(b, list(s)) for b, s in old]
        au = new['promotion_generator_audit']
        assert au['executed'] is True and au['stat_roster_ok'] is True and au['error'] is None


def test_missing_stat_order_is_a_silent_fallback_now_flagged():
    new = ap.apply_to_cap(**_payload(stat={}))
    au = new['promotion_generator_audit']
    assert au['fallback'] == 'stat_missing' and au['executed'] is False and au['stat_roster_ok'] is False


def test_bad_roster_is_reported_not_enforced():
    new = ap.apply_to_cap(**_payload(stat={'both': [1] * 9, 'own': list(range(1, 10))}))
    au = new['promotion_generator_audit']
    assert au['stat_roster_ok'] is False and au['stat_n'] == 9 and len(new['tickets']) > 0


def test_fixed_variant_has_no_generator_audit(monkeypatch):
    monkeypatch.setattr(fm, 'variant_of', lambda s, v: [('EXACTA', [1, 2])])
    new = ap.apply_to_cap(**_payload(variant='R54_60'))
    assert 'promotion_generator_audit' not in new


def test_audit_failure_keeps_generated_tickets(monkeypatch):
    """GUARD03 (Drive 12/27): the audit raising must not drop the tickets the generator already produced."""
    p = _payload('GEN:STATRANK:v=1')
    ref = ap.apply_to_cap(**_payload('GEN:STATRANK:v=1'))['tickets']

    def boom(*a, **k):
        raise KeyError('audit')
    monkeypatch.setattr(ap, 'generator_audit', boom)
    new = ap.apply_to_cap(**p)
    assert new['tickets'] == ref
    au = new['promotion_generator_audit']
    assert au['audit_error'] == 'KeyError' and au['fallback'] == 'unaudited' and au['executed'] is None
