"""Owner 2026-12-19「足す」(OD-LOCAL-20261219-PROMOTE-LOOKS): promotion from 2026-12-20 also needs the race-day-block
lower bound of the PFS difference at 5% / 17 above 0."""
import json
from pathlib import Path

import pytest

from runtime.local_autopilot import auto_promote as ap, multiplicity as mp
from test_local_auto_promote import _row

C13 = 'C13-FORMAL-MIX-P2BOX20'


@pytest.fixture(autouse=True)
def _no_owner_promotions(monkeypatch):
    monkeypatch.setattr(ap, 'OWNER_PROMOTIONS', [])


def _days(diffs, per=30):
    """One race day per entry; the candidate pays 3000 + diff against the champion's 3000 in every race."""
    out = []
    for d, x in enumerate(diffs):
        for i in range(per):
            r = _row(f"{('OHI', 'KSM')[i % 2]}_{i % 12 + 1:02d}", (6000, 3000, True, 60), (6000, 3000 + x, True, 60))
            out.append(dict(r, day=f'2026-12-{d + 1:02d}'))
    return out


def test_decision_recorded():
    d = json.loads(Path('profiles/KM_LOCAL_OWNER_DECISION_20261219_PROMOTE_LOOKS.json').read_text())
    assert d['decision_id'] == 'OD-LOCAL-20261219-PROMOTE-LOOKS' and d['effective_from'] == ap.LOOKS_FROM == '2026-12-20'
    assert mp.LOOKS_DIV == 17 and ap.LOOKS_RULE in d['rule']


def test_lead_carried_by_days_is_not_promoted(tmp_path):
    rows = _days([2000, 2000, -2000, 2000])      # race-level interval above 0, one of four days behind
    (tmp_path / 'a').mkdir(); (tmp_path / 'b').mkdir()
    assert ap.decide(tmp_path / 'a', '2026-12-19', rows_fn=lambda r, s: rows)['action'] == 'PROMOTE'
    rec = ap.decide(tmp_path / 'b', '2026-12-20', rows_fn=lambda r, s: rows)
    e = rec['evaluated'][C13]
    assert e['checks']['significant_ci90'] is True and e['checks']['day_block_looks17'] is False
    assert e['passes'] is False and rec['action'] == 'KEEP_CHAMPION' and 'day_block_looks17' in ap.md(rec)


def test_steady_lead_is_promoted(tmp_path):
    rec = ap.decide(tmp_path, '2026-12-20', rows_fn=lambda r, s: _days([500, 900, 700, 800, 600] * 2))   # 10 days: OD-LOCAL-20261220-PROMOTE-MINDAYS
    assert rec['action'] == 'PROMOTE' and rec['evaluated'][C13]['checks']['day_block_looks17'] is True


def test_fails_closed(monkeypatch):
    rows = _days([500])
    assert ap.looks_check([], 'A', 'B', 'x') is False
    assert ap.looks_check(rows, 'MIX_P2BOX20', 'R54_60', 'x') is False            # a single day: no interval
    assert ap.looks_check([], 'A', 'B', 'x', {'lower_fixed_looks': 0.0}) is False
    assert ap.looks_check([], 'A', 'B', 'x', {'lower_fixed_looks': 0.1}) is True
    monkeypatch.setattr(mp, 'day_block', lambda *a, **k: 1 / 0)
    assert ap.looks_check(rows, 'MIX_P2BOX20', 'R54_60', 'x') is False


def test_demotion_unchanged(tmp_path):
    ap.state_path(tmp_path).write_text(json.dumps({'active': {'candidate': C13, 'variant': 'MIX_P2BOX20',
                                                              'effective_from': '2026-12-01'}}))
    rec = ap.decide(tmp_path, '2026-12-20', rows_fn=lambda r, s: _days([-500, -500, -500, -500]))
    assert rec['action'] == 'DEMOTE'
