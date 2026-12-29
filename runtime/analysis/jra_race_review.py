"""JRA per-race review (1レースずつの反省) — RECORD ONLY, Production effect NONE.

Owner 2026-11-29 18:50 JST: 「各レース1つずつやって個別競馬場の個別レースの精度を上げるためにやってるので、
全レース1つずつやらせなさい。また永続的に実施させなさい」.

For every race of a JRA race day (bets, PAPER, no-bet, jump/scope-hold, technical failures) this builds one
machine review from frozen artifacts only:
  FINAL (runtime/final_artifacts), result + settlement (runtime/results), AUTO review (runtime/reviews_auto),
  official results history (runtime/jra_results_history: popularity, passing, last 3F, going),
  multi-primary shadow (runtime/jra_multi_primary/summary.json), race-day plan (distance/surface/title).

Outputs
  runtime/jra_race_reviews/<D>/<race_id>.json   public: horse numbers, ranks, roles, failure, PFS, condition key.
                                                  NO paid-source text or values (BB/KB/TSL bands stay private).
  runtime/jra_race_reviews/ledger.json            one row per race_id (idempotent upsert), incl. backfilled days.
  <private_dir>/<race_id>.md                      private: adds BB/KB/TSL bands of the top-3 and W heads.

Weakness types are fixed, rule-based labels (no result-fitted thresholds).  Index "cause candidates" are
post-result diagnostics and always carry 後知恵・要検証; a single race never concludes anything.

  python3 runtime/analysis/jra_race_review.py day 2026-11-29 --private-dir ../keibametrics-private-evidence/jra/review/races
  python3 runtime/analysis/jra_race_review.py backfill --since 2026-10-01      # ledger only, flagged backfill
  python3 runtime/analysis/jra_race_review.py venue-summary [--date D]
"""
import argparse, glob, json, math, os, re, sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RT = ROOT / 'runtime'
sys.path.insert(0, str(Path(__file__).resolve().parent))
import jra_pack_timing as T  # noqa: E402
OUT = RT / 'jra_race_reviews'
LEDGER = OUT / 'ledger.json'
PROFILE = 'KM-JRA-PER-RACE-REVIEW-v1'
VENUE_JA = {'SAP': '札幌', 'HKD': '函館', 'FKS': '福島', 'NGT': '新潟', 'TKY': '東京', 'NKY': '中山',
            'CKO': '中京', 'CHK': '中京', 'KYO': '京都', 'HSN': '阪神', 'KOK': '小倉', 'KKR': '小倉'}
# Grade labels are not in the race-day plan titles; a small fixed map of names (Owner-facing label only).
GRADE = {'ジャパンカップ': 'G1', '天皇賞': 'G1', '菊花賞': 'G1', '秋華賞': 'G1', 'エリザベス女王杯': 'G1',
         'マイルチャンピオンシップ': 'G1', 'マイルCS': 'G1', '京阪杯': 'G3', '京都2歳': 'G3',
         '東京スポーツ杯2歳': 'G2', 'アルゼンチン共和国杯': 'G2', '富士ステークス': 'G2', 'スワンステークス': 'G2',
         'デイリー杯2歳': 'G2', 'アルテミス': 'G3', 'ファンタジー': 'G3', 'みやこステークス': 'G3',
         '武蔵野ステークス': 'G3', '福島記念': 'G3', '京王杯2歳': 'G2', 'シリウス': 'G3', '府中牝馬': 'G2',
         'アイルランドトロフィー': 'G2', '毎日王冠': 'G2', '京都大賞典': 'G2', 'サウジアラビアロイヤルカップ': 'G3',
         '新潟記念': 'G3', 'オールカマー': 'G2'}
INDICES = ('ZAI_WIN', 'ZAI_PLACE', 'TPI', 'F3S', 'SRI', 'T3I')
BASES = ('BVI', 'CFI', 'GCI', 'VMI', 'SSI', 'HPI', 'KGI', 'RFI', 'CSI', 'PRI', 'JTI', 'TRI', 'BWI')


def jload(p, default=None):
    try:
        with open(p, encoding='utf-8') as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return default


def d8(date):
    return date.replace('-', '')


def iso(date8):
    return f'{date8[:4]}-{date8[4:6]}-{date8[6:]}'


# ---------------------------------------------------------------- condition key
def class_of(title):
    t = title or ''
    for k, g in GRADE.items():
        if k in t:
            return g
    if '障害' in t:
        return '障害'
    for k, v in (('新馬', '新馬'), ('未勝利', '未勝利'), ('1勝', '1勝'), ('2勝', '2勝'), ('3勝', '3勝'),
                 ('オープン', 'OP')):
        if k in t:
            return v
    return '不明'


def dist_band(m):
    if not m:
        return '不明'
    m = int(m)
    if m <= 1400:
        return '短距離(〜1400)'
    if m <= 1800:
        return 'マイル(1500〜1800)'
    if m <= 2200:
        return '中距離(1900〜2200)'
    return '長距離(2300〜)'


def surface_of(s):
    s = s or ''
    if '障' in s or '→' in s:
        return '障害'
    return '芝' if '芝' in s else ('ダ' if 'ダ' in s else '不明')


def plan_meta(date):
    """race_id -> {surface, distance_m, field_size, title} from the race-day plan."""
    d = jload(RT / 'jra_race_day_plan' / f'{date}.json', {}) or {}
    out = {}
    sd = ((d.get('automatic_generation') or {}).get('source_discovery') or {})
    for v in sd.get('venues') or []:
        vid = v.get('venue_id')
        for r in v.get('races') or []:
            rid = f"KM-JRA-{vid}-{d8(date)}-R{int(r['race_no']):02d}"
            out[rid] = {'surface': surface_of(r.get('surface')), 'distance_m': r.get('distance_m'),
                        'field_size': r.get('field_size'), 'title': r.get('title')}
    return out


def history_races(date):
    d = jload(RT / 'jra_results_history' / date[:4] / f'{date}.json', {}) or {}
    return {r['race_id']: r for r in d.get('races') or [] if r.get('race_id')}


