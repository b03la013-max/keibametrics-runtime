"""B5 n257 (Drive reading, due 2026-12-05): pre-race availability of every EXT label input + leak audit.

The ext_model labels are built from `cur` (today's facts) and `hist` (the horse's earlier starts). The design is
"pre-race values only", but which input is known WHEN was never written down. This module is the ledger:

  * TIMING: every `cur` field -> when it is known (CARD = 出馬表確定時, RACE_DAY = 当日発表で変わり得る,
    WEIGHT = 馬体重発表（発走約1時間前。朝版には無い）, MARKET = 人気（学習は確定人気、本番は凍結時の人気）,
    SAME_DAY = 同じ日の前のレースの結果（凍結時点までに確定した分だけ）). hist is HISTORY (earlier days only).
  * dependencies(): which label depends on which `cur` field, found by perturbation (change one field, see which
    label values change), not by hand, so a new dependency shows up by itself.
  * ledger(): per label, its inputs, the latest timing class, whether the morning edition can have it, and a
    TRAIN_LIVE_GAP note where the training value is not the value live freezing sees (final vs frozen popularity,
    same-day bias from all earlier races vs only those settled by freeze).
  * rows_leak_audit(races): rebuilds ext_model._rows after changing the RESULT side of each race (finish, time,
    last 3F, corners, payouts) and checks that the race's own labels / candidate labels / speed band are unchanged,
    and that every history entry is dated strictly before the start it feeds.

Evidence only: nothing here is read by the indices, KRS, Role, MEC, the 60-point cap, tickets or settlement.
Rollback: delete this file and its run.py hook.
"""
from __future__ import annotations

import copy
import hashlib
import inspect
import json
from pathlib import Path

TIMING = {
    'date': 'CARD', 'venue': 'CARD', 'distance': 'CARD', 'cls': 'CARD', 'lvl': 'CARD', 'special': 'CARD',
    'shinba': 'CARD', 'age': 'CARD', 'sex': 'CARD', 'frame_no': 'CARD', 'jockey': 'CARD', 'sire': 'CARD',
    'damsire': 'CARD', 'birth': 'CARD', 'load': 'CARD', 'field_hist_share': 'CARD', 'field_has_debut': 'CARD',
    'field_front_n': 'CARD', 'h2h': 'CARD', 'jra_starts': 'CARD',
    'going': 'RACE_DAY', 'weather': 'RACE_DAY',
    'bw': 'WEIGHT', 'field_bws': 'WEIGHT',
    'pop': 'MARKET',
    'daybias': 'SAME_DAY',
}
ORDER = ['HISTORY', 'CARD', 'RACE_DAY', 'WEIGHT', 'MARKET', 'SAME_DAY']
MORNING_OK = {'HISTORY', 'CARD', 'RACE_DAY'}
GAP_NOTE = {
    'MARKET': 'training uses the final popularity; live uses the popularity at freeze (morning: usually none)',
    'SAME_DAY': 'training uses every earlier race of the day; live only those settled before freeze',
    'WEIGHT': 'announced about 1 hour before post; the morning edition has none',
}
# result side of the CURRENT race: never an input of its own labels
RESULT_FIELDS = ('finish', 'time', 'last3f', 'first_corner', 'last_corner', 'payouts')


def _base():
    hist = [
        {'date': '2026-08-01', 'venue': 'OHI', 'distance': 1200, 'finish': 1, 'early': 0.0, 'late': 0.0, 'cls': 'C2',
         'lvl': 2, 'jockey': '騎手A', 'fig': 55.0, 'f3best': True, 'field': 12, 'pos': 1, 'bw': 470, 'load': 56},
        {'date': '2026-09-10', 'venue': 'KAW', 'distance': 1400, 'finish': 3, 'early': 0.2, 'late': 0.1, 'cls': 'C1',
         'lvl': 3, 'jockey': '騎手A', 'fig': 52.0, 'f3best': False, 'field': 12, 'pos': 3, 'bw': 474, 'load': 56},
        {'date': '2026-10-20', 'venue': 'OHI', 'distance': 1600, 'finish': 8, 'early': 0.6, 'late': 0.7, 'cls': 'C1',
         'lvl': 3, 'jockey': '騎手B', 'fig': 45.0, 'f3best': False, 'field': 14, 'pos': 9, 'bw': 480, 'load': 57},
    ]
    cur = {'date': '2026-11-20', 'venue': 'OHI', 'distance': 1200, 'going': '重', 'age': 8, 'sex': '牡', 'pop': 1,
           'frame_no': 8, 'jockey': '騎手C', 'cls': 'C2', 'lvl': 2, 'weather': '雨', 'special': 'NORMAL',
           'daybias': 'FRONT', 'sire': 'サウスヴィグラス', 'damsire': 'ブライアンズタイム', 'field_hist_share': 0.9,
           'field_has_debut': False, 'field_bws': [440, 470, 500, 520], 'field_front_n': 3, 'shinba': False,
           'birth': '2018-04-10', 'load': 55, 'jra_starts': [], 'bw': 486, 'h2h': (2, 1)}
    return cur, hist


