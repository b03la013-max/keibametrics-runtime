import inspect
import json
import re

from runtime.local_autopilot import ext_connect as ec
from runtime.local_autopilot import ext_model as em
from runtime.local_autopilot import feature_timing as ft


def _race(rid, day, horses, order, venue='OHI'):
    n = len(horses)
    runners = []
    for i, h in enumerate(horses):
        runners.append({'no': i + 1, 'frame': i + 1, 'name': h, 'horse_key': h, 'finish': order.index(i + 1) + 1,
                        'sex': '牡', 'age': 5, 'load': 56, 'bw': 470 + i, 'bw_chg': 2, 'jockey': f'J{i}', 'trainer': f'T{i}',
                        'time': 75.0 + order.index(i + 1) * 0.3, 'last3f': f'{38.0 + i * 0.2:.1f}', 'status': 'RAN',
                        'pop': i + 1, 'sire': None, 'damsire': None})
    return {'race_id': rid, 'date': day, 'venue': venue, 'race_no': 1, 'distance': 1200, 'going': '良', 'weather': '晴',
            'cond': 'C2', 'field': n, 'runners': runners, 'payouts': {'WIN': {str(order[0]): 300}},
            'first_corner': {k: order.index(k) + 1 for k in range(1, n + 1)},
            'last_corner': {k: order.index(k) + 1 for k in range(1, n + 1)}}


def _races():
    hs = ['A', 'B', 'C', 'D', 'E']
    out = {}
    for j, day in enumerate(['2026-10-01', '2026-10-15', '2026-11-01', '2026-11-15']):
        order = [((k + j) % 5) + 1 for k in range(5)]
        r = _race(f'OHI_{day}', day, hs, order)
        out[r['race_id']] = r
    return out


def test_every_input_has_a_timing_class_and_every_label_is_observed():
    o = ft.ledger()
    assert o['unclassified_inputs'] == []
    assert o['unobserved_labels'] == []          # a new label must get a scenario here
    assert set(ft.ALT) == set(ft.TIMING)
    by = {r['label']: r for r in o['labels']}
    assert by['FAV_DANGER']['latest'] == 'MARKET' and not by['FAV_DANGER']['morning_ok']
    assert by['GOODBW']['latest'] == 'WEIGHT' and by['GOODBW']['train_live_gap']
    assert by['DAYBIAS']['latest'] == 'SAME_DAY'
    assert by['KAME3']['morning_ok'] and by['PREVLC']['latest'] == 'HISTORY'


def test_live_and_training_cur_keys_are_classified(monkeypatch):
    src = inspect.getsource(ec.race_ext)
    body = src[src.index('cur = {'):]
    body = body[: body.index('}   #') if '}   #' in body else body.index('}\n')]
    live = set(re.findall(r"'([a-z_0-9]+)':", body)) | {'h2h'}
    assert live <= set(ft.TIMING), live - set(ft.TIMING)
    seen = set()
    orig = em.labels

    def spy(cur, hist):
        seen.update(cur)
        return orig(cur, hist)
    monkeypatch.setattr(em, 'labels', spy)
    em._rows(_races())
    assert seen and seen <= set(ft.TIMING), seen - set(ft.TIMING)


def test_rows_leak_audit_passes_and_detects_a_planted_leak(monkeypatch):
    races = _races()
    o = ft.rows_leak_audit(races)
    assert o['status'] == 'PASS' and o['rows_checked'] == 20 and o['history_order_violations'] == 0
    orig = em._rows

    def leaky(rs, std=None):
        rows, hist = orig(rs, std)
        for r in rows:
            r['labels'] = list(r['labels']) + [('LEAK', str(r['top3']))]   # uses the race's own result
        return rows, hist
    monkeypatch.setattr(em, '_rows', leaky)
    bad = ft.rows_leak_audit(races)
    assert bad['status'] == 'FAIL' and bad['n_result_side_violations'] > 0


def test_write_daily(tmp_path):
    d = tmp_path / '2026-12-03'
    o = ft.write_daily(d)
    j = json.loads((d / 'review' / 'feature_timing.json').read_text())
    assert j['evidence_only'] is True and j['counts'] == o['counts']
    assert '朝版' in (d / 'review' / 'feature_timing.md').read_text()