def official_going(date):
    """venue name -> {'turf','dirt','condition_at'} from the last same-day JRA official 馬場 observation.

    The JRA 馬場 page names the meeting day but its going can still be the previous Friday-noon announcement
    (12/06: every observation carried condition_at「12月4日（金曜）正午」while 阪神 and 中京 turned 稍重〜重).
    condition_at is kept so build() can tell a race-day announcement from a stale one."""
    d = jload(RT / 'jra_official_daily' / f'{date}.json', {}) or {}
    y, m, dd = date.split('-')
    tag = f'{int(m)}月{int(dd)}日'
    out = {}
    for o in d.get('observations') or []:
        for b in o.get('baba') or []:
            if tag in (b.get('meeting') or ''):
                for ja in VENUE_JA.values():
                    if ja in b['meeting']:
                        out[ja] = dict(b.get('going') or {}, condition_at=b.get('condition_at'))
    return out


def condition_at_is_race_day(condition_at, date):
    """True only when the JRA 馬場 announcement time names the race day itself (e.g. 「12月6日（日曜）8時30分」)."""
    m = re.search(r'(\d{1,2})月(\d{1,2})日', condition_at or '')
    if not m:
        return False
    _, mm, dd = date.split('-')
    return (int(m.group(1)), int(m.group(2))) == (int(mm), int(dd))


def going_provenance(hist_going, obs, surface, date):
    """(going used in condition_key, provenance dict).  Drive 精読 2026-12-06 司令部13 P0:
    the review ledger showed 阪神12R・中京4〜12R with a stale 12/4-noon going. Post-race review uses the
    official result going; a same-day announcement is labelled provisional; an announcement older than
    the race day is kept only as a stale observation and never enters condition_key."""
    if hist_going:
        return hist_going, {'going_source': 'OFFICIAL_RESULT', 'going_provisional': False}
    obs = obs or {}
    g = obs.get('turf') if surface == '芝' else (obs.get('dirt') if surface == 'ダ' else None)
    if not g:
        return None, {'going_source': 'NONE', 'going_provisional': True}
    ca = obs.get('condition_at')
    if condition_at_is_race_day(ca, date):
        return g, {'going_source': 'DAILY_OBSERVATION_RACE_DAY', 'going_provisional': True,
                   'going_condition_at': ca}
    return None, {'going_source': 'DAILY_OBSERVATION_STALE', 'going_provisional': True,
                  'going_condition_at': ca, 'going_observed_stale': g}


def condition_key(venue, surface, dist, cls, going):
    return '・'.join([venue, surface, str(dist or '不明'), cls, going or '馬場不明'])


def band_key(venue, surface, dist):
    return '・'.join([venue, surface, dist_band(dist)])


# ---------------------------------------------------------------- per-race facts
def live(final, col):
    return [str(x['runner_id']) for x in final.get('role_registry') or []
            if x.get('column') == col and x.get('status') in ('CORE', 'PROTECTED')]


def rank_class(rank, in_role):
    if rank is None:
        return 'NA'
    if rank <= 3:
        return 'TOP3_IN' if in_role else 'TOP3_OUT'
    if rank <= 6:
        return 'RANK4_6_IN' if in_role else 'RANK4_6'
    return 'RANK7P_IN' if in_role else 'RANK7P'


def index_ranks(final):
    """runner -> {index: rank among field (1 = best)} plus raw values (public: ranks only)."""
    runners = (((final.get('final_prediction_package') or {}).get('index_provenance_replay') or {})
               .get('runners') or {})
    vals = defaultdict(dict)
    for h, t in runners.items():
        dt = t.get('derived_index_trace') or {}
        for k in INDICES:
            v = (dt.get(k) or {}).get('value')
            if isinstance(v, (int, float)):
                vals[k][str(h)] = v
        for k in BASES:
            v = (t.get('base_final_values') or {}).get(k)
            if isinstance(v, (int, float)):
                vals[k][str(h)] = v
    ranks = defaultdict(dict)
    for k, m in vals.items():
        order = sorted(m, key=lambda h: (-m[h], int(h) if h.isdigit() else 0))
        for i, h in enumerate(order, 1):
            ranks[h][k] = i
    return ranks, vals


def cause_candidates(ranks, horse, static_rank):
    """Indices that ranked the horse in the top 3 while Static did not (post-result, 後知恵・要検証)."""
    if static_rank is None or static_rank <= 3:
        return []
    r = ranks.get(str(horse)) or {}
    hits = sorted([(v, k) for k, v in r.items() if v <= 3])
    return [f'{k}={v}位' for v, k in hits][:4]


def mp_rows():
    s = jload(RT / 'jra_multi_primary' / 'summary.json', {}) or {}
    return {r['race_id']: r for r in s.get('forward_races') or []}


def pace_from_passing(hist, top3):
    """Coarse 決着の型 from official first-corner positions (estimate, not lap-based)."""
    if not hist:
        return None
    runners = {int(r['horse_no']): r for r in hist.get('runners') or [] if r.get('horse_no') is not None}
    n = len(runners) or 1
    pos = []
    for h in top3:
        p = (runners.get(int(h)) or {}).get('passing') or []
        if p:
            pos.append(p[0])
    if len(pos) < 2:
        return None
    avg = sum(pos) / len(pos)
    kind = '前残り' if avg <= n / 3 else ('差し・追込' if avg >= n / 2 else '中団')
    return {'top3_first_corner': pos, 'field': n, 'type': kind, 'basis': '公式通過順からの推定（ラップ未使用）'}


