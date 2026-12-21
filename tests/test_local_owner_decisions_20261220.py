"""Owner 2026-12-20「読むし足す」: the changed rider is read (CHANGED-JOCKEY) and a promotion needs >= 10 race days (MINDAYS)."""
import json
from pathlib import Path

import pytest

from runtime.local_autopilot import auto_promote as ap, rakuten
from test_local_b5_data_coverage import _card_row
from test_local_promote_looks import C13, _days


@pytest.fixture(autouse=True)
def _no_owner_promotions(monkeypatch):
    monkeypatch.setattr(ap, 'OWNER_PROMOTIONS', [])


def test_changed_rider_is_read_like_any_other():
    html = '<tbody class="raceCard">' + _card_row(6, '金山昇') + _card_row(7, '山下裕', True) + _card_row(8, '石川倭') + '</tbody>'
    active, _ = rakuten.parse_card(html)
    assert [(x['horse_no'], x['current_jockey'], x['trainer'], x['current_load']) for x in active] == [
        (6, '金山昇', '東眞市', 56.0), (7, '山下裕', '東眞市', 56.0), (8, '石川倭', '東眞市', 56.0)]


def test_nine_days_are_not_enough_and_ten_are(tmp_path):
    for n, act in ((9, 'KEEP_CHAMPION'), (10, 'PROMOTE')):
        d = tmp_path / str(n)
        d.mkdir()
        rec = ap.decide(d, '2026-12-20', rows_fn=lambda r, s: _days([500 + 10 * i for i in range(n)]))
        assert rec['evaluated'][C13]['checks']['race_days_10'] is (n == 10) and rec['action'] == act
        assert rec['evaluated'][C13]['checks']['day_block_looks17'] is True


def test_not_applied_before_the_effective_day(tmp_path):
    rec = ap.decide(tmp_path, '2026-12-19', rows_fn=lambda r, s: _days([500] * 4))
    assert 'race_days_10' not in rec['evaluated'][C13]['checks'] and rec['action'] == 'PROMOTE'


def test_days_need_both_versions_and_a_date():
    rows = [{'day': f'd{i}', 'A': 1, 'B': 1} for i in range(9)] + [{'day': 'x', 'A': 1}, {'A': 1, 'B': 1}]
    assert ap.days_check(rows, 'A', 'B') is False
    assert ap.days_check(rows + [{'day': 'y', 'A': 1, 'B': 1}], 'A', 'B') is True


def test_decisions_recorded():
    a, b = (json.loads(Path(f'profiles/KM_LOCAL_OWNER_DECISION_20261220_{x}.json').read_text()) for x in ('PROMOTE_MINDAYS', 'CHANGED_JOCKEY'))
    assert a['effective_from'] == ap.DAYS_FROM and ap.DAYS_RULE in a['rule'] and ap.MIN_DAYS == 10
    assert b['decision'] == '読む'
