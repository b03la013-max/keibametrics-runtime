"""Market snapshot identity for the frozen win odds (B5 監査・記録の基盤; Drive 精読 n55 Temporal Market Snapshot
Identity〔source / odds_type / timestamp / snapshot_id〕, n263 オッズの「何時何分現在」と取得時刻の分離).

Evidence only: the production indices, ranking, KRS, MEC, the 60-point cap, the tickets (ticket_sha256), the PAPER
settlement, forward_oos and auto_promote are untouched; nothing here is read back by them.

The win odds used at the freeze come from the Rakuten race card page (one HTML per race). Until now a revision kept
only source_fetched_at and source_snapshot_sha256 (the sha256 of that HTML). This module names that observation:
  source      RAKUTEN_RACE_CARD
  odds_type   WIN (単勝; the card carries no place / exotic odds)
  snapshot_id RKT:<race_id>:WIN:<fetched_at YYYYMMDDHHMMSS>:<sha256[:12]>
  odds_as_of  the "HH:MM現在" / "HH時MM分現在" stamp printed on the page, when present (NOT_FOUND otherwise —
              never filled with fetched_at), with lag_s = fetched_at − odds_as_of
  coverage    active runners with a win odds / popularity at the freeze; NO_ODDS when none (the 朝版 is
              usually frozen the evening before, when the card has no odds yet)
  min_to_post minutes from fetched_at (and from odds_as_of) to the scheduled post time.
Old revisions without a stored identity are rebuilt from source_fetched_at + source_snapshot_sha256 with
odds_as_of UNKNOWN (the HTML is not kept). Revisions of the same race that reuse the same HTML hash are reported
as SAME_SNAPSHOT (the odds did not move between them).
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timedelta
from pathlib import Path
from statistics import median

PROFILE = 'KM-LOCAL-MARKET-SNAPSHOT-v1.0-20261202'
SOURCE = 'RAKUTEN_RACE_CARD'
ODDS_TYPE = 'WIN'
AS_OF_RES = (re.compile(r'(\d{1,2})\s*時\s*(\d{1,2})\s*分\s*現在'),
             re.compile(r'(\d{1,2})\s*[:：]\s*(\d{2})\s*現在'))
FUTURE_TOL_S = 300   # an as-of stamp more than 5 min after the fetch is inconsistent


def _dt(s):
    try:
        return datetime.fromisoformat(s) if s else None
    except (TypeError, ValueError):
        return None


def parse_as_of(html, fetched_at):
    """Return (iso, status). The stamp has no date: take fetched_at's date, or the previous day if that puts the
    stamp after the fetch (a page fetched just after midnight). Ambiguous / impossible stamps are not guessed."""
    f = _dt(fetched_at)
    if not html or f is None:
        return None, 'UNKNOWN'
    found = []
    for rx in AS_OF_RES:
        for m in rx.finditer(html):
            h, mi = int(m[1]), int(m[2])
            if h < 24 and mi < 60:
                found.append((h, mi))
    found = sorted(set(found))
    if not found:
        return None, 'NOT_FOUND'
    if len(found) > 1:
        return None, 'AMBIGUOUS'
    h, mi = found[0]
    t = f.replace(hour=h, minute=mi, second=0, microsecond=0)
    if (t - f).total_seconds() > FUTURE_TOL_S:
        t -= timedelta(days=1)
        if (f - t).total_seconds() > 12 * 3600:
            return None, 'INCONSISTENT'
    return t.isoformat(), 'FOUND'


def _min(a, b):
    return round((b - a).total_seconds() / 60, 1) if a and b else None


def identity(race_id, fetched_at, raw_sha256, post_at, runners, html=None, raw_bytes=None):
    """runners: dicts with win_odds / popularity (parse_card rows) or win (slim ranking)."""
    f = _dt(fetched_at)
    stamp = f.strftime('%Y%m%d%H%M%S') if f else 'UNKNOWN'
    as_of, as_status = parse_as_of(html, fetched_at) if html is not None else (None, 'UNKNOWN')
    odds = [r.get('win_odds', r.get('win')) for r in runners]
    n_odds = sum(1 for o in odds if isinstance(o, (int, float)))
    n_pop = sum(1 for r in runners if r.get('popularity') is not None) if any('popularity' in r for r in runners) else None
    post = _dt(post_at)
    a = _dt(as_of)
    return {'profile': PROFILE, 'source': SOURCE, 'odds_type': ODDS_TYPE,
            'snapshot_id': f"RKT:{race_id}:{ODDS_TYPE}:{stamp}:{(raw_sha256 or 'nohash')[:12]}",
            'fetched_at': fetched_at, 'raw_sha256': raw_sha256, 'raw_bytes': raw_bytes,
            'odds_as_of': as_of, 'as_of_status': as_status,
            'lag_s': round((f - a).total_seconds()) if f and a else None,
            'min_to_post_from_fetch': _min(f, post), 'min_to_post_from_as_of': _min(a, post),
            'active': len(runners), 'with_odds': n_odds, 'with_popularity': n_pop,
            'odds_status': 'NO_ODDS' if n_odds == 0 else ('FULL' if n_odds == len(runners) else 'PARTIAL')}


def from_revision(rev):
    """Stored identity, or one rebuilt from the frozen revision (odds_as_of UNKNOWN: the HTML is not kept)."""
    if isinstance(rev.get('market_snapshot'), dict):
        return dict(rev['market_snapshot'], rebuilt=False)
    rk = (rev.get('prediction') or {}).get('ranking') or []
    e = identity(rev.get('race_id'), rev.get('source_fetched_at'), rev.get('source_snapshot_sha256'),
                 rev.get('post_time'), [{'win': x.get('win')} for x in rk])
    return dict(e, rebuilt=True)


def day(day_dir):
    day_dir = Path(day_dir)
    rows = []
    for p in sorted((day_dir / 'rev').glob('*.r*.json')):
        try:
            rev = json.loads(p.read_text())
        except (OSError, ValueError):
            continue
        e = from_revision(rev)
        rows.append({'race_key': rev.get('race_key'), 'revision_id': rev.get('revision_id'),
                     'edition': rev.get('edition'), **{k: e.get(k) for k in (
                         'snapshot_id', 'raw_sha256', 'fetched_at', 'odds_as_of', 'as_of_status', 'lag_s',
                         'min_to_post_from_fetch', 'with_odds', 'active', 'odds_status', 'rebuilt')}})
    prev = {}
    for r in rows:   # revisions in order r1, r2, ...: same HTML as the previous revision of the race?
        k = r['race_key']
        r['same_snapshot_as_previous'] = (k in prev and r['raw_sha256'] is not None and prev[k] == r['raw_sha256'])
        prev[k] = r['raw_sha256']
    return {'profile': PROFILE, 'day': day_dir.name, 'summary': summarize(rows), 'revisions': rows}


def summarize(rows):
    by_ed = {}
    for r in rows:
        by_ed.setdefault(r.get('edition') or '?', []).append(r)

    def block(rs):
        mt = [r['min_to_post_from_fetch'] for r in rs if r.get('min_to_post_from_fetch') is not None]
        lg = [r['lag_s'] for r in rs if r.get('lag_s') is not None]
        st = {}
        for r in rs:
            st[r.get('odds_status')] = st.get(r.get('odds_status'), 0) + 1
        ao = {}
        for r in rs:
            ao[r.get('as_of_status')] = ao.get(r.get('as_of_status'), 0) + 1
        return {'revisions': len(rs), 'odds_status': st, 'as_of_status': ao,
                'min_to_post_median': round(median(mt), 1) if mt else None,
                'min_to_post_min': min(mt) if mt else None, 'lag_s_median': median(lg) if lg else None,
                'same_snapshot_as_previous': sum(1 for r in rs if r.get('same_snapshot_as_previous')),
                'rebuilt': sum(1 for r in rs if r.get('rebuilt'))}
    out = block(rows)
    out['by_edition'] = {k: block(v) for k, v in sorted(by_ed.items())}
    ids = [r['snapshot_id'] for r in rows if r.get('snapshot_id')]
    out['duplicate_snapshot_ids'] = len(ids) - len(set(ids))
    return out


def md(o):
    s = o['summary']
    L = [f"# オッズ観測の識別（{o.get('day', '期間')}）", '',
         f"プロファイル {PROFILE}。証拠のみ（指数・順位・KRS・券面・精算・昇格判定は読まない）。",
         f"出典 {SOURCE}・券種 {ODDS_TYPE}。snapshot_id = RKT:<race_id>:WIN:<取得時刻>:<HTML sha256 先頭12桁>。", '',
         f"版の数 {s['revisions']}（保存済みの識別がなく凍結記録から作り直した {s['rebuilt']}）・"
         f"オッズの状態 {s['odds_status']}・「何時何分現在」の表示 {s['as_of_status']}",
         f"取得から発走まで 中央値 {s['min_to_post_median']}分（最短 {s['min_to_post_min']}分）・"
         f"表示時刻と取得の遅れ 中央値 {s['lag_s_median']}秒・前の版と同じ HTML {s['same_snapshot_as_previous']}・"
         f"snapshot_id の重複 {s['duplicate_snapshot_ids']}", '',
         '| 版 | 数 | オッズ | 現在表示 | 発走まで中央値(分) | 最短(分) | 前の版と同じ |', '|---|---|---|---|---|---|---|']
    for k, b in s['by_edition'].items():
        L.append(f"| {k} | {b['revisions']} | {b['odds_status']} | {b['as_of_status']} | {b['min_to_post_median']} | "
                 f"{b['min_to_post_min']} | {b['same_snapshot_as_previous']} |")
    L += ['', 'NO_ODDS＝凍結時に単勝オッズが1頭も無い（朝版は前夜の取得が多い）。UNKNOWN＝HTML を保存していない過去の版。']
    return '\n'.join(L) + '\n'


def write_daily(day_dir):
    o = day(day_dir)
    rd = Path(day_dir) / 'review'
    rd.mkdir(parents=True, exist_ok=True)
    (rd / 'market_snapshot.json').write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
    (rd / 'market_snapshot.md').write_text(md(o))
    return o['summary']


def period(root):
    rows = []
    for d in sorted(Path(root).glob('20[0-9][0-9]-[01][0-9]-[0-3][0-9]')):
        if (d / 'rev').is_dir():
            rows += day(d)['revisions']
    return {'profile': PROFILE, 'day': '期間', 'summary': summarize(rows), 'revisions': len(rows)}