def tied_slots(res, hist):
    """{1|2|3: [runner ids]} for the places a dead heat touches, else {}.

    A runner with official finish f in a block of n holds places f .. f+n-1 (2着同着 2,2,4 → both can be 2nd or 3rd).
    Official finishes first; without them, the separately paid trifectas of the result."""
    fin = {str(r['horse_no']): r['finish'] for r in (hist or {}).get('runners') or []
           if r.get('horse_no') is not None and r.get('finish')}
    if fin:
        size = {f: list(fin.values()).count(f) for f in fin.values()}
        slots = {i: [h for h, f in fin.items() if f <= i < f + size[f]] for i in (1, 2, 3)}
    else:
        tri = (((res or {}).get('official_result') or {}).get('payouts') or {}).get('TRIFECTA')
        sels = [[str(x) for x in t.get('selection') or []] for t in tri] if isinstance(tri, list) else []
        slots = {i: list(dict.fromkeys(x[i - 1] for x in sels if len(x) == 3)) for i in (1, 2, 3)}
    return {i: sorted(v, key=int) for i, v in slots.items() if len(v) > 1}


def representative(p):
    """The runner that labels this place: at a dead heat the best Static runner among those in the role, else among
    all tied, so labels never depend on the listed order (per place, not a joint order)."""
    return min(p.get('tied') or [p], key=lambda t: (not t.get('in_role'), t.get('static_rank') or 99))


def weakness_types(rec):
    """Fixed rule-based labels used for the venue/condition accumulation (no thresholds fitted to results)."""
    t = []
    st = rec['state_class']
    if st != 'PREDICTED':
        t.append(st)
    w, s, th = (representative(rec[k]) for k in ('winner', 'second', 'third'))
    if rec.get('w_count') is not None and w.get('static_rank') is not None:
        wc = w['class']
        if wc == 'TOP3_OUT':
            t.append('W_ROLE_MISS_SINGLE' if rec['w_count'] == 1 else 'W_ROLE_MISS')
        elif wc in ('RANK4_6', 'RANK4_6_IN'):
            t.append('WIN_RANK4_6')
        elif wc in ('RANK7P', 'RANK7P_IN'):
            t.append('WIN_RANK7P')
        if w.get('in_role') and not s.get('in_role'):
            t.append('P2_MISS_WITH_W_HIT')
        if s.get('static_rank') and s['static_rank'] >= 7:
            t.append('SECOND_RANK7P')
        if w.get('in_role') and s.get('in_role') and not th.get('in_role'):
            t.append('P3_MISS_WITH_PAIR_HIT')
    if rec.get('hit') and (rec.get('pfs') or 0) < 100:
        t.append('HIT_BUT_LOSS')
    if rec.get('info_gaps'):
        t.append('INFO_GAP')
    return t


def pack_sources(rid, final=None):
    """Sources of the pack the FINAL consumed (by its recorded pack_sha256; the file on disk when it matches,
    else the git version with that sha). Without a FINAL, the file on disk."""
    if final:
        p = T.pack_for_final(ROOT, rid, final)
        if p is None:
            return {"BLOODB-": None, "KEIBABOOK-": None, "TSL-": None, "_binding": "UNVERIFIED"}, {}
    else:
        p = jload(RT / 'jra_supplemental_packs' / f'{rid}.json', {}) or {}
    ids = [s['source_id'] for s in p['sources']] if T._valid_pack(p, rid) else []
    have = {k: any(i.startswith(k) for i in ids) for k in ('BLOODB-', 'KEIBABOOK-', 'TSL-')}
    return have, p.get('runner_features') or {}


