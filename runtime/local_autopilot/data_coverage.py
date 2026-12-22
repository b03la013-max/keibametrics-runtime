"""Inference-input coverage check at freeze (B5 監査・記録の基盤; Drive 精読 n266, 【リメイク版#1】競馬AI開発 #36/#41).

Evidence only: the production indices, ranking, KRS, MEC, the 60-point cap and the tickets are untouched. The report
lists races whose frozen inputs were thin, and shows the day's settled PFS / ◎ win rate with and without them, so a
reviewer can see whether thin-input races distort a summary. Nothing here removes a race from any official tally.

Per race (<day>/<KEY>.json, the frozen prediction):
  - prior_rate : runners with at least one prior run / (active runners - newcomers)   (None if every runner is new)
  - blood_rate : runners with a sire name in the frozen Full29 bloodline record (formal/<KEY>.full29.json,
                 production_numerical_summary.bloodline_bvi_research[].sire) / active runners; UNKNOWN without it
                 (the Kametani dictionary coverage is shown as kametani_rate for reference, never flagged: a sire
                 absent from the book is not missing data)
  - bw_rate    : runners with a body weight / active runners (checked only on the 直前版; earlier editions have none)
  - dup_no     : the same horse number appears twice in the ranking
Flags: PRIOR_LOW (< PRIOR_MIN), BLOOD_LOW (< BLOOD_MIN), BW_LOW (直前版 and < BW_MIN), DUP_NO.
Missing data stays missing (UNKNOWN), never filled with 0.

競馬ブック external inputs (B5 n329, 入力分担・情報収集運用条項 v1.1): per race, the frozen keibabook status
(prediction.sbo.keibabook.status) and, when the bands were USED, the share of active runners with a KBA value
(能力表 RT/CPU) and with a TMI value (TM印). engine treats a missing KBA as 52, so KBA_WEIGHT has no effect on a
race whose kba_rate is 0. These are reported as a day-level table (keibabook) and never become race flags, so the
thin/clean split above is unchanged.

近走の格の読み取り (2026-12-18, KMI_Astra63_HK018B 格付け照合を受けた当方の照合)：the formal Full29 takes each prior start's
class from the race name (local_nar_evidence_candidate._class_score). A name it cannot read becomes 52, the same value
as C3. class_read() labels each of the latest five starts: OK / LETTER_MISS (an A/B/C class is written, e.g. 高知
「A-3」・「C級」, but unread -> 52) / AGE_ONLY (2歳・3歳 without a class) / NO_CLASS (特別・重賞 without a class) /
GRADE_MISREAD (a cut-off 「(S」 or 「佐渡S」 fused with the age that follows, read as S1-S3). JRA starts are counted
apart (the JRACLS candidate covers them). Day-level table only, never a race flag; the production value is unchanged.

馬場の取得 (2026-12-19, 12/18 全36R反省の P0「PAPER の馬場欄が不明」)：the going on the frozen 直前版 is often absent in the
day's first races (the same races that have no body weight). going_summary lists them; day-level only, never a race
flag, and an unknown going stays unknown (it is not filled from the result).

過去走の無い馬 (2026-12-20, KMI_Astra63_HK024B DRC19・DRC20「履歴の無い馬の順位は中立値の置き方だけで決まる」を受けた当方の
照合)：a runner without any prior start on the card gets 52 for ability / form / pace, so in a race where the others have
starts its formal rank says little about it. no_history_* list those runners (formal rank, frozen odds rank, finish),
for the day and cumulatively; a race where nobody has a start is left out. The value and the tickets are unchanged.

人気順が空の正式版 (2026-12-20, HQ3_LOCAL_CP003 L34 を受けた当方の照合)：rules that add heads by the odds (C24 / GEN:WPLUS ...)
read the odds order of the latest PAPER revision. In the day's first race the odds are not open when it is frozen, so the
rule adds nothing, and a Revision 2 still reads that empty order although its own card has every price. market_blank
lists those races with the rule delivered; day-level only, the rule and the tickets are unchanged.

Starting to capture RT/CPU would change production F3S: that is an Owner
decision, not done here.
"""
from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