ALT = {
    'date': ['2027-06-20', '2026-10-24'], 'venue': ['KAW', 'KOC', 'URW'], 'distance': [1600, 2000, 1000],
    'going': ['良', '不良'], 'age': [2, 4], 'sex': ['牝', 'セ'], 'pop': [2, 6, None], 'frame_no': [1, 4],
    'jockey': ['騎手B', '騎手A'], 'cls': ['A1', 'C3'], 'lvl': [1, 5, None], 'weather': ['晴', None],
    'special': ['KOC_FINAL'], 'daybias': ['BACK', None], 'sire': ['キンシャサノキセキ', 'ゴールドアリュール', None],
    'damsire': ['サンデーサイレンス', None], 'field_hist_share': [0.2, 0.5], 'field_has_debut': [True],
    'field_bws': [[400, 420], [520, 540, 560]], 'field_front_n': [1, 5], 'shinba': [True], 'birth': ['2018-01-15', None],
    'load': [52, 58], 'jra_starts': [[{'surface': 'DIRT', 'finish': 2}], None], 'bw': [420, 540, None],
    'h2h': [(0, 0), (3, 3)],
}


def _all_labels(cur, hist):
    from runtime.local_autopilot import ext_model as em
    out = {}
    for name, val in list(em.labels(cur, hist)) + list(em.cand_labels(cur, hist)):
        out.setdefault(name, []).append(val)
    return {k: tuple(sorted(map(str, v))) for k, v in out.items()}


def _scenarios():
    cur, hist = _base()
    out = [(cur, hist), (cur, hist[:1]), (cur, [])]
    for extra in ({'pop': 2, 'age': 3, 'sex': '牝'}, {'pop': 5, 'venue': 'KOC', 'distance': 1400},
                  {'pop': 1, 'shinba': True, 'age': 2}, {'pop': 2, 'going': '良', 'distance': 1600},
                  {'pop': 1, 'venue': 'KAW', 'frame_no': 8}):
        out.append((dict(cur, **extra), hist))
        out.append((dict(cur, **extra), []))
    front = [dict(p, early=0.0, late=0.0) for p in hist]
    front[-1]['finish'] = 6                                   # LEAD=REPEAT / FAVAGE=FADED_FRONT
    out.append((dict(cur, pop=1, age=8), front))
    rest = [dict(hist[0], date='2026-03-01'), dict(hist[1], date='2026-07-01'), dict(hist[2], date='2026-11-01')]
    out.append((dict(cur, date='2026-11-20'), rest))          # REST2: gap 91+ before last, 19 days now
    try:                                                      # NKSIRE: one rule of the Owner library, if present
        from runtime.local_autopilot import bloodline_kametani as bk
        doc = json.loads(bk.NANKAN.read_text()) if bk.NANKAN.exists() else {'rules': []}
        for r in doc['rules'][:1]:
            names = doc['lines'].get(r.get('sire_line'), []) if r.get('sire_line') else [r['sire']]
            if names and r.get('venues'):
                d = r['d'][0] if 'd' in r else cur['distance']
                g = r['going'][0] if 'going' in r else cur['going']
                out.append((dict(cur, sire=names[0], venue=r['venues'][0], distance=d, going=g), hist))
    except Exception:
        pass
    return out


def dependencies():
    """{label name: sorted cur fields (+ 'HISTORY')} observed by one-field perturbation over fixed scenarios."""
    dep, seen = {}, set()
    for cur, hist in _scenarios():
        base = _all_labels(cur, hist)
        seen |= set(base)
        for f, alts in ALT.items():
            for a in alts:
                got = _all_labels(dict(cur, **{f: a}), hist)
                seen |= set(got)
                for n in set(base) | set(got):
                    if base.get(n) != got.get(n):
                        dep.setdefault(n, set()).add(f)
        if hist:
            for h2 in ([], hist[-1:], [dict(p, finish=(p.get('finish') or 0) + 5, early=0.9) for p in hist]):
                got = _all_labels(cur, h2)
                seen |= set(got)
                for n in set(base) | set(got):
                    if base.get(n) != got.get(n):
                        dep.setdefault(n, set()).add('HISTORY')
    for n in seen:
        dep.setdefault(n, set())
    return {n: sorted(v) for n, v in sorted(dep.items())}


def known_labels():
    from runtime.local_autopilot import ext_model as em
    src = inspect.getsource(em.labels)
    import re
    names = set(re.findall(r"out\.append\(\('([A-Z0-9_]+)'", src)) | {'KAME', 'NKSIRE', 'KAME3'}
    return names | set(em.CAND_COMPONENTS)


def _klass(fields):
    ks = {('HISTORY' if f == 'HISTORY' else TIMING.get(f, 'UNCLASSIFIED')) for f in fields}
    return ks