def build(rid, date, meta, hist, going, mp, status_row=None):
    venue_id = rid.split('-')[2]
    venue = VENUE_JA.get(venue_id, venue_id)
    m = meta.get(rid) or {}
    h = hist.get(rid) or {}
    hr = h.get('race') or {}
    surface = m.get('surface') or surface_of(hr.get('going_surface'))
    if hr.get('obstacle'):
        surface = '障害'
    dist = m.get('distance_m') or hr.get('distance_m')
    title = m.get('title') or hr.get('race_name')
    cls = class_of(title if title else hr.get('class_text'))
    g, gprov = going_provenance(hr.get('going'), going.get(venue), surface, date)
    final = jload(RT / 'final_artifacts' / f'{rid}.json')
    res = jload(RT / 'results' / f'{rid}.json')
    auto = jload(RT / 'reviews_auto' / f'{rid}-AUTO.json') or {}
    state = (status_row or {}).get('state')
    top3 = None
    if res:
        top3 = ((res.get('official_result') or {}).get('finish_order') or [])[:3]
    if not top3:
        top3 = auto.get('official_top3') or (status_row or {}).get('official_top3') or []
    if not top3 and h:
        top3 = [r['horse_no'] for r in sorted(h.get('runners') or [], key=lambda r: r.get('finish') or 99)
                if r.get('finish')][:3]
    top3 = [str(x) for x in top3]
    pop = {str(r['horse_no']): r.get('popularity') for r in h.get('runners') or [] if r.get('horse_no') is not None}
    last3f = {str(r['horse_no']): r.get('last3f') for r in h.get('runners') or [] if r.get('horse_no') is not None}
    rec = {'profile': PROFILE, 'race_id': rid, 'date': date, 'venue': venue, 'venue_id': venue_id,
           'surface': surface, 'distance_m': dist, 'class': cls, 'title': title, 'going': g,
           'field_size': m.get('field_size') or hr.get('field_size'),
           'condition_key': condition_key(venue, surface, dist, cls, g), 'band_key': band_key(venue, surface, dist),
           'state': state, 'production_effect': 'NONE', 'record_only': True, **gprov}
    ranks, vals = ({}, {})
    if final:
        rank = [str(x) for x in (final.get('static_prediction') or {}).get('ranking') or []]
        roles = {c: live(final, c) for c in ('W', 'P2', 'P3')}
        ranks, vals = index_ranks(final)
        rec['state_class'] = 'PREDICTED'
        rec['w_count'] = len(roles['W'])
        rec['roles'] = roles
        rec['static_top6'] = rank[:6]
        tk = (final.get('final_ticket') or {})
        rec['ticket_count'] = len(tk.get('tickets') or [])
        rec['no_bet'] = bool(tk.get('no_bet'))
        aki = ((final.get('static_prediction') or {}).get('aki_jra_v21') or {})
        rec['aki_total'] = aki.get('total')
    else:
        rank, roles = [], {'W': [], 'P2': [], 'P3': []}
        rec['state_class'] = {'AKI_NO_BET': 'AKI_NO_BET', 'SCOPE_HOLD': 'SCOPE_HOLD'}.get(state, 'NO_FINAL')
        rec['w_count'] = None
        term = jload(RT / 'jra_no_bet_terminals' / f'{rid}-LIVE-R1.json') or {}
        diag = (((term.get('failure_report') or {}).get('aki_selection_failure') or {}).get('diagnostic') or {})
        if diag.get('columns'):
            roles = {c: [str(x) for x in diag['columns'].get(c) or []] for c in ('W', 'P2', 'P3')}
            rec['roles'] = roles
            rec['no_bet_reason'] = term.get('decision_reason')
    places = []
    tied = tied_slots(res, h)
    def place(horse, col):
        sr = (rank.index(horse) + 1) if horse in rank else None
        inr = bool(horse and horse in roles.get(col, []))
        return {'horse_no': horse, 'popularity': pop.get(horse) if horse else None, 'static_rank': sr,
                'role_col': col, 'in_role': inr, 'class': rank_class(sr, inr) if final else 'NO_FINAL',
                'roles_held': [c for c in ('W', 'P2', 'P3') if horse in roles.get(c, [])],
                'last3f': last3f.get(horse) if horse else None,
                'index_ranks': {k: v for k, v in (ranks.get(horse) or {}).items() if k in INDICES + ('BVI',)},
                'cause_candidates_post_result': cause_candidates(ranks, horse, sr)}

    for i, key in enumerate(('winner', 'second', 'third')):
        col = ('W', 'P2', 'P3')[i]
        p = place(top3[i] if i < len(top3) else None, col)
        if i + 1 in tied:  # 同着: the place keeps the listed runner; labels use representative(p)
            p['tied'] = [{k: v for k, v in place(t, col).items() if k != 'index_ranks'} for t in tied[i + 1]]
            p['in_role_any_tied'] = any(t['in_role'] for t in p['tied'])
        rec[key] = p
        places.append(p)
    st = (res or {}).get('settlement') or {}
    inv = st.get('effective_investment') if st.get('effective_investment') is not None else st.get('total_investment')
    pay = st.get('total_payout')
    rec['investment'] = inv or 0
    rec['payout'] = pay or 0
    rec['pfs'] = round(st['pfs'], 1) if isinstance(st.get('pfs'), (int, float)) and inv else None
    rec['profit_loss'] = st.get('profit_loss', 0) or 0
    rec['hit'] = bool(pay)
    fl = auto.get('failure_localization') or {}
    rec['first_failure'] = fl.get('first_material_failure') or ('NO_FINAL' if not final else None)
    rec['independent_role_failures'] = fl.get('independent_role_failures') or []
    rec['no_bet_reason'] = rec.get('no_bet_reason') or fl.get('no_bet_reason')
    mpr = mp.get(rid) or {}
    rec['multi_primary'] = {k: {'investment': (mpr.get(k) or {}).get('investment'), 'payout': (mpr.get(k) or {}).get('payout'),
                                'pfs': (mpr.get(k) or {}).get('pfs')} for k in ('MP-A', 'MP-B') if mpr.get(k)}
    have, feats = pack_sources(rid, final)
    if final:
        rec['pack_binding'] = have.get('_binding', 'MATCHED')
    rec['sources'] = {'BB': have['BLOODB-'], 'KB': have['KEIBABOOK-'], 'TSL': have['TSL-']}
    rec['info_gaps'] = [k for k, v in rec['sources'].items() if v is False] if final else []
    # TSL publishes ~09:00-09:25; an intent built before the day's first TSL pack reached main could not carry
    # it (structural, P1). TSL present for the day but not in this pack stays P0 (weekday review 2026-12-02).
    rec['tsl_timing'] = T.tsl_timing(rid, final, ROOT) if final and rec['info_gaps'] == ['TSL'] else None
    rec['pace'] = pace_from_passing(h, top3)
    rec['history_available'] = bool(h)
    rec['weakness_types'] = weakness_types(rec)
    rec['p0'], rec['p1'], rec['p2'] = judge(rec)
    rec['_private_bands'] = ({} if rec.get('pack_binding') == 'UNVERIFIED'
                             else private_bands(feats, top3, roles.get('W', [])))
    return rec


def private_bands(feats, top3, w):
    out = {}
    for h in list(dict.fromkeys([*top3, *w])):
        f = feats.get(str(h)) or {}
        out[str(h)] = {k: (v or {}).get('category') for k, v in f.items()}
    return out


def _r(p):
    return f"{p.get('horse_no')}番(Static {p.get('static_rank') or '-'}位・{p.get('popularity') or '?'}人気)"


