import copy
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_local_ext_connect import _race  # noqa: E402

from runtime.local_autopilot import ext_connect as ec  # noqa: E402
from runtime.local_autopilot import table_window as tw  # noqa: E402


def _races(days, start):
    d0 = datetime.fromisoformat(start)
    out = {}
    for i in range(days):
        day = (d0 + timedelta(days=i)).date().isoformat()
        for j in range(2):
            r = _race(i * 2 + j, day)
            r['race_id'] = f'OHI_{day.replace("-", "")}_R{j + 1:02d}'
            out[r['race_id']] = r
    return out


def test_months_back_and_month_list():
    assert tw._months_back('2026-09-30', 12) == '2025-09-28'
    assert tw._months_back('2026-01-15', 24) == '2024-01-15'
    ml, sha = tw.month_list([{'date': '2026-01-03'}, {'date': '2026-01-09'}, {'date': '2025-12-31'}])
    assert ml == [['2025-12', 1], ['2026-01', 2]] and len(sha) == 64
    assert tw.month_list([{'date': '2026-01-09'}, {'date': '2026-01-03'}, {'date': '2025-12-31'}])[1] == sha


def test_compare_windows_split_and_inputs_untouched():
    races = _races(900, '2024-06-01')          # ~29 months, 2 races/day x 8 runners
    day = '2026-11-01'
    before = copy.deepcopy(races)
    cur = {'JKY': 0.35, 'PAT': 0.3}
    o = tw.compare(races, day, ['JKY', 'PAT'], cur, refit=False, min_fit=100, min_hold=50)
    assert races == before and cur == {'JKY': 0.35, 'PAT': 0.3}
    w = o['windows']
    assert set(w) == {'M12', 'M24', 'ALL'} and o['evidence_only'] is True
    assert w['M12']['table_rows'] < w['M24']['table_rows'] < w['ALL']['table_rows']
    assert w['M12']['source_months'][0][0] >= '2024-11' and w['ALL']['source_months'][0][0] == '2024-06'
    assert len({v['source_months_sha256'] for v in w.values()}) == 3 and not o['identical_windows']
    # fit / hold-out weeks are the same for every window
    assert len({(v['fit_rows'], v['hold_rows']) for v in w.values()}) == 1
    for v in w.values():
        assert v['status'] == 'MEASURED' and set(v['holdout_logloss']) == {'market_only', 'current'}
    assert o['best_window']['by'] == 'current' and o['best_window']['window'] in w
    md = tw.render(o)
    assert 'M12' in md and 'Owner 判断' in md


def test_short_data_too_few_and_identical_flag():
    races = _races(150, '2026-05-01')
    o = tw.compare(races, '2026-10-01', ['JKY'], {'JKY': 0.0}, refit=False)
    assert all(v['status'] == 'TOO_FEW' for v in o['windows'].values()) and 'best_window' not in o
    assert o['identical_windows'] is True and '注意' in tw.render(o)


def test_ensure_refit_writes_window_without_changing_adoption(tmp_path, monkeypatch):
    from runtime.local_autopilot import hist_stats as hs
    from runtime.local_autopilot import ext_model as em
    races = _races(200, '2026-04-01')
    monkeypatch.setenv('KM_PRIVATE_CACHE', str(tmp_path / 'priv'))
    monkeypatch.setattr(hs, 'load_sources', lambda root, nar=None, **kw: (races, ['TEST']))
    calls = {}
    monkeypatch.setattr(tw, 'compare', lambda *a, **k: calls.setdefault('o', {
        'profile': tw.PROFILE, 'day': a[1], 'tables_before': 'x', 'fit': ['a', 'b'], 'hold': ['b', 'c'],
        'windows': {}, 'identical_windows': False}))
    real = em.fit_weights(races, '2026-10-20', ec.FIT_NAMES, dict(ec.DEFAULT_BETA))
    ec.ensure(tmp_path, '2026-10-20', refit=True)
    doc = json.loads((tmp_path / 'ext_weights.json').read_text())
    assert doc['current'] == {k: round(v, 4) for k, v in real['weights'].items()}
    assert 'table_window_error' not in doc['history'][-1]
    assert 'kaku_check_error' not in doc['history'][-1]
    assert (tmp_path / 'ext_table_window' / '2026-10-20_kaku.md').exists()
    assert (tmp_path / 'ext_table_window' / '2026-10-20.json').exists() and calls['o']['day'] == '2026-10-20'
    # disabled by env: no file, same weights
    monkeypatch.setenv('KM_TABLE_WINDOW', '0')
    (tmp_path / 'priv' / 'ext' / 'weights.json').unlink()
    calls.clear()
    ec.ensure(tmp_path, '2026-10-21', refit=True)
    assert 'o' not in calls and not (tmp_path / 'ext_table_window' / '2026-10-21.json').exists()
