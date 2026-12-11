"""情報の取り込みの点検（開催の無い日の作業 (d)、2026-12-10）。

キンタロー（PDF）・競馬ブック・水分ボンバー（SBO）・出馬表（楽天）の読み取りが、そのレースの全馬で成功しているかを、
予想の記録（公開の R*.json、または Mac の非公開キャッシュの R*.full.json）から数える。
記録に残すのは件数と形だけで、生の値（指数・BSI・本文）は出さない。券面・指数・点数には影響しない（証拠のみ）。

点検の種類（馬ごと）：
  MISSING … 値が無い（None・項目なし）
  ZERO    … 0 になってはいけない値が 0（馬体重・負担重量・SBO 指数・BSI）
  BAD     … 取りうる値の外（障害の証拠のラベル・競馬ブックの印の文字）
レース単位：
  FEED_ABSENT … feeds_present_race（当該Rの供給、2026-12-11〜）に無い。古い記録は日単位の feeds_present で判定
  ALL_BLANK   … 全馬が同じ空の値（例：キンタローの推奨の数が全馬 0・競馬ブックの印が全馬空・CCI が全馬 0）
                 ＝読み取りが空振りした疑い（個々の馬では正しく空でありうるので、全馬そろったときだけ数える）
  SBO_COUNT   … SBO の頭数が出馬表の頭数（最大の馬番＝取消を含む）と違う
  MOISTURE    … 馬場水分が無い
項目そのものが記録に無い（記録の版が古い：11/21〜22 の公開記録の馬体重・騎手・SBO 順位など）は失敗に数えず schema_absent に残す。
SBO_COUNT は最大の馬番で出馬表の頭数を推すので、最後の馬番の馬が取消のときにも立つ（取消の確認は結果の記録で）。
"""
import json
import os
from pathlib import Path

BTA_EVIDENCE = ('STABLE', 'CONDITIONAL', 'PROVISIONAL', 'UNKNOWN')
TM_CHARS = set('◎○▲△☆注×')

# 項目 → (情報源, 0 を不正とするか)。PRIVATE（idx・bsi・isv・barrier_mean_sec）は full.json にだけある
FIELDS = {
    'body_weight': ('card', True), 'load': ('card', True), 'jockey': ('card', False), 'pop': ('card', False),
    'bta_evidence': ('kintaro', False), 'kintaro_picks': ('kintaro', False),
    'fades_after_barrier': ('kintaro', False), 'front_type': ('kintaro', False),
    'cci': ('keibabook', False), 'tm_marks': ('keibabook', False),
    'sbo_rank': ('sbo', False),
}
# isv は少キャリアで正しく空になりうるので点検しない（公開の isv_label で足りる）。barrier_mean_sec の欠けは初出走でも起きる
PRIVATE_FIELDS = {'idx': ('sbo', True), 'bsi': ('sbo', True), 'barrier_mean_sec': ('kintaro', True)}
SOURCES = ('card', 'kintaro', 'keibabook', 'sbo')
# 全馬そろって空なら読み取りの空振りを疑う項目（空の値）
ALL_BLANK = {'kintaro_picks': ('kintaro', (0, None)), 'tm_marks': ('keibabook', ('', None)),
             'cci': ('keibabook', (0, 0.0, None))}


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def audit_race(rec, private=False):
    """1レース分の点検。rec は R*.json（private=True なら R*.full.json）。件数だけを返す。"""
    rows = ((rec or {}).get('evaluation') or {}).get('rows') or []
    if not rows:
        return None
    # 司令部3 12/11 §3(D)：日単位の feeds_present は別Rだけの供給も「あり」にする。当該Rの記録があればそちらを使う（古い記録は従来どおり）
    feeds = set(rec['feeds_present_race'] if rec.get('feeds_present_race') is not None else (rec.get('feeds_present') or []))
    src = {s: {'missing': 0, 'zero': 0, 'bad': 0, 'race_flags': []} for s in SOURCES}
    fields = dict(FIELDS, **(PRIVATE_FIELDS if private else {}))
    by_field = {}
    for x in rows:
        for k, (s, zero_bad) in fields.items():
            c = by_field.setdefault(k, {'missing': 0, 'zero': 0, 'bad': 0, 'absent': 0})
            if k not in x:                     # 記録の版が古く項目そのものが無い（読み取りの失敗ではない）
                c['absent'] += 1
                continue
            v = x[k]
            if v is None:
                kind = 'missing'
            elif zero_bad and _num(v) and v == 0:
                kind = 'zero'
            elif k == 'bta_evidence' and v not in BTA_EVIDENCE:
                kind = 'bad'
            elif k == 'tm_marks' and (not isinstance(v, str) or set(v) - TM_CHARS):
                kind = 'bad'
            elif k in ('idx', 'bsi', 'barrier_mean_sec') and not _num(v):
                kind = 'bad'
            else:
                continue
            c[kind] += 1
            src[s][kind] += 1
    for s in ('kintaro', 'keibabook', 'sbo'):
        if s not in feeds:
            src[s]['race_flags'].append('FEED_ABSENT')
    for k, (s, blank) in ALL_BLANK.items():
        if len(rows) >= 2 and all(k in x for x in rows) and all(x[k] in blank for x in rows):
            src[s]['race_flags'].append(f'ALL_BLANK:{k}')
    n_card = max((x.get('no') or 0) for x in rows)
    sbo = rec.get('sbo') or {}
    if 'sbo' in feeds and sbo.get('horses') is not None and sbo['horses'] != n_card:
        src['sbo']['race_flags'].append('SBO_COUNT')
    race_flags = []
    if rec.get('moisture') is None:
        race_flags.append('MOISTURE')
    for s in SOURCES:
        v = src[s]
        v['ok'] = not (v['missing'] or v['zero'] or v['bad'] or v['race_flags'])
    return {'race': (rec.get('race') or {}).get('no'), 'horses': len(rows), 'card_numbers': n_card,
            'scratched': n_card - len(rows), 'private': private, 'sources': src, 'race_flags': race_flags,
            'fields': {k: v for k, v in by_field.items() if v['missing'] or v['zero'] or v['bad']},
            'schema_absent': sorted(k for k, v in by_field.items() if v['absent']),
            'ok': all(v['ok'] for v in src.values()) and not race_flags}