def judge(rec):
    """P0/P1/P2 one-liners from fixed rules (no result-fitted cutoffs)."""
    p0, p1, p2 = [], [], []
    sc = rec['state_class']
    # P0 = acquisition / calculation / settlement defects only. Policy holds (jump races, PAPER) are expected
    # outcomes of fixed rules and are listed in rec['holds'] (weekday review 2026-12-02).
    if sc == 'SCOPE_HOLD':
        rec.setdefault('holds', []).append('障害戦は専用エンジンの範囲外（SCOPE_HOLD）で予測なし。運用上の想定どおりで、失ったのは予測機会のみ')
    elif sc == 'NO_FINAL':
        p0.append('FINAL が無い（予測を出せなかった）。status / Actions の原因を確認')
    if rec.get('pack_binding') == 'UNVERIFIED':
        p0.append('FINALの入力束を照合できず、情報源の有無は未確認')
    elif rec.get('info_gaps'):
        if rec.get('tsl_timing') == T.TSL_UNPUBLISHED:
            p1.append('情報の欠け（構造）：予測の入力を作った時刻に、その日の TSL はまだ取り込まれていなかった（TSL の公開は 09:00〜09:25 頃）')
        elif rec.get('tsl_timing') == T.TSL_SKIPPED:
            p0.append('FINAL が使ったパックに TSL が無い：その日の TSL は入力を作る前に取り込まれていたが、このレースのパックが直前更新の対象から外れた')
        else:
            p0.append('FINAL が使ったパックに ' + '・'.join(rec['info_gaps']) + ' が無い（情報の欠け）')
    if not rec.get('history_available'):
        p0.append('公式成績（人気・通過順・上がり3F）が未収集。夜の公式成績収集後に補完する')
    w, s, t = (representative(rec[k]) for k in ('winner', 'second', 'third'))
    if sc == 'AKI_NO_BET':
        cols = rec.get('roles') or {}
        p1.append(f"AKI 単頭禁止で見送り（W・P2 列が空）。1着 {w.get('horse_no')}番は P3 列に{'あり' if w.get('horse_no') in cols.get('P3', []) else 'なし'}")
    if sc == 'PREDICTED':
        wc = w['class']
        if wc == 'TOP3_OUT':
            p1.append(f"役割の失敗：1着 {_r(w)} が Static 上位3頭なのに W 外（W={rec['w_count']}頭）")
        elif wc.startswith('RANK4_6'):
            p1.append(f"役割の幅：1着 {_r(w)} が Static 4〜6位{'（W内）' if w.get('in_role') else '（W外）'}")
        elif wc.startswith('RANK7P'):
            p1.append(f"順位（指数）の問題：1着 {_r(w)} が Static 7位以下")
        elif w.get('in_role') and not s.get('in_role'):
            p1.append(f"2着の捕捉：1着は W 内だが 2着 {_r(s)} が P2 外")
        elif w.get('in_role') and s.get('in_role') and not t.get('in_role'):
            p1.append(f"3着の捕捉：1・2着は役割内だが 3着 {_r(t)} が P3 外")
        elif rec.get('hit') and (rec.get('pfs') or 0) < 100:
            p1.append(f"券面：的中したが回収率 {rec['pfs']}%（的中赤字）。点数 {rec.get('ticket_count')}")
        elif rec.get('no_bet'):
            p1.append('券面：MEC 予算超過などで見送り（' + str(rec.get('no_bet_reason') or rec.get('first_failure')) + '）')
        elif rec.get('hit'):
            p1.append(f"的中（回収率 {rec['pfs']}%）。弱点なし（券面の厚みのみ要確認）")
        else:
            p1.append(f"最初の失敗：{rec.get('first_failure')}")
        if wc != 'TOP3_OUT' and not wc.startswith('RANK') and not s.get('in_role') and not p1[0].startswith('2着'):
            p2.append(f"2着 {_r(s)} が P2 外")
        if s.get('static_rank') and s['static_rank'] >= 7 and not any('2着' in x for x in p1 + p2):
            p2.append(f"2着 {_r(s)} が Static 7位以下")
        if not t.get('in_role') and not any('3着' in x for x in p1):
            p2.append(f"3着 {_r(t)} が P3 外")
        cc = w.get('cause_candidates_post_result') or []
        if cc:
            p2.append('1着を上位に置いていた指数：' + '・'.join(cc) + '（後知恵・要検証）')
    return p0[:3], p1[:3], p2[:3]


# ---------------------------------------------------------------- ledger
def ledger_row(rec, backfill=False):
    return {'race_id': rec['race_id'], 'date': rec['date'], 'venue': rec['venue'], 'condition_key': rec['condition_key'],
            'band_key': rec['band_key'], 'state_class': rec['state_class'], 'first_failure': rec.get('first_failure'),
            'w_count': rec.get('w_count'), 'field_size': rec.get('field_size'),
            'winner_tied_static_ranks': ([t.get('static_rank') for t in rec['winner']['tied']]
                                         if isinstance(rec['winner'].get('tied'), list) else None),
            'winner': {k: rec['winner'].get(k) for k in ('horse_no', 'static_rank', 'popularity', 'class')},
            'second': {k: rec['second'].get(k) for k in ('horse_no', 'static_rank', 'popularity', 'class')},
            'third': {k: rec['third'].get(k) for k in ('horse_no', 'static_rank', 'popularity', 'class')},
            'cause_candidates_post_result': rec['winner'].get('cause_candidates_post_result') or [],
            'weakness_types': rec['weakness_types'], 'investment': rec['investment'], 'payout': rec['payout'],
            'pfs': rec['pfs'],
            'mp_pfs': {k: v.get('pfs') for k, v in (rec.get('multi_primary') or {}).items()},
            'going_source': rec.get('going_source'),
            'hypothesis': rec.get('hypothesis'), 'backfill': backfill,
            **({'pack_binding': rec['pack_binding']} if 'pack_binding' in rec else {})}


def load_ledger():
    return jload(LEDGER, None) or {'profile': PROFILE + '-LEDGER', 'production_effect': 'NONE', 'record_only': True,
                                   'note': 'backfill=true rows were written after results were known (結果既知の後付け記録)。'
                                           '弱点の数え上げにのみ使い、前向き評価には使わない。', 'rows': []}


def upsert(ledger, rows):
    by = {r['race_id']: r for r in ledger['rows']}
    for r in rows:
        old = by.get(r['race_id'])
        if old and old.get('backfill') is False and r.get('backfill'):
            continue    # a same-day review row is never replaced by a backfill row
        by[r['race_id']] = r
    ledger['rows'] = sorted(by.values(), key=lambda r: (r['date'], r['race_id']))
    return ledger


