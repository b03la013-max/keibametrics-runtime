"""Horse identity key audit for the historical tables (B5 n267, evidence only).

hist_stats.starts() links a start to the horse's earlier starts by `horse_key`, which is
"馬名|生年月日" for NAR official CSV rows and "RKT:<id>" for Rakuten backfill rows. The two namespaces
never meet, so a Rakuten start (11/01 onwards) of a horse whose earlier starts are only in the NAR CSVs
is treated as "no previous start" in the previous-run tables (T5, T11, T12, T15-T17) and in the split check.
ext_model already links by the normalised name (ext_model.key), so the EXT tables are not affected.

This module only measures it: per source x month, how many starts found a previous start by horse_key,
how many would find one by the normalised name, how many of those are cross-namespace (NAR <-> Rakuten),
and how many names are shared by more than one horse (same name, different 生年月日 / id = the collision
risk of a name-only key). Nothing here changes any table, weight, score or ticket.
"""
import json
from collections import defaultdict
from pathlib import Path

from runtime.local_autopilot.ext_model import key as name_key

PROFILE = 'KM_LOCAL_HIST_KEY_AUDIT_v1'
CLASS = 'EVIDENCE_ONLY'


def _ns(race, hk):
    if isinstance(hk, str) and hk.startswith('RKT:'):
        return 'RKT'
    return 'NAR' if str(race.get('source', '')).startswith('NAR') else 'OTHER'


def audit(races):
    by_key = defaultdict(int)            # horse_key -> starts seen so far
    by_name = defaultdict(set)           # name key -> {(ns, horse_key)} seen so far
    keys_of_name = defaultdict(set)      # all horse_keys ever seen per name (collision count)
    cells = defaultdict(lambda: {'starts': 0, 'prev_by_key': 0, 'prev_by_name': 0, 'cross_ns_only': 0,
                                 'name_ambiguous': 0, 'no_name': 0})
    for race in sorted(races.values(), key=lambda r: (r['date'], r['venue'], r.get('race_no') or 0)):
        day_rows = []
        for x in race.get('runners') or []:
            if x.get('status') == 'SCRATCH' or not x.get('no'):
                continue
            hk = x.get('horse_key')
            nm = name_key(x.get('name'))
            ns = _ns(race, hk)
            c = cells[(ns, race['date'][:7])]
            c['starts'] += 1
            seen_k = by_key.get(hk, 0) > 0
            seen_n = bool(nm and by_name.get(nm))
            c['prev_by_key'] += seen_k
            c['prev_by_name'] += seen_n
            if seen_n and not seen_k and all(s != ns for s, _ in by_name[nm]):
                c['cross_ns_only'] += 1
            if nm and len({k for s, k in by_name.get(nm, ()) if s == ns} - {hk}) > 0:
                c['name_ambiguous'] += 1           # an earlier, different horse of the same namespace shares the name
            c['no_name'] += not nm
            day_rows.append((hk, nm, ns))
        for hk, nm, ns in day_rows:                # same-race runners never count as each other's history
            by_key[hk] += 1
            if nm:
                by_name[nm].add((ns, hk))
                keys_of_name[nm].add(hk)
    rows = []
    for (ns, month), c in sorted(cells.items()):
        n = c['starts']
        rows.append(dict(ns=ns, month=month, **c,
                         key_link_rate=round(c['prev_by_key'] / n, 4) if n else None,
                         name_link_rate=round(c['prev_by_name'] / n, 4) if n else None))
    multi = {nm: len(ks) for nm, ks in keys_of_name.items() if len(ks) > 1}
    tot = {k: sum(r[k] for r in rows) for k in ('starts', 'prev_by_key', 'prev_by_name', 'cross_ns_only', 'name_ambiguous')}
    return {'profile': PROFILE, 'class': CLASS, 'rows': rows, 'total': tot,
            'names_with_multiple_keys': len(multi),
            'names_with_multiple_keys_by_ns': _multi_by_ns(keys_of_name),
            'note': 'cross_ns_only = 名前では前走が見つかるが horse_key では見つからず、前走がすべて別の名前空間（NAR⇔楽天）。'
                    'name_ambiguous = 同じ名前空間に同名の別馬が既にいる（名前だけのキーにすると誤結合の恐れ）。'
                    '表・重み・点数・券面は変えない（証拠のみ）。'}


def _multi_by_ns(keys_of_name):
    out = defaultdict(int)
    for ks in keys_of_name.values():
        per = defaultdict(set)
        for k in ks:
            per['RKT' if str(k).startswith('RKT:') else 'NAR'].add(k)
        for ns, s in per.items():
            out[ns] += len(s) > 1
    return dict(out)


def md(a):
    L = ['# 馬の識別キーの結合監査（hist_stats、証拠のみ）', '',
         'horse_key（NAR＝馬名|生年月日、楽天＝RKT:id）で前走が見つかった率と、正規化した馬名で見つかる率。'
         'EXT（ext_model）は馬名で結合済みのため対象外。', '',
         '| 出典 | 月 | 出走 | 前走あり(キー) | 前走あり(馬名) | 名前空間をまたぐ分 | 同名の別馬あり |',
         '|---|---|---|---|---|---|---|']
    for r in a['rows']:
        L.append(f"| {r['ns']} | {r['month']} | {r['starts']} | {r['prev_by_key']} ({r['key_link_rate']:.1%}) | "
                 f"{r['prev_by_name']} ({r['name_link_rate']:.1%}) | {r['cross_ns_only']} | {r['name_ambiguous']} |")
    t = a['total']
    L += ['', f"合計：出走 {t['starts']}、キーで前走あり {t['prev_by_key']}、馬名で前走あり {t['prev_by_name']}、"
              f"名前空間をまたぐ分 {t['cross_ns_only']}、同名の別馬あり {t['name_ambiguous']}。"
              f"複数のキーを持つ馬名 {a['names_with_multiple_keys']}（名前空間内 {a['names_with_multiple_keys_by_ns']}）。",
          '', a['note']]
    return '\n'.join(L) + '\n'


def write(root, races, name='hist_key_audit'):
    """Never raises; returns the audit or None."""
    try:
        a = audit(races)
        Path(root, f'{name}.json').write_text(json.dumps(a, ensure_ascii=False) + '\n')
        Path(root, f'{name}.md').write_text(md(a))
        return a
    except Exception:
        return None
