import json
from runtime.local_autopilot import venue_improve as vi, auto_promote


def _rows(n, venue='KOC', good=True, start=1):
    out = []
    for i in range(n):
        d = '2026-12-%02d' % (start + i // 12)
        out.append({'day': d, 'key': f'{venue}_{i % 12 + 1:02d}',
                    'R54_60': (6000, 3000, i % 3 == 0, 60),
                    'W_PLUS_TOP2POP_60': (6000, 3000, i % 3 == 0, 60),
                    'MIX_P2BOX20': (6000, 4000 if good else 1000, i % 3 == 0, 60)})
    return out


def test_venue_adopt_and_active(tmp_path):
    rec = vi.decide(tmp_path, '2026-12-10', rows=_rows(72) + _rows(72, 'OOI', good=False))
    assert rec['KOC']['action'] == 'ADOPT' and rec['KOC']['candidate'] == 'C13-FORMAL-MIX-P2BOX20'
    assert rec['OOI']['action'] == 'KEEP'
    a = auto_promote.active_variant(tmp_path, '2026-12-11', venue='KOC')
    assert a['variant'] == 'MIX_P2BOX20' and a['scope_venue'] == 'KOC'
    assert auto_promote.active_variant(tmp_path, '2026-12-11', venue='OOI') is None or \
        auto_promote.active_variant(tmp_path, '2026-12-11', venue='OOI')['variant'] != 'MIX_P2BOX20'


def test_venue_needs_sample(tmp_path):
    assert vi.decide(tmp_path, '2026-12-03', rows=_rows(30))['KOC']['action'] == 'KEEP'


def test_venue_revert(tmp_path):
    vi.decide(tmp_path, '2026-12-10', rows=_rows(72))
    bad = _rows(72, good=False, start=11)
    rec = vi.decide(tmp_path, '2026-12-20', rows=_rows(72) + bad)
    assert rec['KOC']['action'] == 'REVERT'
    assert vi.active_for(tmp_path, '2026-12-21', 'KOC') is None


def test_disabled(tmp_path, monkeypatch):
    vi.decide(tmp_path, '2026-12-10', rows=_rows(72))
    monkeypatch.setenv('KM_LOCAL_VENUE_PROMOTION', '0')
    assert vi.active_for(tmp_path, '2026-12-11', 'KOC') is None


def test_ledger_md():
    led = {'day': 'd', 'races': [{'race': 'KOC_01', 'venue': 'KOC', 'race_no': 1, 'order': [6, 10, 7], 'invest': 6000,
                                  'payout': 0, 'pfs': 0.0, 'first_failure': 'PREDICTION_ROLE_P2',
                                  'proposals': [{'tier': 'P1', 'id': 'P1:ROLE_P2_MISS', 'families': ['MKTP2'], 'comparing': ['G1']}],
                                  'delivered': 'C24', 'venue_specific': False}]}
    m = vi.ledger_md(led)
    assert '高知1R' in m and 'ROLE_P2_MISS' in m and '比較中 1案' in m


def test_as_of_history_after_auto_promote(tmp_path):
    st = {'active': {'candidate': 'G8', 'variant': 'GEN:WPLUS:add=3', 'effective_from': '2026-11-30'},
          'history': [{'action': 'PROMOTE', 'candidate': 'C13', 'variant': 'MIX_P2BOX20', 'effective_from': '2026-11-22'},
                      {'action': 'OWNER_PROMOTE', 'candidate': 'C24', 'variant': 'W_PLUS_TOP2POP_60', 'effective_from': '2026-11-27'},
                      {'action': 'PROMOTE', 'candidate': 'G8', 'variant': 'GEN:WPLUS:add=3', 'effective_from': '2026-11-30'}],
          'owner_applied': ['C24-W-PLUS-TOP2POP-SAME-BUDGET@2026-11-27']}
    (tmp_path / 'auto_promotion.json').write_text(json.dumps(st))
    assert auto_promote.active_variant(tmp_path, '2026-11-29')['candidate'] == 'C24'
    assert auto_promote.active_variant(tmp_path, '2026-11-23')['candidate'] == 'C13'
    assert auto_promote.active_variant(tmp_path, '2026-11-30')['candidate'] == 'G8'
    assert auto_promote.active_variant(tmp_path, '2026-11-20') is None


def test_ledger_flags_incomplete():
    m = vi.ledger_md({'day': 'd', 'races': [], 'complete': False, 'reviews': 43, 'formal_races': 44, 'replay_mismatches': ['KOC_12']})
    assert '未完' in m and 'KOC_12' in m


def test_undelivered_rev2_is_shadowed(tmp_path):
    from runtime.local_autopilot import checkpoint10 as c10
    d = tmp_path / '2026-12-05'
    (d / 'formal' / 'rev2').mkdir(parents=True)
    for k, eff in (('KOC_01', None), ('KOC_02', 'rev2')):
        (d / 'formal' / f'{k}.summary.json').write_text(json.dumps({'status': 'SIGNED_FINAL', 'revision': 1}))
        (d / 'formal' / 'rev2' / f'{k}.summary.json').write_text(json.dumps({'status': 'SIGNED_FINAL', 'revision': 2}))
    q = {'races': {'KOC_01': {'formal': {'status': 'SIGNED_FINAL'}}, 'KOC_02': {'formal': {}, 'formal_effective': 'rev2'}}}
    (d / 'queue.json').write_text(json.dumps(q))
    assert c10.effective_dir(d, 'KOC_01').name == 'formal'      # queue says Rev1 delivered
    assert c10.effective_dir(d, 'KOC_02').name == 'rev2'
    moved = c10.repair_day(d)
    assert list(moved) == ['KOC_01'] and (d / 'formal' / 'rev2_shadow' / 'KOC_01.summary.json').exists()
    assert not (d / 'formal' / 'rev2' / 'KOC_01.summary.json').exists()
    assert (d / 'formal' / 'rev2' / 'KOC_02.summary.json').exists()


def test_budget_cut_is_not_a_replay_mismatch(tmp_path, monkeypatch):
    """12/10: B6_ALL30 cut the delivered 60 points to 30 from that day; comparing the official 30-point settlement with
    the 60-point replay flagged 30R as P0. With the budget in effect the ledger compares with the B6x replay."""
    from runtime.local_autopilot import formal_mix, race_diag
    day = '2026-12-10'
    d = tmp_path / day
    (d / 'review').mkdir(parents=True)
    (d / 'review' / 'KOC_01.review.json').write_text(json.dumps({'race_no': 1}))
    (d / 'review' / 'formal_eval.json').write_text(json.dumps({'races': [
        {'race': 'KOC_01', 'revision': 1, 'check10_vs_rev1': {'rev1': {'invest': 3000, 'payout': 870, 'pfs': 29.0}}}]}))
    champ = auto_promote.CHAMPION
    rows = [{'day': day, 'key': 'KOC_01', champ: (6000, 870, True, 60), 'B6x' + champ: (3000, 870, True, 30)}]
    monkeypatch.setattr(formal_mix, 'races', lambda root, since=None: rows)
    monkeypatch.setattr(race_diag, 'day', lambda root, day: {'races': {}})
    led = vi.race_ledger(tmp_path, day)
    assert led['replay_mismatches'] == ['KOC_01']          # no budget policy: the 60-point replay differs
    (tmp_path / 'auto_policy.json').write_text(json.dumps(
        {'budget': {'series': 'B6_ALL30', 'effective_from': day, 'adopted_on': '2026-12-09'}}))
    led = vi.race_ledger(tmp_path, day)
    assert led['replay_mismatches'] == []
    rows[0]['B6x' + champ] = (3000, 0, False, 30)          # a real difference under the budget is still flagged
    assert vi.race_ledger(tmp_path, day)['replay_mismatches'] == ['KOC_01']


def test_budget_reverted_same_evening_still_counts_for_that_day(tmp_path, monkeypatch):
    """12/25: B6_ALL30 (in effect 12/23-12/25) was reverted at 21:41 with effective_from 12/26; the ledger at 21:42
    read the current state (none) and flagged 38R as P0. The day's budget comes from the history."""
    from runtime.local_autopilot import formal_mix, race_diag, auto_policy
    day = '2026-12-25'
    d = tmp_path / day
    (d / 'review').mkdir(parents=True)
    (d / 'review' / 'KNZ_01.review.json').write_text(json.dumps({'race_no': 1}))
    (d / 'review' / 'formal_eval.json').write_text(json.dumps({'races': [
        {'race': 'KNZ_01', 'revision': 1, 'check10_vs_rev1': {'rev1': {'invest': 3000, 'payout': 0, 'pfs': 0.0}}}]}))
    champ = auto_promote.CHAMPION
    rows = [{'day': day, 'key': 'KNZ_01', champ: (6000, 0, False, 60), 'B6x' + champ: (3000, 0, False, 30)}]
    monkeypatch.setattr(formal_mix, 'races', lambda root, since=None: rows)
    monkeypatch.setattr(race_diag, 'day', lambda root, day: {'races': {}})
    st = {'budget': None, 'history': [
        {'kind': 'BUDGET', 'day': '2026-12-17', 'action': 'REVERT', 'series': 'B6_ALL30', 'effective_from': '2026-12-18'},
        {'kind': 'BUDGET', 'day': '2026-12-22', 'action': 'ADOPT', 'series': 'B6_ALL30', 'effective_from': '2026-12-23'},
        {'kind': 'BUDGET', 'day': '2026-12-25', 'action': 'REVERT', 'series': 'B6_ALL30', 'effective_from': '2026-12-26'}]}
    (tmp_path / 'auto_policy.json').write_text(json.dumps(st))
    assert vi.race_ledger(tmp_path, day)['replay_mismatches'] == []
    assert auto_policy.active_on(st, 'budget', '2026-12-26') is None
    assert auto_policy.active_on(st, 'budget', '2026-12-20') is None
    assert auto_policy.active_on(st, 'budget', '2026-12-24')['series'] == 'B6_ALL30'