def history_for(ledger, rec):
    """Earlier rows with the same condition key / same venue x surface x distance band."""
    prev = [r for r in ledger['rows'] if r['date'] < rec['date'] and r['state_class'] == 'PREDICTED']
    same = [r for r in prev if r['condition_key'] == rec['condition_key']]
    band = [r for r in prev if r['band_key'] == rec['band_key']]
    cnt = Counter(t for r in band for t in r['weakness_types'])
    repeat = [t for t in rec['weakness_types'] if cnt.get(t)]
    return {'same_condition_races': len(same), 'same_band_races': len(band),
            'same_band_weakness_counts': dict(cnt.most_common(6)),
            'repeating_in_band': {t: cnt[t] for t in repeat},
            'same_band_pfs': _pfs([r for r in band if r.get('investment')])}


def _pfs(rows):
    inv = sum(r.get('investment') or 0 for r in rows)
    pay = sum(r.get('payout') or 0 for r in rows)
    return {'races': len(rows), 'investment': inv, 'payout': pay, 'pfs': round(100 * pay / inv, 1) if inv else None}


def _field_size(r):
    """頭数（3頭以上の整数）。小数・無限大・真偽値・数字以外の文字列は不明として扱う（CP081：5.8→5 の切捨てと
    inf での OverflowError を防ぐ）。"""
    v = r.get('field_size')
    if isinstance(v, bool):
        return None
    if isinstance(v, int):
        n = v
    elif isinstance(v, float) and math.isfinite(v) and v.is_integer():
        n = int(v)
    elif isinstance(v, str) and v.strip().isdigit():
        n = int(v.strip())
    else:
        return None
    return n if n >= 3 else None


_TOP3 = ('TOP3_IN', 'TOP3_OUT')
_NOT_TOP3 = ('RANK4_6', 'RANK4_6_IN', 'RANK7P', 'RANK7P_IN')


def _winner_top3_credit(r, n):
    """勝馬が Static 上位3頭に入った件数（0〜1）。判定できない行は None（観測にも期待にも入れない）。
    1着同着は同着馬の Static 順位で等分する（CP081：記載順で 1 件／0 件が入れ替わる問題）。
    同着情報の無い旧行は記載された勝馬だけで数える（legacy_tie_info_unavailable に件数を残す）。"""
    tied = r.get('winner_tied_static_ranks')
    if isinstance(tied, list):
        if not tied or any(type(x) is not int or not 1 <= x <= n for x in tied):
            return None
        return sum(x <= 3 for x in tied) / len(tied)
    w = r.get('winner') or {}
    sr = w.get('static_rank')
    if sr is not None:
        if type(sr) is not int or not 1 <= sr <= n:
            return None
        return 1.0 if sr <= 3 else 0.0
    c = w.get('class')
    if c in _TOP3:
        return 1.0
    if c in _NOT_TOP3:
        return 0.0
    return None


def size_null(rows):
    """Drive 精読 2026-12-29 HQ3_JRA_CP080/CP081（記録のみ、本番・券面・3R蓄積ルールは不変）。
    競走をまたいだ当たり外れの数は頭数で大きく動く（CP080：IIF 36経路の到達 AUC 0.634 に対し頭数だけで 0.635、
    同頭数内では 0.545）。場・帯の弱点の数え上げに、頭数だけの無技能対照（Static 上位3頭に勝馬が入る確率 3/n）の
    期待件数を並べる。CP081 の指摘で、観測と期待は「頭数と勝馬の Static 順位がともに判定できる行」だけで並べる
    （順位不明の行が期待だけに 3/n を足す問題を解消）。頭数を持つ全行の期待は uniform_expected_all_sized に別記。"""
    sized = [(r, _field_size(r)) for r in rows]
    known = [(r, n) for r, n in sized if n]
    paired = [(n, c) for n, c in ((n, _winner_top3_credit(r, n)) for r, n in known) if c is not None]
    return {'races_with_field_size': len(known), 'races_without_field_size': len(sized) - len(known),
            'field_size_counts': {str(n): c for n, c in sorted(Counter(n for _, n in known).items())},
            'paired_races': len(paired), 'unresolved_with_field_size': len(known) - len(paired),
            'legacy_tie_info_unavailable': sum(1 for r, _ in known if 'winner_tied_static_ranks' not in r),
            'uniform_expected_all_sized': round(sum(3 / n for _, n in known), 2) if known else None,
            'winner_static_top3_observed': round(sum(c for _, c in paired), 2) if paired else None,
            'winner_static_top3_uniform_expected': round(sum(3 / n for n, _ in paired), 2) if paired else None,
            'note': '頭数・勝馬順位がともに判定できる行だけで観測と 3/n 期待を並べる。1着同着は等分、同着情報の無い旧行は'
                    '記載勝馬のみ。3/n は無技能対照で、検定・採否には使わない'}


def venue_summary(ledger, date=None, min_races=3):
    """venue -> weakness type -> count (and band-level), for the 3-race accumulation rule (2R(d))."""
    rows = [r for r in ledger['rows'] if r['state_class'] == 'PREDICTED' and (date is None or r['date'] <= date)]
    out = {}
    for v in sorted({r['venue'] for r in rows}):
        vr = [r for r in rows if r['venue'] == v]
        cnt = Counter(t for r in vr for t in r['weakness_types'])
        bands = defaultdict(Counter)
        for r in vr:
            for t in r['weakness_types']:
                bands[r['band_key']][t] += 1
        out[v] = {'races': len(vr), 'weakness': dict(cnt.most_common()),
                  'eligible_types': sorted(t for t, n in cnt.items() if n >= min_races),
                  'today': dict(Counter(t for r in vr if r['date'] == date for t in r['weakness_types'])) if date else None,
                  'bands': {b: dict(c.most_common(4)) for b, c in sorted(bands.items())},
                  'pfs': _pfs([r for r in vr if r.get('investment')]),
                  'size_null': size_null(vr)}
    return out


# ---------------------------------------------------------------- outputs
def public(rec):
    return {k: v for k, v in rec.items() if not k.startswith('_')}