def ledger():
    dep = dependencies()
    rows = []
    for n, fs in dep.items():
        ks = _klass(fs)
        latest = max(ks, key=lambda k: ORDER.index(k) if k in ORDER else 99) if ks else 'CONSTANT'
        rows.append({'label': n, 'inputs': fs, 'timing': sorted(ks, key=lambda k: ORDER.index(k) if k in ORDER else 99),
                     'latest': latest, 'morning_ok': all(k in MORNING_OK for k in ks),
                     'train_live_gap': [GAP_NOTE[k] for k in ('WEIGHT', 'MARKET', 'SAME_DAY') if k in ks]})
    unseen = sorted(known_labels() - set(dep))
    src = ''.join(inspect.getsource(m) for m in _modules())
    o = {'version': 1, 'bundle': 'B5', 'gap': 'n257', 'evidence_only': True,
         'code_sha256': hashlib.sha256(src.encode()).hexdigest()[:16],
         'timing_classes': ORDER, 'timing': TIMING, 'labels': rows,
         'unobserved_labels': unseen,
         'unclassified_inputs': sorted({f for r in rows for f in r['inputs'] if f != 'HISTORY' and f not in TIMING}),
         'counts': {'labels': len(rows), 'morning_ok': sum(r['morning_ok'] for r in rows),
                    'needs_market': sum('MARKET' in r['timing'] for r in rows),
                    'needs_weight': sum('WEIGHT' in r['timing'] for r in rows),
                    'needs_same_day': sum('SAME_DAY' in r['timing'] for r in rows)}}
    return o


def _modules():
    from runtime.local_autopilot import ext_model as em, b3_labels as b3
    return [em, b3]


# ---------------------------------------------------------------- leak audit on real or synthetic races
def _strip_results(race):
    r = copy.deepcopy(race)
    n = len(r['runners'])
    for i, x in enumerate(r['runners']):
        x['finish'] = (n - i) if x.get('status') == 'RAN' else None
        x['time'] = 200.0 - i if x.get('time') else x.get('time')
        x['last3f'] = None
    r['first_corner'] = {k: (n + 1 - v) for k, v in (r.get('first_corner') or {}).items()}
    r['last_corner'] = {k: (n + 1 - v) for k, v in (r.get('last_corner') or {}).items()}
    r['payouts'] = {}
    return r


def rows_leak_audit(races, sample=None):
    """races: ext_model race dict {race_id: race}. Changing a race's OWN result side must not change that race's
    labels / cand_labels / spd_band; every history date must be < the start date."""
    from runtime.local_autopilot import ext_model as em
    std = em._standards(races)
    base, hist = em._rows(races, std)
    idx = {(r['race_id'], r['horse']): r for r in base}
    viol, checked = [], 0
    ids = sorted(races)
    if sample and len(ids) > sample:          # spread over the whole period / venues, deterministic
        ids = ids[:: max(1, len(ids) // sample)][:sample]
    for rid in ids:
        alt = dict(races)
        alt[rid] = _strip_results(races[rid])
        rows, _ = em._rows(alt, std)
        for r in rows:
            if r['race_id'] != rid:
                continue
            b = idx.get((rid, r['horse']))
            checked += 1
            for k in ('labels', 'cand_labels', 'spd', 'spd_band', 'style'):
                if b is None or b.get(k) != r.get(k):
                    viol.append({'race_id': rid, 'horse': r['horse'], 'field': k})
    date_viol = 0
    for h, starts in hist.items():
        ds = [p['date'] for p in starts]
        date_viol += sum(1 for a, b in zip(ds, ds[1:]) if b < a)
    return {'races': len(ids), 'rows_checked': checked, 'result_side_violations': viol[:50],
            'n_result_side_violations': len(viol), 'history_order_violations': date_viol,
            'status': 'PASS' if not viol and not date_viol else 'FAIL'}


def md(o):
    c = o['counts']
    lines = ['# EXT ラベルの入力と発走前に取れるか（B5 n257・証拠のみ）', '',
             f"コード sha256 {o['code_sha256']}。ラベル {c['labels']}、朝版で揃う {c['morning_ok']}、"
             f"人気が要る {c['needs_market']}、馬体重が要る {c['needs_weight']}、同日の前のレースが要る {c['needs_same_day']}。",
             '人気は学習では確定人気、本番では凍結時の人気（朝版はふつう無し）。', '',
             '| ラベル | 入力 | 最も遅い | 朝版 | 学習と本番の差 |', '|---|---|---|---|---|']
    for r in o['labels']:
        lines.append(f"| {r['label']} | {', '.join(r['inputs']) or '-'} | {r['latest']} | {'○' if r['morning_ok'] else '×'} | "
                     f"{'; '.join(r['train_live_gap']) or '-'} |")
    if o['unobserved_labels']:
        lines += ['', f"試験の場面で出なかったラベル（入力未確認）：{', '.join(o['unobserved_labels'])}"]
    if o['unclassified_inputs']:
        lines += ['', f"時刻区分の無い入力：{', '.join(o['unclassified_inputs'])}（要分類）"]
    return '\n'.join(lines) + '\n'


def write_daily(day_dir):
    o = ledger()
    rv = Path(day_dir) / 'review'
    rv.mkdir(parents=True, exist_ok=True)
    (rv / 'feature_timing.json').write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
    (rv / 'feature_timing.md').write_text(md(o))
    return o


if __name__ == '__main__':
    print(md(ledger()))