def _load(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def audit_day(day_dir, cache_dir=None):
    """1開催日分。cache_dir（KM_BAN_CACHE/<日>）に R*.full.json があればそれを使い、無ければ公開の R*.json。
    直前見直し（.rev2）は数えない（1R 1回）。"""
    day_dir = Path(day_dir)
    out = []
    for p in sorted(day_dir.glob('R[0-9][0-9].json')):
        full = Path(cache_dir) / p.name.replace('.json', '.full.json') if cache_dir else None
        rec = _load(full) if full and full.exists() else None
        a = audit_race(rec, private=True) if rec else audit_race(_load(p))
        if a:
            out.append(a)
    return out


def summarize(audits):
    """開催日（または複数日）の集計：情報源ごとの全馬成功のレース数・欠け・0・読み違い・レース単位の旗。"""
    if not audits:
        return None
    res = {'races': len(audits), 'horses': sum(a['horses'] for a in audits),
           'scratched': sum(a['scratched'] for a in audits),
           'private_races': sum(a['private'] for a in audits),
           'all_ok_races': sum(a['ok'] for a in audits),
           'schema_absent_races': sum(bool(a['schema_absent']) for a in audits),
           'moisture_missing': sum('MOISTURE' in a['race_flags'] for a in audits), 'sources': {}, 'fields': {}}
    for s in SOURCES:
        flags = {}
        for a in audits:
            for f in a['sources'][s]['race_flags']:
                flags[f] = flags.get(f, 0) + 1
        res['sources'][s] = {'ok_races': sum(a['sources'][s]['ok'] for a in audits),
                             'missing': sum(a['sources'][s]['missing'] for a in audits),
                             'zero': sum(a['sources'][s]['zero'] for a in audits),
                             'bad': sum(a['sources'][s]['bad'] for a in audits), 'race_flags': flags}
    for a in audits:
        for k, v in a['fields'].items():
            t = res['fields'].setdefault(k, {'missing': 0, 'zero': 0, 'bad': 0})
            for kk in ('missing', 'zero', 'bad'):
                t[kk] += v[kk]
    return res


def summary_md(day, s):
    if not s:
        return f'- 情報の取り込み（{day}）：記録なし'
    src = '／'.join(f"{k} {v['ok_races']}/{s['races']}R" + (f"（欠け{v['missing']}・0 {v['zero']}・読み違い{v['bad']}"
                                                          + (''.join(f'・{f} {n}R' for f, n in sorted(v['race_flags'].items())))
                                                          + '）' if not v['ok_races'] == s['races'] else '')
                   for k, v in s['sources'].items())
    return (f"- 情報の取り込み（{day}、{s['races']}R・{s['horses']}頭・取消{s['scratched']}、非公開キャッシュ {s['private_races']}R）："
            f"全馬成功 {s['all_ok_races']}R。{src}。水分なし {s['moisture_missing']}R")


def cache_dir_for(out_root, day):
    base = os.environ.get('KM_BAN_CACHE')
    p = Path(base) / day if base else Path(out_root).parent / '.cache' / day
    return p if p.exists() else None


def main(argv=None):
    """Mac で：python3 runtime/banei_autopilot/intake.py <output_ban> [日付 ...]（KM_BAN_CACHE があれば非公開キャッシュで）。
    出すのは件数だけ（生の値は出さない）。"""
    import sys
    argv = list(sys.argv[1:] if argv is None else argv)
    root = Path(argv[0]) if argv else Path('output_ban')
    days = argv[1:] or sorted(p.name for p in root.iterdir() if p.is_dir() and p.name[:2] == '20')
    lines = []
    for d in days:
        a = audit_day(root / d, cache_dir_for(root, d))
        if a:
            lines.append(summary_md(d, summarize(a)))
    print('\n'.join(lines))
    return lines


if __name__ == '__main__':
    main()