def going_note(rec):
    src = rec.get('going_source')
    if src == 'OFFICIAL_RESULT':
        return f"JRA確定成績（{rec.get('going')}）"
    if src == 'DAILY_OBSERVATION_RACE_DAY':
        return f"当日のJRA馬場発表 {rec.get('going_condition_at')}（{rec.get('going')}、暫定・確定成績の取込後に更新）"
    if src == 'DAILY_OBSERVATION_STALE':
        return (f"JRA馬場発表が {rec.get('going_condition_at')} のまま（{rec.get('going_observed_stale')}）。"
                "当日の確定馬場ではないため条件キーは馬場不明。確定成績の取込後に更新")
    return '未取得（確定成績の取込後に更新）'


def md(rec, hist):
    def status(key):
        flag = rec['sources'][key]
        if flag is None:
            return '未確認'
        return '有' if flag else '無'
    w, s, t = rec['winner'], rec['second'], rec['third']
    L = [f"# {rec['race_id']} {rec['venue']}{rec['race_id'][-2:]}R {rec.get('title') or ''}", '',
         f"- 条件キー：{rec['condition_key']}（帯：{rec['band_key']}）／頭数 {rec.get('field_size')}／状態 {rec.get('state')}",
         f"- 馬場の出典：{going_note(rec)}",
         f"- 決着の型：{(rec.get('pace') or {}).get('type', '未取得')} {('1角 ' + str(rec['pace']['top3_first_corner'])) if rec.get('pace') else ''}",
         f"- 役割：W={rec.get('roles', {}).get('W')} P2={rec.get('roles', {}).get('P2')} P3={rec.get('roles', {}).get('P3')}",
         f"- Static 上位6：{rec.get('static_top6')}", '', '| 着 | 馬番 | 人気 | Static | 役割 | 分類 | 上がり3F | ZAI_WIN/TPI/BVI 順位 |',
         '|---|---|---|---|---|---|---|---|']
    for lab, p in (('1着', w), ('2着', s), ('3着', t)):
        ir = p.get('index_ranks') or {}
        L.append(f"| {lab} | {p.get('horse_no')} | {p.get('popularity') or '?'} | {p.get('static_rank') or '-'} | "
                 f"{'/'.join(p.get('roles_held') or []) or '-'} | {p.get('class')} | {p.get('last3f') or '?'} | "
                 f"{ir.get('ZAI_WIN', '-')}/{ir.get('TPI', '-')}/{ir.get('BVI', '-')} |")
    L += ['', f"- 券面：{rec.get('ticket_count', 0)}点・投資 {rec['investment']}円・払戻 {rec['payout']}円・回収率 "
              f"{rec['pfs'] if rec['pfs'] is not None else '-'}%・純損益 {rec['profit_loss']}円",
          f"- 複系主戦の並走：" + ('、'.join(f"{k} {v.get('payout')}/{v.get('investment')}円（{v.get('pfs')}%）"
                                     for k, v in (rec.get('multi_primary') or {}).items()) or 'なし'),
          f"- 最初の失敗（機械）：{rec.get('first_failure')}／独立の役割失敗：{rec.get('independent_role_failures')}",
          f"- 情報：BB={status('BB')} KB={status('KB')} "
          f"TSL={status('TSL')}", '', '## 有料・外部情報の帯域（private のみ）']
    for h, b in (rec.get('_private_bands') or {}).items():
        L.append(f"- {h}番：" + ('、'.join(f'{k}={v}' for k, v in b.items()) or 'パックなし'))
    L += ['', '## P0', *(f'- {x}' for x in rec['p0'] or ['なし']), *(['', '## 方針による保留（P0 ではない）', *(f'- {x}' for x in rec['holds'])] if rec.get('holds') else []), '', '## P1', *(f'- {x}' for x in rec['p1'] or ['なし']),
          '', '## P2', *(f'- {x}' for x in rec['p2'] or ['なし']), '', '## 同じ条件・同じ帯の過去（ledger）',
          f"- 同じ条件キー {hist['same_condition_races']}R／同じ帯 {hist['same_band_races']}R（帯の回収率 {hist['same_band_pfs']['pfs']}%）",
          f"- 帯の弱点の累計：{hist['same_band_weakness_counts']}",
          f"- 今回の弱点のうち帯で繰り返しているもの：{hist['repeating_in_band'] or 'なし'}",
          f"- 弱点ラベル：{rec['weakness_types']}", '',
          *((['## ChatGPT のレース別反省への応答', f"- P0={rec['chatgpt_response'].get('P0')}・P1={rec['chatgpt_response'].get('P1')}・P2={rec['chatgpt_response'].get('P2')}：{rec['chatgpt_response'].get('note')}", ''])
            if rec.get('chatgpt_response') else []),
          '注：指数の「原因候補」は結果を見た後の診断（後知恵・要検証）。1レースで結論を出さない。']
    return '\n'.join(L) + '\n'


def status_rows(date):
    d = jload(RT / 'jra_race_day_status' / f'{date}.json', {}) or {}
    return {r['race_id']: r for r in d.get('races') or []}


def decision_classes(date):
    d = jload(RT / 'jra_nobet_shadow' / f'classes_{date}.json', {}) or {}
    return {r['race_id']: r.get('class') for r in d.get('races') or []}


# Registered venue challengers (2R(d)); a row of that venue with that weakness carries the hypothesis id.
VENUE_HYPOTHESES = {('KYO', 'P2_MISS_WITH_W_HIT'): 'VENUE_KYO_W1_EXACTA_FIELD（profiles/KM_JRA_FORWARD_OOS_PREREG_20270104_VENUE_KYO_W1_EXACTA_FIELD.json）'}


