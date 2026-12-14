"""Owner 2026-12-14「３足す」(OD-LOCAL-20261210-PROMOTE-SIGNIF): promotion / budget adoption from 2026-12-15
also needs the 90% paired bootstrap interval of the PFS difference above 0."""
import json
from pathlib import Path

import pytest

from runtime.local_autopilot import auto_policy, auto_promote as ap
from test_local_auto_promote import _row, _rows


@pytest.fixture(autouse=True)
def _no_owner_promotions(monkeypatch):
    monkeypatch.setattr(ap, 'OWNER_PROMOTIONS', [])


def test_decision_recorded():
    d = json.loads(Path('profiles/KM_LOCAL_OWNER_DECISION_20261214_PROMOTE_SIGNIF.json').read_text())
    assert d['decision_id'] == 'OD-LOCAL-20261210-PROMOTE-SIGNIF' and d['effective_from'] == ap.SIGNIF_FROM
    assert ap.SIGNIF_FROM == auto_policy.SIGNIF_FROM == '2026-12-15'


def test_noisy_small_lead_not_promoted_from_signif_date(tmp_path):
    # small lead with large race-to-race noise: every old check passes but the interval crosses 0
    rows = []
    for i in range(120):   # champion pays on races i%3==0, candidate (+4%) on other races i%3==1
        ch, ca = (12000 if i % 3 == 0 else 0), (12500 if i % 3 == 1 else 0)
        rows.append(_row(f"{('OHI', 'KSM')[i % 2]}_{i % 12 + 1:02d}", (6000, ch, ch > 0, 60), (6000, ca, ca > 0, 60)))
    old = ap.decide(tmp_path, '2026-12-14', rows_fn=lambda r, s: rows)
    assert old['action'] == 'PROMOTE'                       # rule before the Owner decision
    p = tmp_path / 'b'; p.mkdir()
    new = ap.decide(p, '2026-12-15', rows_fn=lambda r, s: rows)
    e = new['evaluated']['C13-FORMAL-MIX-P2BOX20']
    assert e['checks']['significant_ci90'] is False and not e['passes']
    assert new['action'] == 'KEEP_CHAMPION'
    assert e['stats']['ci90'][0] <= 0


def test_clear_lead_still_promoted(tmp_path):
    rows = _rows(120, [0, 3000, 9000], [3000, 6000, 12000])
    rec = ap.decide(tmp_path, '2026-12-15', rows_fn=lambda r, s: rows)
    assert rec['action'] == 'PROMOTE'
    assert rec['evaluated']['C13-FORMAL-MIX-P2BOX20']['checks']['significant_ci90'] is True


def test_significance_check_fails_closed():
    assert ap.significance_check([], 'A', 'B', 'x') is False
    assert ap.significance_check([], 'A', 'B', 'x', {'ci90': [-1.0, 5.0]}) is False
    assert ap.significance_check([], 'A', 'B', 'x', {'ci90': [0.5, 5.0]}) is True


def _brows(n, b2):
    out = []
    for i in range(n):
        v = ['URA', 'FUN', 'OOI'][i % 3]
        b0 = (6000, 3000)
        out.append({'day': '2026-12-%02d' % (1 + i % 28), 'key': f'{v}_{i:02d}', 'phase': 'forward',
                    'B0_DELIVERED': b0, 'B2_GAP_HALF': b2(i), 'B4_ANY_HALF': b0, 'B5_ALL20': b0, 'B6_ALL30': b0})
    return out


def test_budget_adoption_needs_interval(tmp_path):
    noisy = _brows(120, lambda i: (3000, 60000) if i % 40 == 0 else (3000, 0))   # PFS lead carried by 3 races
    rec = auto_policy.decide_budget(tmp_path, '2026-12-28', noisy)
    assert rec['evaluated']['B2_GAP_HALF']['checks']['significant_ci90'] is False and rec['action'] == 'KEEP'
    p = tmp_path / 'b'; p.mkdir()
    steady = _brows(120, lambda i: (3000, 2500))
    assert auto_policy.decide_budget(p, '2026-12-28', steady)['action'] == 'ADOPT'