PROFILE = 'KM-LOCAL-DATA-COVERAGE-v1.5-20261220'
PRIOR_MIN = 0.90
BLOOD_MIN = 0.50
BW_MIN = 0.80
GRADE_MIN = 92          # lowest ordinal _class_score gives a graded race (S3/G3/JPN3)
LETTER_RE = re.compile(r'(?<![A-Z])[ABC](?:B|級|-|混合|\s|$|[一二三四五六七八九十])')
KEY_RE = re.compile(r'^[A-Z]{3}_\d{2}$')


def _j(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def class_read(race_name):
    """How the formal class reader sees one prior race name (label only, the score itself is not changed)."""
    from runtime.local_nar_evidence_candidate import _class_score
    t = unicodedata.normalize('NFKC', str(race_name or '')).strip()
    if not t:
        return 'EMPTY'
    score, state = _class_score(t)
    if score >= GRADE_MIN and _class_score(re.sub(r'\s+', '|', t))[0] < score:
        return 'GRADE_MISREAD'
    if state != 'CLASS_UNRESOLVED_CANONICAL_NEUTRAL':
        return 'OK'
    if LETTER_RE.search(t):
        return 'LETTER_MISS'
    return 'AGE_ONLY' if re.search(r'[23]歳', t) else 'NO_CLASS'


def class_reads(prior):
    """Counts over the latest five starts of every runner: {'nar': {label: n}, 'jra': {label: n}}."""
    out = {'nar': {}, 'jra': {}}
    for runs in (prior or {}).values():
        for s in (runs or [])[:5]:
            if not isinstance(s, dict) or 'race_name' not in s:
                continue
            side = out['jra' if unicodedata.normalize('NFKC', str(s.get('venue') or '')).startswith('J') else 'nar']
            lab = class_read(s.get('race_name'))
            side[lab] = side.get(lab, 0) + 1
    return out


def class_summary(races):
    """Day-level and per-venue class reading (evidence only, no race flag)."""
    tot, ven, hit = {'nar': {}, 'jra': {}}, {}, 0
    for r in races:
        cr = r.get('class_reads') or {}
        for side in ('nar', 'jra'):
            for k, v in (cr.get(side) or {}).items():
                tot[side][k] = tot[side].get(k, 0) + v
        nar = cr.get('nar') or {}
        bad = nar.get('LETTER_MISS', 0) + nar.get('GRADE_MISREAD', 0)
        hit += bad > 0
        v = ven.setdefault(str(r.get('race', ''))[:3], {'starts': 0, 'bad': 0})
        v['starts'] += sum(nar.values())
        v['bad'] += bad
    for v in ven.values():
        v['rate'] = _rate(v['bad'], v['starts'])
    return {'totals': tot, 'races_affected': hit, 'by_venue': ven,
            'note': 'unread class is scored 52 (= C3) by the formal class reader; production value unchanged'}


def going_summary(races):
    """Day-level going coverage of the 直前版 (evidence only, no race flag)."""
    last = [r for r in races if r.get('edition') == '直前版' and r.get('going_recorded')]
    unk = sorted(r['race'] for r in last if not r.get('going'))
    ven = {}
    for r in unk:
        ven[r[:3]] = ven.get(r[:3], 0) + 1
    return {'races_last_edition': len(last), 'unknown': len(unk), 'unknown_races': unk, 'unknown_by_venue': ven,
            'rate': _rate(len(last) - len(unk), len(last)),
            'unknown_without_body_weight': sum(1 for r in last if not r.get('going') and 'BW_LOW' in r.get('flags', [])),
            'note': 'unknown going is not filled afterwards; production value unchanged'}


def _rate(num, den):
    return round(num / den, 4) if den else None


def race_coverage(pred_doc, full29=None):
    """Coverage of one frozen prediction document -> dict (no I/O)."""
    p = pred_doc.get('prediction') or {}
    rk = [r for r in (p.get('ranking') or []) if isinstance(r, dict) and r.get('no') is not None]
    nos = [int(r['no']) for r in rk]
    active = pred_doc.get('active_runners')
    active = int(active) if isinstance(active, int) and active > 0 else len(set(nos))
    newcomers = pred_doc.get('newcomers') if isinstance(pred_doc.get('newcomers'), int) else 0
    prior = p.get('prior_runs') if isinstance(p.get('prior_runs'), dict) else None
    km = (p.get('kametani') or {}).get('by_horse') if isinstance(p.get('kametani'), dict) else None
    out = {'active': active, 'newcomers': newcomers, 'ranked': len(nos)}
    if prior is None:
        out['prior_rate'] = None
    else:
        have = sum(1 for n in set(nos) if prior.get(str(n)))
        out['prior_have'] = have
        out['prior_rate'] = _rate(have, max(active - newcomers, 0))
        if out['prior_rate'] is not None:
            out['prior_rate'] = min(out['prior_rate'], 1.0)
    out['kametani_rate'] = None if km is None else _rate(sum(1 for n in set(nos) if (km.get(str(n)) or {}).get('sire')), active)
    bl = (((full29 or {}).get('production_numerical_summary') or {}).get('bloodline_bvi_research')
          if isinstance(full29, dict) else None)
    if not isinstance(bl, list):
        out['blood_rate'] = None
    else:
        with_sire = {str(b.get('runner_id')) for b in bl if isinstance(b, dict) and b.get('sire')}
        out['blood_rate'] = _rate(sum(1 for n in set(nos) if str(n) in with_sire), active)
    out['class_reads'] = None if prior is None else class_reads(prior)
    edition = pred_doc.get('edition') or ''
    out['edition'] = edition
    head = pred_doc.get('race') if isinstance(pred_doc.get('race'), dict) else {}
    out['going_recorded'] = 'going' in head
    out['going'] = head.get('going') if head.get('going') != '不明' else None
    out['bw_rate'] = _rate(sum(1 for r in rk if isinstance(r.get('bw'), (int, float))), active) if rk else None
    out['dup_no'] = len(nos) != len(set(nos))
    flags = []
    if out['prior_rate'] is not None and out['prior_rate'] < PRIOR_MIN:
        flags.append('PRIOR_LOW')
    if out['blood_rate'] is not None and out['blood_rate'] < BLOOD_MIN:
        flags.append('BLOOD_LOW')
    if edition == '直前版' and out['bw_rate'] is not None and out['bw_rate'] < BW_MIN:
        flags.append('BW_LOW')
    if out['dup_no']:
        flags.append('DUP_NO')
    out['flags'] = flags
    sbo = p.get('sbo') if isinstance(p.get('sbo'), dict) else {}
    kbm = sbo.get('keibabook') if isinstance(sbo.get('keibabook'), dict) else None
    out['kb_status'] = (kbm or {}).get('status') or 'UNKNOWN'
    if out['kb_status'] == 'USED' and rk:
        out['kba_rate'] = _rate(sum(1 for r in rk if isinstance(r.get('KBA'), (int, float))), active)
        out['tmi_rate'] = _rate(sum(1 for r in rk if isinstance(r.get('TMI'), (int, float))), active)
    else:
        out['kba_rate'] = out['tmi_rate'] = None
    return out


def keibabook_summary(races):
    """Day-level 競馬ブック coverage (evidence only, no race flag)."""
    st = {}
    for r in races:
        st[r.get('kb_status', 'UNKNOWN')] = st.get(r.get('kb_status', 'UNKNOWN'), 0) + 1
    used = [r for r in races if r.get('kb_status') == 'USED']
    kba, n = _mean([r.get('kba_rate') for r in used])
    tmi, _ = _mean([r.get('tmi_rate') for r in used])
    with_kba = sum(1 for r in used if (r.get('kba_rate') or 0) > 0)
    return {'status_counts': st, 'used_races': len(used), 'kba_rate_mean': kba, 'tmi_rate_mean': tmi,
            'races_with_any_kba': with_kba,
            'kba_all_missing': bool(used) and with_kba == 0,
            'note': 'KBA missing is scored as 52 by engine (KBA_WEIGHT has no effect); capture start = Owner decision'}


NO_HISTORY_IDX = ('HPI-L', 'RFIg-L', 'EVI/CEV')


def no_history_race(doc, full29, summary, result):
    """Runners without a prior start in a race where others have one (the frozen 52 in all three history indices).
    [{no, formal_rank, field, odds_rank, roles, finish}]; [] when not applicable. Unknown stays None."""
    if not (isinstance(doc, dict) and doc.get('newcomers')):
        return []
    idx = {int(r['no']): r.get('indices') or {} for r in (full29 or {}).get('runners') or [] if r.get('no') is not None}
    new = {h for h, v in idx.items() if all(isinstance(v.get(k), (int, float)) and abs(v[k] - 52.0) < 1e-9
                                            for k in NO_HISTORY_IDX)}
    res = result if isinstance(result, dict) else {}
    order = [int(x) for x in res.get('order') or []]
    gone = {int(x) for x in (res.get('non_starters') or [])}
    rank = [int(x) for x in (summary or {}).get('ranking') or [] if int(x) not in gone]
    if not new or len(new) >= len(idx) or not rank:
        return []
    odds = {int(x['no']): x.get('win') for x in (doc.get('prediction') or {}).get('ranking') or [] if x.get('no') is not None}
    priced = sorted((h for h, o in odds.items() if isinstance(o, (int, float)) and o > 0 and h not in gone),
                    key=lambda h: (odds[h], h))
    roles = (summary or {}).get('roles') or {}
    return [{'no': h, 'formal_rank': rank.index(h) + 1, 'field': len(rank),
             'odds_rank': priced.index(h) + 1 if h in priced else None, 'roles': roles.get(str(h)) or [],
             'finish': order.index(h) + 1 if h in order else None, 'settled': bool(order)}
            for h in sorted(new) if h in rank]


def no_history_summary(rows):
    """Settled runners only: wins / top 3 against the field average (1/N, 3/N) and the lower-third share."""
    s = [r for r in rows if r['settled']]
    top = lambda r, k: r['finish'] is not None and r['finish'] <= k
    fav = [r for r in s if r['odds_rank'] == 1]
    return {'runners': len(s), 'races': len({(r.get('day'), r.get('race')) for r in s}),
            'lower_third': sum(r['formal_rank'] > r['field'] * 2 / 3 for r in s), 'in_W': sum('W' in r['roles'] for r in s),
            'wins': sum(top(r, 1) for r in s), 'wins_field_average': round(sum(1 / r['field'] for r in s), 2),
            'top3': sum(top(r, 3) for r in s), 'top3_field_average': round(sum(min(1, 3 / r['field']) for r in s), 2),
            'odds_favourites': {'runners': len(fav), 'wins': sum(top(r, 1) for r in fav),
                                'in_W': sum('W' in r['roles'] for r in fav)}}


def no_history_scan(root, until):
    """Every day up to `until` (inclusive) under the data root. The day's own file decides whether a race is opened."""
    out = []
    for dd in sorted(Path(root).glob('20??-??-??')):
        if dd.name > until:
            continue
        for f in sorted(dd.glob('*.json')):
            key = f.name[:-5]
            doc = _j(f) if KEY_RE.match(key) else None
            if not isinstance(doc, dict) or not doc.get('newcomers'):
                continue
            for r in no_history_race(doc, _j(dd / 'formal' / f'{key}.full29.json'),
                                     _j(dd / 'formal' / f'{key}.summary.json'), _j(dd / f'{key}.result.json')):
                out.append(dict(r, day=dd.name, race=key))
    return out


CHANGED_JOCKEY = re.compile(r'class="profile change".*?jockey/detail/JOCKEYID/\d+"[^>]*>([^<]+)</a>', re.S)


def jockey_blank_race(doc, card_html=None):
    """Active runners whose frozen jockey is empty (JTI-L and the EXT jockey tables then stay 52). Until
    2026-12-20 rakuten.parse_card did not match a 騎手変更 cell; it does since OD-LOCAL-20261220-CHANGED-JOCKEY, so a
    new row here means another unread card form. `card_jockey` = the rider the same frozen card shows (None when not
    readable). Evidence only (n380)."""
    rows = ((doc or {}).get('prediction') or {}).get('ranking') or []
    blank = sorted(int(x['no']) for x in rows if x.get('no') is not None and 'jockey' in x and not x['jockey'])
    shown = {}
    for blk in re.split(r'<tr class="box\d+(?=[ "])', card_html or '')[1:]:
        n = re.search(r'<t[dh][^>]*class="number[^"]*"[^>]*>(.*?)</t[dh]>', blk, re.S)
        n = re.sub(r'<[^>]+>|\s', '', n[1]) if n else ''
        m = CHANGED_JOCKEY.search(blk)
        if n.isdigit() and m:
            shown[int(n)] = m[1].strip()
    return [{'no': h, 'card_jockey': shown.get(h)} for h in blank]


# same-budget families whose tickets read the odds order in formal_mix.gen_variant (JRACLS / STATRANK add G008's market
# heads, EXCL protects the 3 shortest odds; n389). Says the family CAN read it, not that the race's tickets changed.
MARKET_RULES = ('GEN:WPLUS', 'GEN:TRIOPROT', 'GEN:MKTP2', 'GEN:P2PLUS', 'GEN:KRSW:m=', 'W_PLUS_TOP2POP',
                'GEN:JRACLS', 'GEN:NARCLS', 'GEN:STATRANK', 'GEN:EXCL')


def market_blank_race(doc, summary, card_html=None):
    """None when the frozen PAPER has any price, else {'rule', 'uses_market', 'revision', 'card_priced', 'active'}:
    the same-budget rule delivered with the race, whether it reads the odds order, and how many runners the card of the
    delivered revision prices (None when that card is not readable). Evidence only (n386)."""
    rows = ((doc or {}).get('prediction') or {}).get('ranking') or []
    if not rows or not summary or not any('win' in x for x in rows) or any(x.get('win') for x in rows):
        return None
    rule = (summary.get('auto_promotion') or {}).get('variant')
    priced = active = None
    if card_html:
        from runtime.local_autopilot import rakuten as rk
        a, _ = rk.parse_card(card_html)
        priced, active = sum(bool(x.get('win_odds')) for x in a), len(a)
    return {'rule': rule, 'uses_market': bool(rule) and str(rule).startswith(MARKET_RULES),
            'revision': summary.get('revision', 1), 'card_priced': priced, 'active': active}


def _market_blank(dd, key, doc):
    try:
        from runtime.local_autopilot import checkpoint10 as c10
        sm = _j(c10.effective_dir(dd, key) / f'{key}.summary.json')
        return market_blank_race(doc, sm, _card_html(dd, key)) if market_blank_race(doc, sm) else None
    except Exception as exc:   # evidence only: never stops the daily report
        return {'rule': None, 'uses_market': False, 'error': type(exc).__name__}


def _card_html(day_dir, key):
    """The Rakuten card frozen with the delivered revision; None when not stored."""
    try:
        from runtime.local_autopilot import checkpoint10 as c10
        return c10._rev1_card(c10.effective_dir(day_dir, key), key)[0]
    except (OSError, ValueError, KeyError, StopIteration, TypeError):
        return None


def _mean(xs):
    xs = [x for x in xs if isinstance(x, (int, float))]
    return (round(sum(xs) / len(xs), 4), len(xs)) if xs else (None, 0)


def day(day_dir):
    dd = Path(day_dir)
    races = []
    for f in sorted(dd.glob('*.json')):
        key = f.name[:-5]
        if not KEY_RE.match(key):
            continue
        doc = _j(f)
        if not isinstance(doc, dict) or 'prediction' not in doc:
            continue
        c = race_coverage(doc, _j(dd / 'formal' / f'{key}.full29.json'))
        c['race'] = key
        c['jockey_blank'] = jockey_blank_race(doc)
        if c['jockey_blank']:
            c['jockey_blank'] = jockey_blank_race(doc, _card_html(dd, key))
        c['market_blank'] = _market_blank(dd, key, doc)
        res = _j(dd / f'{key}.result.json')
        if isinstance(res, dict) and res.get('order'):
            c['settled'] = True
            c['pfs'] = res.get('pfs') if isinstance(res.get('pfs'), (int, float)) else None
            c['win_hit'] = bool(res.get('win_hit')) if res.get('win_hit') is not None else None
        else:
            c['settled'] = False
        races.append(c)
    settled = [r for r in races if r['settled']]
    clean = [r for r in settled if not r['flags']]
    thin = [r for r in settled if r['flags']]

    def agg(rs):
        pfs, n = _mean([r.get('pfs') for r in rs])
        wins = [r['win_hit'] for r in rs if r.get('win_hit') is not None]
        return {'races': len(rs), 'pfs_mean': pfs, 'pfs_n': n,
                'win_rate': round(sum(wins) / len(wins), 4) if wins else None}

    nh = no_history_scan(dd.parent, dd.name)
    flag_counts = {}
    for r in races:
        for fl in r['flags']:
            flag_counts[fl] = flag_counts.get(fl, 0) + 1
    return {'profile': PROFILE, 'day': dd.name, 'production_effect': 'NONE (evidence only)',
            'thresholds': {'prior_min': PRIOR_MIN, 'blood_min': BLOOD_MIN, 'bw_min_chokuzen': BW_MIN},
            'races_total': len(races), 'flag_counts': flag_counts,
            'keibabook': keibabook_summary(races), 'class_reading': class_summary(races),
            'going': going_summary(races),
            'jockey_blank': [dict(x, race=r['race']) for r in races for x in r['jockey_blank']],
            'market_blank': [dict(r['market_blank'], race=r['race']) for r in races if r['market_blank']],
            'no_history': {'today': [r for r in nh if r['day'] == dd.name], 'cumulative': no_history_summary(nh)},
            'settled_all': agg(settled), 'settled_without_thin': agg(clean), 'settled_thin_only': agg(thin),
            'races': races}


def md(o):
    L = [f"# {o['day']} 推論用データの取得率（凍結時点・証拠のみ）", '',
         f"- 対象 {o['races_total']}R。しきい値：前走取得率 < {int(PRIOR_MIN * 100)}%、血統 < {int(BLOOD_MIN * 100)}%、"
         f"馬体重（直前版のみ） < {int(BW_MIN * 100)}%、馬番重複。券面・指数・昇格集計は変えない。",
         '- 該当: ' + ('、'.join(f'{k} {v}R' for k, v in sorted(o['flag_counts'].items())) or 'なし'), '',
         '| 区分 | R | PFS平均 | ◎単勝的中率 |', '|---|---|---|---|']
    for lab, k in (('精算済み全体', 'settled_all'), ('取得率不足を除く', 'settled_without_thin'), ('取得率不足のみ', 'settled_thin_only')):
        a = o[k]
        L.append(f"| {lab} | {a['races']} | {a['pfs_mean'] if a['pfs_mean'] is not None else '—'} | "
                 f"{a['win_rate'] if a['win_rate'] is not None else '—'} |")
    kb = o.get('keibabook') or {}
    if kb:
        f = lambda v: '—' if v is None else f'{v:.0%}'
        L += ['', f"- 競馬ブック：状態 " + ('、'.join(f'{k} {v}R' for k, v in sorted(kb['status_counts'].items())) or 'なし')
              + f"。USED {kb['used_races']}R の能力表RT/CPU（KBA）取得率 平均 {f(kb['kba_rate_mean'])}"
              f"（KBAが1頭でもあるR {kb['races_with_any_kba']}）・TM印 平均 {f(kb['tmi_rate_mean'])}"
              + ('。**KBA 全件欠落**：engine は欠落を52扱いにするため KBA_WEIGHT は実質0（取得開始は Owner 判断）'
                 if kb['kba_all_missing'] else '')]
    cs = o.get('class_reading') or {}
    n = sum((cs.get('totals') or {}).get('nar', {}).values())
    if n:
        t = cs['totals']['nar']
        L += ['', f"- 近走の格の読み取り（地方 {n}走）：級があるのに読めず52扱い {t.get('LETTER_MISS', 0)}・"
                  f"省略された格を重賞と誤読 {t.get('GRADE_MISREAD', 0)}（{cs['races_affected']}R）、"
                  f"年齢のみ {t.get('AGE_ONLY', 0)}・格の記載なし {t.get('NO_CLASS', 0)}。本番の値は変えない。"
                  + '場別：' + ('、'.join(f"{k} {v['rate']:.1%}" for k, v in sorted(cs['by_venue'].items()) if v['bad'])
                               or '該当なし')]
    g = o.get('going') or {}
    if g.get('unknown'):
        L += ['', f"- 馬場の取得（直前版 {g['races_last_edition']}R）：不明 {g['unknown']}R（{'、'.join(g['unknown_races'])}）。"
                  f"うち馬体重も未取得 {g['unknown_without_body_weight']}R。不明のまま扱い、結果の馬場では埋めない。"]
    jb = o.get('jockey_blank') or []
    if jb:
        L += ['', f"- 騎手が空のまま計算した馬 {len(jb)}頭（{len({x['race'] for x in jb})}R）："
                  + '、'.join(f"{x['race']} {x['no']}番（出馬表は {x['card_jockey'] or '不明'}）" for x in jb)
                  + '。騎手の指数は中立52になる（12/20 に騎手変更の欄の読み取りを修正。以後に出た場合は別の読み取り漏れ）。']
    mb = o.get('market_blank') or []
    if mb:
        idle = [x for x in mb if x.get('uses_market')]
        L += ['', f"- 人気順が空のまま作った正式版 {len(mb)}R（{'、'.join(x['race'] for x in mb)}）。うち人気順を読む方式の"
                  f"配信は {len(idle)}R" + (f"（{'、'.join(x['race'] for x in idle)}）。人気による変更は働いていない" if idle else '')
                  + '。券面は変えない。']
    nh = o.get('no_history') or {}
    c = nh.get('cumulative') or {}
    if c.get('runners'):
        fv = c['odds_favourites']
        L += ['', f"- 過去走の無い馬（ほかの馬に過去走があるレースだけ）：今日 {len(nh['today'])}頭。累計 {c['races']}R・{c['runners']}頭は"
                  f"正式順位の下位3分の1に {c['lower_third']}頭、W に {c['in_W']}頭。実際は1着 {c['wins']}（頭数どおりなら "
                  f"{c['wins_field_average']}）・3着内 {c['top3']}（同 {c['top3_field_average']}）。うち単勝1番人気は {fv['runners']}頭で1着 "
                  f"{fv['wins']}・W に {fv['in_W']}。中立52で計算しているための順位で、本番の値は変えない。"]
    thin = [r for r in o['races'] if r['flags']]
    if thin:
        L += ['', '| レース | 版 | 前走 | 血統 | 馬体重 | 該当 |', '|---|---|---|---|---|---|']
        for r in thin:
            f = lambda v: '—' if v is None else f'{v:.0%}'
            L.append(f"| {r['race']} | {r['edition']} | {f(r['prior_rate'])} | {f(r['blood_rate'])} | {f(r['bw_rate'])} | "
                     f"{' '.join(r['flags'])} |")
    return '\n'.join(L) + '\n'


def write_daily(day_dir):
    o = day(day_dir)
    rv = Path(day_dir) / 'review'
    rv.mkdir(parents=True, exist_ok=True)
    (rv / 'data_coverage.json').write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
    (rv / 'data_coverage.md').write_text(md(o))
    return o