def run_day(date, private_dir=None, write=True, responses=None):
    resp = jload(responses, {}) if responses else {}
    st = status_rows(date)
    dc = decision_classes(date)
    meta, hist, going, mp = plan_meta(date), history_races(date), official_going(date), mp_rows()
    rids = sorted(set(st) | set(meta), key=lambda r: (r.split('-')[2], r))
    ledger = load_ledger()
    recs = []
    for rid in rids:
        rec = build(rid, date, meta, hist, going, mp, st.get(rid))
        rec['decision_class'] = dc.get(rid)
        if dc.get(rid) == 'PAPER_POLICY':
            rec['weakness_types'].append('PAPER')
            rec.setdefault('holds', []).append('PAPER（方針による保留：新馬の役割方針が未検証）で券面なし。参考券面は jra_nobet_shadow')
        hy = [v for (vid, t), v in VENUE_HYPOTHESES.items() if vid == rec['venue_id'] and t in rec['weakness_types']]
        rec['hypothesis'] = hy[0] if hy else None
        if resp.get(rid):
            rec['chatgpt_response'] = resp[rid]   # ACCEPT/REBUT/PARTIAL per layer + note (no paid text)
        rec['history'] = history_for(ledger, rec)
        recs.append(rec)
    ledger = upsert(ledger, [ledger_row(r) for r in recs])
    if write:
        od = OUT / date
        od.mkdir(parents=True, exist_ok=True)
        for r in recs:
            (od / f"{r['race_id']}.json").write_text(json.dumps(public(r), ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
            if private_dir:
                Path(private_dir).mkdir(parents=True, exist_ok=True)
                (Path(private_dir) / f"{r['race_id']}.md").write_text(md(r, r['history']), encoding='utf-8')
        LEDGER.write_text(json.dumps(ledger, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
        summ = {'profile': PROFILE + '-DAY', 'date': date, 'races': len(recs),
                'predicted': sum(r['state_class'] == 'PREDICTED' for r in recs),
                'reviewed': len(recs), 'venue_summary': venue_summary(ledger, date),
                'rows': [{k: r[k] for k in ('race_id', 'condition_key', 'state_class', 'first_failure', 'pfs', 'weakness_types', 'p1')} for r in recs]}
        (od / '_day_summary.json').write_text(json.dumps(summ, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    return recs, ledger


def backfill(since, until):
    ledger = load_ledger()
    rows = []
    dates = sorted({p.split('-')[-2] for p in glob.glob(str(RT / 'final_artifacts' / 'KM-JRA-*-R*.json'))
                    if re.match(r'\d{8}$', p.split('-')[-2])})
    mp = mp_rows()
    for dd in dates:
        date = iso(dd)
        if not (since <= date < until):
            continue
        st = status_rows(date)
        meta, hist, going = plan_meta(date), history_races(date), official_going(date)
        rids = sorted({Path(p).stem for p in glob.glob(str(RT / 'final_artifacts' / f'KM-JRA-*-{dd}-R*.json'))} | set(st))
        for rid in rids:
            rows.append(ledger_row(build(rid, date, meta, hist, going, mp, st.get(rid)), backfill=True))
    ledger = upsert(ledger, rows)
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    LEDGER.write_text(json.dumps(ledger, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    return len(rows)


KEEP_ON_REFRESH = ('session_note', 'chatgpt_response', 'hypothesis')


def refresh(date):
    """Re-judge a day's per-race reviews once the official results (人気・通過順・上がり3F) have arrived.

    The daily review runs in the evening, before the night results backfill, so every race carries the P0
    '公式成績が未収集' and P1/P2 lack popularity and pace. This re-runs the day with the history and keeps what
    the review session wrote (session_note / chatgpt_response / hypothesis). Only rewrites when the history is
    now available and at least one review still lacks it; never touches the ledger rows of other days.
    """
    od = OUT / date
    old = {Path(f).stem: jload(f, {}) for f in glob.glob(str(od / 'KM-JRA-*.json'))}
    if not old or not history_races(date):
        return {'date': date, 'refreshed': 0, 'reason': 'NO_REVIEWS' if not old else 'NO_RESULTS_YET'}
    if all((o or {}).get('history_available') for o in old.values()):
        return {'date': date, 'refreshed': 0, 'reason': 'ALREADY_COMPLETE'}
    recs, ledger = run_day(date, write=False)
    n = 0
    for r in recs:
        o = old.get(r['race_id']) or {}
        for k in KEEP_ON_REFRESH:
            if o.get(k) is not None and r.get(k) is None:
                r[k] = o[k]
        r['refreshed_after_results'] = True
        if public(r) != o:
            n += 1
    od.mkdir(parents=True, exist_ok=True)
    for r in recs:
        (od / f"{r['race_id']}.json").write_text(json.dumps(public(r), ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    LEDGER.write_text(json.dumps(ledger, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    summ = jload(od / '_day_summary.json', {}) or {}
    summ.update({'venue_summary': venue_summary(ledger, date), 'refreshed_after_results': True,
                 'rows': [{k: r[k] for k in ('race_id', 'condition_key', 'state_class', 'first_failure', 'pfs', 'weakness_types', 'p1')} for r in recs]})
    (od / '_day_summary.json').write_text(json.dumps(summ, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    return {'date': date, 'refreshed': n, 'races': len(recs)}


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    a = sub.add_parser('day'); a.add_argument('date'); a.add_argument('--private-dir'); a.add_argument('--responses')
    b = sub.add_parser('backfill'); b.add_argument('--since', default='2026-10-01'); b.add_argument('--until', default='9999-12-31')
    c = sub.add_parser('venue-summary'); c.add_argument('--date')
    r = sub.add_parser('refresh'); r.add_argument('dates', nargs='*')
    x = ap.parse_args(argv)
    if x.cmd == 'day':
        recs, _ = run_day(x.date, x.private_dir, responses=x.responses)
        print(json.dumps({'date': x.date, 'races': len(recs), 'predicted': sum(r['state_class'] == 'PREDICTED' for r in recs)},
                         ensure_ascii=False))
    elif x.cmd == 'refresh':
        ds = x.dates or sorted(Path(p).name for p in glob.glob(str(OUT / '20??-??-??')))[-7:]
        print(json.dumps([refresh(d) for d in ds], ensure_ascii=False))
    elif x.cmd == 'backfill':
        print(json.dumps({'backfilled_rows': backfill(x.since, x.until)}))
    else:
        print(json.dumps(venue_summary(load_ledger(), x.date), ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
