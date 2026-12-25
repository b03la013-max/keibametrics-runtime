"""LOCAL statistical tables from historical results (Owner 2026-11-19「統計的アプローチも実装したい」). Evidence only.

Class: HISTORICAL_BACKFILL_LEARNING (not Forward OOS). Tables are audit priors and research leads: they never
change Production numbers, roles or tickets. A table cell only becomes a pre-registered Forward OOS candidate
by Owner decision, after a time-split check here.

Every cell carries what is needed to judge it (ChatGPT 11/19 proposal A, adopted):
  source, period, conditions, unit (one row = one start), races, starts, unique_horses,
  1st / 2nd / 3rd / out counts, win / 2nd / 3rd / top2 / top3 rates, Wilson 95 % for win and top3,
  100-yen flat ROI for 単勝 and 複勝 (from the official payouts, so the 7頭以下 = 2着まで rule is automatic),
  market-adjusted A/E (actual top3 / expected top3 from the popularity x field-band base of the same data),
  missing count, small-sample flag (starts < MIN_N), and a leakage note (historical popularity is FINAL).
Venues are never pooled: every key starts with the venue (Owner 2026-11-19).

Tables
  T1_BASE      venue x surface x distance x class      field size, winning-time median, favourite win / top3
  T2_POP       venue x distance band x popularity band  finish-position split (W / P2 / P3 differ)
  T3_GATE      venue x distance x going x field band x 枠  with A/E so strong horses drawn wide do not fool it
  T4_FRONT     three separate denominators (11/19 proposal 3): pre-race front candidate -> took the lead group;
               took the lead group -> still there at the last corner; last-corner position -> 1st / 2nd / 3rd
  T5_CHANGE    distance change / venue change / days since last start, each vs the horse's previous start
  T6_JOCKEY    venue x distance x jockey (Drive YouTube 競馬場シリーズ: 騎手×距離の勝率主張, e.g. FNB1200 御神本 31.4 %)
  T7_LAST3F    venue x distance x (fastest 上がり3F in the race?) x last-corner band (1-3 / 4-5 / 6+)
               (YouTube: KAW 4角6番手以下の上がり最速 12.9 % vs 2-3番手 69.9 %, KOC 7.5 % vs 84.4 %)
  T8_LEAD_REPEAT  led at the first corner last start -> leads at the first corner again (YouTube: KAW 33.5 %,
               KAW900 24.1 %, KOC 38.4 %, KOC Final 3割未満); denominator = horses whose previous start was a lead
  T9_SPECIAL   venue x special-race flag (KOC 一発逆転ファイナルレース = 記者選抜) x popularity band
               (YouTube: KOC Final 1番人気 勝率 23.6 % vs 通常 47.8 %)
  T5_OHI_COURSE  OHI only: this start's course (INNER 1000/1600/1700, LEFT 1650, else OUTER) x the previous OHI
               start's course (YouTube q50: 1400外⇔1600内 の取り違え。直線 386m / 286m). Course map = YouTube claim.
  T5_MON_COURSE  MON only: this start's course family (INNER 1500/1600, else OUTER; NAR 公式: 内回り 直線218m /
               外回り 330m) x the previous MON start's family (門別攻略条項 v1.0-MON 第4条・第5条 MIF-MON, q68).
  T10_CRZ      venue x distance band x class x last-corner position (6=6+) -> 1st / 2nd / 3rd split
               (佐賀 v1.2-SAG 第51条 CRZ-SAG・盛岡 v5.0-MOR: 1着・2着・3着の4角ゾーンはクラス／レース型で異なる, q57/q63)
  T11_MPA      venue x distance band x the largest first-corner -> last-corner gain in the horse's previous 5 starts
               (佐賀 第26条 MPA-SAG / 盛岡 MAI-MOR / 浦和 v1.7 第20条: 平均位置でなく最大進出履歴, q57/q63/q49)
  T12_DIRECT   venue x distance x (has an earlier win at the same venue and distance?) x last-start finish band
               (浦和 v1.7-URW-CANDIDATE 第26条 Direct Evidence vs Recent Reach Conflict / 佐賀 W1R-SAG, q49/q57)
  T16_URW_FROM_FNB  URW starts whose previous start was at FNB: previous distance (1500/1800 or other) x previous
               last-corner position (<=3 = front) x distance change (浦和 v1.6-URW 第21条 仮説「船橋1500m・1800mで先行して
               粘った馬の浦和替わり」, q48). Hypothesis check only.
  T17_AGED_FRONT_FAV  popularity 1-2 at 1500m+: age band (7+ / <=6) x previous start = front then faded (1角2番手以内
               で4着以下) x days since last start (浦和 v1.6-URW 第26条・第28条14 高齢逃げ馬の短間隔＝危険人気, q48)
  T18_FAV_FRAME  popularity 1-2: venue x distance x 枠 (浦和 第28条12「1500m・1600mの外枠人気馬」; every venue so the
               claim can be compared with other courses). With A/E.
T6-T9 are YouTube-claim checks (2026-11-19 Drive reading, q39-q55): unverified claims, evidence only.
Discovery / validation split (Drive 精読 q273, 2026-11-25): split_check() builds every A/E table twice (before /
on-or-after SPLIT_CUT, history always from all races), BH q-values on the discovery side only, HOLDS / FAILS /
UNTESTED per discovery lead -> hist_stats_split.json / .md (write_split, at most once per 20 h, NAR CSVs if present).
Pre-race inputs only for the "candidate" / "change" definitions: a horse's earlier starts (strictly earlier date).
Rates are never multiplied together; a horse's matching cells are listed side by side (no additive score).
"""
import csv
import io
import json
import math
import re
from collections import defaultdict
from datetime import date

PROFILE = 'KM-LOCAL-HIST-STATS-v1.0-20261119'
CLASS = 'HISTORICAL_BACKFILL_LEARNING (not Forward OOS)'
MIN_N = 30
LEAK_NOTE = 'popularity / odds are FINAL (post-race); at prediction time compare with the pre-race odds snapshot'
VENUE_CODE = {'盛岡': 'MOR', '水沢': 'MIZ', '浦和': 'URW', '船橋': 'FNB', '大井': 'OHI', '川崎': 'KAW', '金沢': 'KNZ',
              '笠松': 'KSM', '名古屋': 'NGY', '園田': 'SON', '姫路': 'HMJ', '高知': 'KOC', '佐賀': 'SAG', '門別': 'MON',
              '帯広': 'OBI', '帯広ば': 'OBI'}


def going_class(g):
    g = str(g or '')
    return 'WET' if ('不' in g or '重' in g) and '稍' not in g else 'DAMP' if '稍' in g else 'DRY' if '良' in g else 'UNKNOWN'


def dist_band(d):
    d = int(d or 0)
    return 'UNKNOWN' if not d else 'S' if d <= 1300 else 'M' if d <= 1700 else 'L'


def field_band(n):
    return 'F<=8' if n <= 8 else 'F9-11' if n <= 11 else 'F12+'


def pop_band(p):
    return None if not p else str(p) if p <= 5 else '6-9' if p <= 9 else '10+'


OHI_COURSE = {1000: 'INNER', 1600: 'INNER', 1700: 'INNER', 1650: 'LEFT'}


def ohi_course(d):
    return None if not d else OHI_COURSE.get(int(d), 'OUTER')


MON_INNER = {1500, 1600}


def mon_course(d):
    return None if not d else ('INNER' if int(d) in MON_INNER else 'OUTER')


def special_flag(venue, cond):
    s = str(cond or '')
    if venue == 'KOC' and ('一発逆転' in s or '記者選抜' in s):
        return 'KOC_FINAL'
    return 'NORMAL'


def _f3(x):
    m = re.search(r'\d+(?:\.\d+)?', str(x or ''))
    v = float(m[0]) if m else None
    return v if v and 25 <= v <= 60 else None


def last_corner_band(lc):
    return None if lc is None else '1-3' if lc <= 3 else '4-5' if lc <= 5 else '6+'


def mpa_band(g):
    return None if g is None else 'GAIN<=0' if g <= 0 else 'GAIN1-2' if g <= 2 else 'GAIN3-5' if g <= 5 else 'GAIN6+'


def finish_band(f):
    return None if not f else '1-3' if f <= 3 else '4-6' if f <= 6 else '7+'


def class_code(cond):
    """Coarse class from the race condition text ('C2三' -> 'C2', 'B1' -> 'B1', '2歳' -> '2YO', 'A2' ...)."""
    import unicodedata
    s = unicodedata.normalize('NFKC', str(cond or ''))
    m = re.search(r'([ABC])\s*([1-4])', s)
    if m:
        return m[1] + m[2]
    if re.search(r'[23]歳', s):
        return re.search(r'([23])歳', s)[1] + 'YO'
    if any(k in s for k in ('重賞', 'Jpn', 'SI', 'SII', 'SIII', 'Ｇ', '特別')):
        return 'OPEN'
    return 'OTHER'


def _int(x):
    m = re.search(r'-?\d+', str(x or ''))
    return int(m[0]) if m else None


def _time(x):
    x = str(x or '').strip()
    if x.isdigit() and len(x) >= 3:                 # NAR CSV '1149' = 1:14.9
        return int(x[:-3] or 0) * 60 + int(x[-3:-1]) + int(x[-1]) / 10
    m = re.match(r'(?:(\d+):)?(\d+(?:\.\d+)?)', str(x or '').strip())
    return (int(m[1] or 0) * 60 + float(m[2])) if m else None


def corner_positions(s):
    """'(3,5)8,2-11' style passing order -> {horse_no: position (1 = leader)}. Grouped horses share a rank."""
    pos, k = {}, 0
    for tok in re.findall(r'\([^)]*\)|\d+', str(s or '')):
        nums = [int(x) for x in re.findall(r'\d+', tok)]
        k += 1
        for n in nums:
            pos.setdefault(n, k)
        k += len(nums) - 1
    return pos


# ------------------------------------------------------------------ adapters -> normalised races
def _rows(text):
    return list(csv.DictReader(io.StringIO(text)))


def _decode(b):
    for enc in ('utf-8-sig', 'cp932'):
        try:
            return b.decode(enc)
        except UnicodeDecodeError:
            continue
    return b.decode('utf-8', 'replace')


def _ndate(s):
    s = str(s or '').strip().replace('/', '-')
    return f'{s[:4]}-{s[4:6]}-{s[6:8]}' if re.fullmatch(r'\d{8}', s) else s


def from_nar_csv(racelist, horselist, payback, source='NAR_OFFICIAL_CSV'):
    """keiba.go.jp data-download CSVs (bytes or str) -> {race_id: race}. Column names per the official manual."""
    t = lambda x: _decode(x) if isinstance(x, (bytes, bytearray)) else x
    races = {}
    for r in _rows(t(racelist)):
        v = VENUE_CODE.get(r.get('競馬場', '').strip(), r.get('競馬場', '').strip())
        if v == 'OBI':                              # ばんえい is a different sport: never pooled with flat racing
            continue
        d = _ndate(r.get('競走年月日'))
        rid = f"{v}_{d.replace('-', '')}_R{int(_int(r.get('レース番号')) or 0):02d}"
        corners = [r.get(f'コーナー通過順{i}') for i in range(1, 9) if r.get(f'コーナー通過順{i}')]
        races[rid] = {'race_id': rid, 'date': d, 'venue': v, 'race_no': _int(r.get('レース番号')),
                      'surface': 'TURF' if '芝' in r.get('芝ダート区分', '') else 'DIRT', 'distance': _int(r.get('距離')),
                      'going': r.get('馬場', '').strip(), 'weather': r.get('天候', '').strip(),
                      'cond': (r.get('レース名', '') + ' ' + r.get('条件', '')).strip(),
                      'field': _int(r.get('頭数')), 'first_corner': corner_positions(corners[0]) if corners else {},
                      'first_site': first_site(corners),
                      'last_corner': corner_positions(corners[-1]) if corners else {}, 'runners': [], 'payouts': {},
                      'source': source}
    for h in _rows(t(horselist)):
        v = VENUE_CODE.get(h.get('競馬場', '').strip(), h.get('競馬場', '').strip())
        d = _ndate(h.get('競走年月日'))
        rid = f"{v}_{d.replace('-', '')}_R{int(_int(h.get('レース番号')) or 0):02d}"
        if rid not in races:
            continue
        fin_txt = h.get('着順', '').strip()
        fin = _int(fin_txt) if fin_txt.isdigit() else None
        races[rid]['runners'].append({
            'no': _int(h.get('馬番')), 'frame': _int(h.get('枠番')), 'name': h.get('馬名', '').strip(),
            'horse_key': f"{h.get('馬名', '').strip()}|{h.get('生年月日', '').strip()}",
            'sex': h.get('性', '').strip(), 'age': _int(h.get('齢')), 'sire': h.get('父馬名', '').strip() or None,
            'damsire': h.get('母父馬名', '').strip() or None, 'jockey': h.get('騎手名', '').strip(),
            'trainer': h.get('調教師', '').strip(), 'load': h.get('負担重量', '').strip(), 'bw': _int(h.get('馬体重')),
            'bw_chg': _int(h.get('馬体重増減')), 'finish': fin, 'finish_text': fin_txt,
            'status': 'RAN' if fin else ('SCRATCH' if any(k in fin_txt for k in ('取', '除')) or not fin_txt else 'DNF'),
            'pop': _int(h.get('人気')), 'time': _time(h.get('タイム')), 'last3f': h.get('上がり3F', '').strip()})
    for p in _rows(t(payback)):
        v = VENUE_CODE.get(p.get('競馬場', '').strip(), p.get('競馬場', '').strip())
        d = _ndate(p.get('競走年月日'))
        rid = f"{v}_{d.replace('-', '')}_R{int(_int(p.get('レース番号')) or 0):02d}"
        if rid not in races:
            continue
        pay = races[rid]['payouts']
        if _int(p.get('単勝組番')):
            pay.setdefault('WIN', {})[str(_int(p['単勝組番']))] = _int(p.get('単勝払戻金（円）'))
        for i in (1, 2, 3):
            if _int(p.get(f'複勝組番{i}')):
                pay.setdefault('PLACE', {})[str(_int(p[f'複勝組番{i}']))] = _int(p.get(f'複勝払戻金{i}（円）'))
    return races


def official_corners(pairs, kaku=True):
    """Passing orders at the corners, in running order, from the result page's [[name, order], ...]. The page writes
    '3コーナー' at 水沢・盛岡・金沢・笠松・園田・高知・門別 and '3角' at 大井・船橋・川崎・浦和・名古屋・佐賀 ('2周3角' on two laps);
    正面・直線・向正面 are not corners. kaku=False is the reading used until 2026-12-20 ('コーナー' only), which left the six
    '角' venues without a passing order."""
    return [v for name, v in pairs or [] if 'コーナー' in str(name) or (kaku and str(name).endswith('角'))]


def first_site(corners):
    """Where the first recorded passing order was taken, from the number of corners (they always end at 4角):
    1-2-3-4 -> '1角', 2-3-4 -> '2角', 3-4 -> '3角', 4 -> '4角'. Two laps (5+) -> None: which pass it is stays ambiguous."""
    return {4: '1角', 3: '2角', 2: '3角', 1: '4角'}.get(len(corners or []))


def named_site(pairs, kaku=True):
    """#798 追試（2026-12-22）：結果ページの地点名から最初の通過地点を読む。名前が全部「N角／Nコーナー」で読め、
    番号が連続して4で終わるときだけ 'N角'。1角→4角のように飛ぶ、2周、番号が重なる・読めない名前があるときは None
    （保留）。名前が全く無いときは first_site（数え方）に任せる＝'COUNT' を返す。"""
    names = [str(name) for name, v in pairs or [] if 'コーナー' in str(name) or (kaku and str(name).endswith('角'))]
    if not names:
        return 'COUNT'
    if any('周' in n for n in names):
        return None
    nums = []
    for n in names:
        m = re.search(r'([1-4])\s*(?:角|コーナー)', n)
        if not m:
            return 'COUNT'
        nums.append(int(m.group(1)))
    if nums[-1] != 4 or nums != list(range(nums[0], 5)):
        return None
    return f'{nums[0]}角'


def from_rakuten_backfill(rec, kaku=False):
    """runtime/local_autopilot/backfill.py record -> race (order / payouts / header; per-row cells mapped
    where the class names are known: number, order, position=枠). kaku: see official_corners / load_sources."""
    v, h, res = rec['venue_id'], rec.get('header') or {}, rec.get('result') or {}
    rid = f"{v}_{rec['race_date'].replace('-', '')}_R{int(rec['race_no']):02d}"
    order = res.get('order') or []
    runners = []
    for c in rec.get('rows') or []:
        no = _int(c.get('number'))
        if not no:
            continue
        fin = order.index(no) + 1 if no in order else None
        st = re.match(r'([牡牝セ騸])\s*(\d+)', c.get('state') or '')
        w = re.findall(r'[+-]?\d+', (c.get('weight') or '').replace('±', '+'))
        runners.append({'no': no, 'frame': _int(c.get('position')), 'name': c.get('horse') or c.get('name'),
                        'horse_key': ('RKT:' + c['horse_id']) if c.get('horse_id') else (c.get('horse') or c.get('name')),
                        'finish': fin, 'sex': st[1] if st else None, 'age': int(st[2]) if st else None,
                        'load': c.get('weightTax'), 'bw': int(w[0]) if w else None, 'bw_chg': int(w[1]) if len(w) > 1 else None,
                        'jockey': re.sub(r'\s*\(.*', '', c.get('jockey') or '').lstrip('☆▲△◇★') or None,
                        'trainer': c.get('tamer'), 'time': _time(c.get('time')), 'last3f': c.get('spurt'),
                        'status': 'RAN' if fin else ('SCRATCH' if no in (res.get('non_starters') or []) else 'DNF'),
                        'pop': _int(c.get('rank')), 'sire': None, 'damsire': None})
    corners = official_corners(h.get('corners'), kaku)
    pays = {}
    for k in ('WIN', 'PLACE'):
        for combo, yen in ((res.get('payouts') or {}).get(k) or {}).items():
            pays.setdefault(k, {})[str(_int(combo))] = yen
    return {rid: {'race_id': rid, 'date': rec['race_date'], 'venue': v, 'race_no': rec['race_no'], 'surface': h.get('surface', 'DIRT'),
                  'distance': h.get('distance'), 'going': h.get('going') or '', 'weather': h.get('weather'), 'cond': h.get('race_name', ''),
                  'field': sum(1 for r in runners if r['status'] != 'SCRATCH') or len(order),
                  'first_corner': corner_positions(corners[0]) if corners else {}, 'first_site': first_site(corners),
                  'last_corner': corner_positions(corners[-1]) if corners else {},
                  'runners': runners, 'payouts': pays, 'source': 'RAKUTEN_RESULT_PAGE'}}


def misfiled_nonstarters(rec):
    """取消/除外 horses the stored result page marks in the 着差 (lead) cell but the stored result block does not list
    as non_starters. Records fetched before settle.parse_result read that cell (2026-12-07) keep them as 競走中止."""
    res = (rec or {}).get('result') or {}
    known = {_int(x) for x in (res.get('non_starters') or [])}
    return sorted({_int(c.get('number')) for c in (rec or {}).get('rows') or []
                   if _int(c.get('number')) and not str(c.get('order') or '').isdigit()
                   and str(c.get('lead') or '') in ('取消', '除外') and _int(c.get('number')) not in known})


def relabel_nonstarters(rec):
    """Copy of the record with the misfiled horses moved to non_starters (the stored file is never rewritten)."""
    gone = misfiled_nonstarters(rec)
    if not gone:
        return rec, []
    res = dict(rec.get('result') or {})                      # a called-off race is stored with result null
    res['non_starters'] = sorted({_int(x) for x in (res.get('non_starters') or [])} | set(gone))
    res['did_not_finish'] = [h for h in res.get('did_not_finish') or [] if _int(h) not in gone]
    return dict(rec, result=res), gone


def relabel_evidence(root, races, kaku=False):
    """Rebuild the Rakuten races whose 取消/除外 horses were stored as 競走中止 and count them. Since the Owner decision of
    2026-12-18 load_sources() already applies the same correction (production EXT tables included), so on its output this
    only reports the counts. Races that come from the NAR CSV are left alone. Returns {'races': n, 'horses': n}."""
    from pathlib import Path
    n_r = n_h = 0
    for p in sorted((Path(root) / 'backfill' / 'results').glob('*/*.json')):
        try:
            rec, gone = relabel_nonstarters(json.loads(p.read_text()))
            if not gone:
                continue
            new = from_rakuten_backfill(rec, kaku)
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            continue
        for rid, race in new.items():
            if (races.get(rid) or {}).get('source') == 'RAKUTEN_RESULT_PAGE':
                races[rid] = race
                n_r, n_h = n_r + 1, n_h + len(gone)
    return {'races': n_r, 'horses': n_h}


# ------------------------------------------------------------------ per-start rows with pre-race history features
CIRCUIT = {'OHI': 'NANKAN', 'FNB': 'NANKAN', 'KAW': 'NANKAN', 'URW': 'NANKAN', 'MIZ': 'IWATE', 'MOR': 'IWATE',
           'SON': 'HYOGO', 'HMJ': 'HYOGO'}


def _circ(v):
    return CIRCUIT.get(v, v)


def starts(races):
    """Flatten to one row per start of a horse that ran; attach pre-race features from the horse's earlier starts."""
    hist = defaultdict(list)
    out = []
    for race in sorted(races.values(), key=lambda r: (r['date'], r['venue'], r['race_no'] or 0)):
        field = race.get('field') or sum(1 for x in race['runners'] if x['status'] != 'SCRATCH')
        f3s = [_f3(x.get('last3f')) for x in race['runners'] if x['status'] == 'RAN']
        best3 = min([v for v in f3s if v], default=None)
        for x in race['runners']:
            if x['status'] == 'SCRATCH' or not x.get('no'):
                continue
            prev = [p for p in hist.get(x.get('horse_key'), []) if p['date'] < race['date']]
            last = prev[-1] if prev else None
            early = [p['fc_ratio'] for p in prev[-5:] if p['fc_ratio'] is not None]
            fc = race['first_corner'].get(x['no'])
            lc = race['last_corner'].get(x['no'])
            prior5 = [p for p in prev[-5:] if p.get('fc') and p.get('lc')]
            gains = [p['fc'] - p['lc'] for p in prior5]
            row = {'race_id': race['race_id'], 'date': race['date'], 'venue': race['venue'], 'surface': race['surface'],
                   'distance': race['distance'], 'band': dist_band(race['distance']), 'going': going_class(race['going']),
                   'cls': class_code(race['cond']), 'field': field, 'fband': field_band(field), 'frame': x.get('frame'),
                   'no': x['no'], 'horse': x.get('horse_key'), 'pop': x.get('pop'), 'finish': x.get('finish'),
                   'ran': x['status'] == 'RAN', 'time': x.get('time'), 'sire': x.get('sire'),
                   'win_pay': (race['payouts'].get('WIN') or {}).get(str(x['no'])),
                   'place_pay': (race['payouts'].get('PLACE') or {}).get(str(x['no'])),
                   'fc': fc, 'lc': lc, 'fc_ratio': (fc - 1) / max(1, field - 1) if fc else None,
                   'lc_ratio': (lc - 1) / max(1, field - 1) if lc else None,
                   'front_candidate': (sum(early) / len(early) <= 0.25) if len(early) >= 2 else None,
                   'jockey': x.get('jockey') or None, 'last3f': _f3(x.get('last3f')),
                   'fastest3f': (None if best3 is None or _f3(x.get('last3f')) is None else _f3(x.get('last3f')) == best3),
                   'special': special_flag(race['venue'], race.get('cond')),
                   'prev_led': (last['fc'] == 1) if last and last.get('fc') else None,
                   'prev_dist': last['distance'] if last else None, 'prev_venue': last['venue'] if last else None,
                   'days_since': (date.fromisoformat(race['date']) - date.fromisoformat(last['date'])).days if last else None,
                   'mpa_gain': max(gains) if gains else None,
                   'direct_win': (any(p['venue'] == race['venue'] and p['distance'] == race['distance'] and p.get('finish') == 1
                                      for p in prev) if prev else None),
                   'last_finish': last.get('finish') if last else None,
                   'age': x.get('age'), 'prev_fc': last.get('fc') if last else None,
                   'prev_lc': last.get('lc') if last else None,
                   # 出戻り (YouTube ゆっくり解説「見逃してるぜ？その穴馬」パターン1): came from another venue AND had run
                   # here before that move. NEW_MOVE = from another venue, never ran here before. SAME = last start here.
                   # Venues that share horses on a rotation (南関4場 / 岩手 / 兵庫) count as one circuit, so a
                   # rotation start is SAME, not a move.
                   'move': (None if not last else 'SAME' if _circ(last['venue']) == _circ(race['venue']) else
                            'RETURN' if any(_circ(p['venue']) == _circ(race['venue']) for p in prev[:-1]) else 'NEW_MOVE')}
            out.append(row)
            hist[x.get('horse_key')].append({'date': race['date'], 'distance': race['distance'], 'venue': race['venue'],
                                             'fc_ratio': row['fc_ratio'], 'fc': fc, 'lc': lc, 'finish': x.get('finish')})
    return out


# ------------------------------------------------------------------ cell statistics
def wilson(k, n, z=1.96):
    if not n:
        return None
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(c - h, 4), round(c + h, 4)]


def expected_top3(rows):
    base = defaultdict(lambda: [0, 0])
    for r in rows:
        if r['pop']:
            k = (r['venue'], min(r['pop'], 10), r['fband'])
            base[k][0] += 1
            base[k][1] += bool(r['finish'] and r['finish'] <= 3)
    return {k: v[1] / v[0] for k, v in base.items() if v[0]}


def cell(rows, table, conditions, exp=None, source='', period=None):
    n = len(rows)
    c = [sum(1 for r in rows if r['finish'] == i) for i in (1, 2, 3)]
    rate = lambda k: round(k / n, 4) if n else None
    win_stake = sum(1 for r in rows)
    out = {'table': table, 'conditions': conditions, 'unit': 'start', 'source': source, 'period': period,
           'races': len({r['race_id'] for r in rows}), 'starts': n, 'unique_horses': len({r['horse'] for r in rows}),
           'n1': c[0], 'n2': c[1], 'n3': c[2], 'nout': n - sum(c),
           'win': rate(c[0]), 'p2': rate(c[1]), 'p3': rate(c[2]), 'top2': rate(c[0] + c[1]), 'top3': rate(sum(c)),
           'win_ci95': wilson(c[0], n), 'top3_ci95': wilson(sum(c), n),
           'roi_win': round(sum(r['win_pay'] or 0 for r in rows if r['finish'] == 1) / (100 * win_stake), 3) if win_stake else None,
           'roi_place': round(sum(r['place_pay'] or 0 for r in rows) / (100 * win_stake), 3) if win_stake else None,
           'missing_pop': sum(1 for r in rows if not r['pop']), 'small_sample': n < MIN_N}
    if exp is not None:
        e = sum(exp.get((r['venue'], min(r['pop'], 10), r['fband']), 0) for r in rows if r['pop'])
        out['expected_top3'] = round(e, 2)
        out['ae_top3'] = round(sum(c) / e, 3) if e else None
    return out


def _period(rows):
    ds = sorted(r['date'] for r in rows)
    return [ds[0], ds[-1]] if ds else None


def build(races, source, date_range=None):
    rows = starts(races)                           # history always from every race (a validation start still sees
    if date_range:                                 # its discovery-period previous starts); only the cells are cut
        lo, hi = date_range
        rows = [r for r in rows if (lo is None or r['date'] >= lo) and (hi is None or r['date'] < hi)]
    exp = expected_top3(rows)
    per = _period(rows)
    tables = defaultdict(list)

    def group(table, keyf, names, sub=None, with_exp=True):
        g = defaultdict(list)
        for r in (sub if sub is not None else rows):
            k = keyf(r)
            if k is not None and None not in k:
                g[k].append(r)
        for k, rs in sorted(g.items(), key=lambda kv: tuple(str(x) for x in kv[0])):
            tables[table].append(cell(rs, table, dict(zip(names, k)), exp if with_exp else None, source, per))

    # T1 base
    by_race = defaultdict(list)
    for r in rows:
        by_race[r['race_id']].append(r)
    base = defaultdict(list)
    for rid, rs in by_race.items():
        r0 = rs[0]
        base[(r0['venue'], r0['surface'], r0['distance'], r0['cls'])].append(rs)
    for k, rlist in sorted(base.items(), key=lambda kv: tuple(str(x) for x in kv[0])):
        wt = sorted(x['time'] for rs in rlist for x in rs if x['finish'] == 1 and x['time'])
        fav = [x for rs in rlist for x in rs if x['pop'] == 1]
        tables['T1_BASE'].append({'table': 'T1_BASE', 'conditions': dict(zip(('venue', 'surface', 'distance', 'class'), k)),
                                  'source': source, 'period': per, 'races': len(rlist),
                                  'avg_field': round(sum(len(rs) for rs in rlist) / len(rlist), 2),
                                  'win_time_median': wt[len(wt) // 2] if wt else None,
                                  'fav_win': round(sum(1 for x in fav if x['finish'] == 1) / len(fav), 4) if fav else None,
                                  'fav_top3': round(sum(1 for x in fav if x['finish'] and x['finish'] <= 3) / len(fav), 4) if fav else None,
                                  'small_sample': len(rlist) < 12})
    group('T2_POP', lambda r: (r['venue'], r['band'], pop_band(r['pop'])), ('venue', 'band', 'pop'), with_exp=False)
    group('T3_GATE', lambda r: (r['venue'], r['distance'], r['going'], r['fband'], r['frame']),
          ('venue', 'distance', 'going', 'field_band', 'frame'))
    # T4 front: three denominators
    cand = [r for r in rows if r['front_candidate'] is not None and r['fc_ratio'] is not None]
    g = defaultdict(lambda: [0, 0])
    for r in cand:
        k = (r['venue'], r['band'], r['front_candidate'])
        g[k][0] += 1
        g[k][1] += r['fc_ratio'] <= 0.25
    for k, (n, hit) in sorted(g.items(), key=lambda kv: tuple(str(x) for x in kv[0])):
        tables['T4_FRONT'].append({'table': 'T4_FRONT', 'stage': 'TAKE_POSITION', 'source': source, 'period': per,
                                   'conditions': dict(zip(('venue', 'band', 'pre_race_front_candidate'), k)),
                                   'starts': n, 'took_lead_group': hit, 'rate': round(hit / n, 4), 'ci95': wilson(hit, n),
                                   'small_sample': n < MIN_N})
    took = [r for r in rows if r['fc_ratio'] is not None and r['fc_ratio'] <= 0.25 and r['lc_ratio'] is not None]
    g = defaultdict(lambda: [0, 0])
    for r in took:
        g[(r['venue'], r['band'])][0] += 1
        g[(r['venue'], r['band'])][1] += r['lc_ratio'] <= 0.25
    for k, (n, hit) in sorted(g.items()):
        tables['T4_FRONT'].append({'table': 'T4_FRONT', 'stage': 'KEEP_POSITION', 'source': source, 'period': per,
                                   'conditions': dict(zip(('venue', 'band'), k)), 'starts': n, 'kept_to_last_corner': hit,
                                   'rate': round(hit / n, 4), 'ci95': wilson(hit, n), 'small_sample': n < MIN_N})
    group('T4_FRONT_FINISH', lambda r: (r['venue'], r['band'], None if r['lc'] is None else min(r['lc'], 6)),
          ('venue', 'band', 'last_corner_pos(6=6+)'))
    # T5 changes vs the previous start
    def dchg(r):
        if not r['prev_dist'] or not r['distance']:
            return None
        d = r['distance'] - r['prev_dist']
        return 'SHORTER' if d <= -100 else 'LONGER' if d >= 100 else 'SAME'
    def gap(r):
        s = r['days_since']
        return None if s is None else '<=14d' if s <= 14 else '15-35d' if s <= 35 else '36-90d' if s <= 90 else '>90d'
    group('T5_DIST_CHANGE', lambda r: (r['venue'], r['band'], dchg(r)), ('venue', 'band', 'distance_change'))
    group('T5_VENUE_CHANGE', lambda r: (r['venue'], None if not r['prev_venue'] else ('SAME' if r['prev_venue'] == r['venue'] else 'FROM_' + r['prev_venue'])),
          ('venue', 'previous_venue'))
    group('T5_INTERVAL', lambda r: (r['venue'], gap(r)), ('venue', 'days_since_last'))
    group('T5_OHI_COURSE', lambda r: None if r['venue'] != 'OHI' or r['prev_venue'] != 'OHI' else
          (r['venue'], ohi_course(r['distance']), ohi_course(r['prev_dist'])), ('venue', 'course', 'previous_course'))
    group('T5_MON_COURSE', lambda r: None if r['venue'] != 'MON' or r['prev_venue'] != 'MON' else
          (r['venue'], mon_course(r['distance']), mon_course(r['prev_dist'])), ('venue', 'course', 'previous_course'))
    # T6-T9: YouTube claim checks (unverified claims; evidence only)
    group('T6_JOCKEY', lambda r: (r['venue'], r['distance'], r['jockey']), ('venue', 'distance', 'jockey'))
    group('T7_LAST3F', lambda r: (r['venue'], r['distance'], r['fastest3f'], last_corner_band(r['lc'])),
          ('venue', 'distance', 'fastest_last3f', 'last_corner_band'))
    g = defaultdict(lambda: [0, 0])
    for r in rows:
        if r['prev_led'] and r['fc'] is not None:
            g[(r['venue'], r['distance'], r['special'])][0] += 1
            g[(r['venue'], r['distance'], r['special'])][1] += r['fc'] == 1
    for k, (n, hit) in sorted(g.items(), key=lambda kv: tuple(str(x) for x in kv[0])):
        tables['T8_LEAD_REPEAT'].append({'table': 'T8_LEAD_REPEAT', 'source': source, 'period': per,
                                         'conditions': dict(zip(('venue', 'distance', 'special'), k)),
                                         'starts': n, 'led_again': hit, 'rate': round(hit / n, 4), 'ci95': wilson(hit, n),
                                         'small_sample': n < MIN_N})
    # T10-T12: venue-canon checks from the 2026-11-19 Drive reading (佐賀 v1.2-SAG / 盛岡 v5.0-MOR / 浦和 v1.7 候補)
    group('T10_CRZ', lambda r: (r['venue'], r['band'], r['cls'], None if r['lc'] is None else min(r['lc'], 6)),
          ('venue', 'band', 'class', 'last_corner_pos(6=6+)'))
    group('T11_MPA', lambda r: (r['venue'], r['band'], mpa_band(r['mpa_gain'])), ('venue', 'band', 'max_gain_prev5'))
    group('T12_DIRECT', lambda r: None if r['direct_win'] is None else
          (r['venue'], r['distance'], r['direct_win'], finish_band(r['last_finish'])),
          ('venue', 'distance', 'same_venue_distance_win_before', 'last_finish'))
    group('T9_SPECIAL', lambda r: (r['venue'], r['special'], pop_band(r['pop'])), ('venue', 'special', 'pop'), with_exp=False)
    # T13-T15: claim checks from the Owner-added YouTube transcripts (2026-11-19, ゆっくり解説 地方各場シリーズ). Evidence only.
    # T13 名古屋「重・不良の日は荒れる」/ 高知「乾くほど荒れる」: popularity band x going, per venue.
    group('T13_POP_GOING', lambda r: (r['venue'], r['going'], pop_band(r['pop'])), ('venue', 'going', 'pop'), with_exp=False)
    # T14 名古屋/金沢「連複は堅いが連単が跳ねる（着順荒れ）」: race level. Among races whose top-3 finishers were all
    # popularity 1-3, how often was the order not the popularity order, and how often did popularity 1 win.
    g = defaultdict(lambda: [0, 0, 0, 0, 0])
    for rid, rs in by_race.items():
        top = sorted((x for x in rs if x['finish'] in (1, 2, 3)), key=lambda x: x['finish'])
        if len(top) != 3 or any(not x['pop'] for x in top):
            continue
        k = (rs[0]['venue'], rs[0]['band'])
        g[k][0] += 1
        if {x['pop'] for x in top} == {1, 2, 3}:
            g[k][1] += 1
            g[k][2] += [x['pop'] for x in top] != [1, 2, 3]
            g[k][3] += top[0]['pop'] == 1
        g[k][4] += top[0]['pop'] == 1
    for k, (n, fav3, shuf, fav_win_in, fav_win) in sorted(g.items(), key=lambda kv: tuple(str(x) for x in kv[0])):
        tables['T14_ORDER_SHUFFLE'].append({
            'table': 'T14_ORDER_SHUFFLE', 'unit': 'race', 'source': source, 'period': per,
            'conditions': dict(zip(('venue', 'band'), k)), 'races': n,
            'top3_all_pop123': fav3, 'top3_all_pop123_rate': round(fav3 / n, 4) if n else None,
            'order_not_popularity_given_pop123': shuf,
            'order_shuffle_rate': round(shuf / fav3, 4) if fav3 else None,
            'order_shuffle_ci95': wilson(shuf, fav3), 'pop1_win_given_pop123': fav_win_in,
            'pop1_win_rate': round(fav_win / n, 4) if n else None, 'small_sample': fav3 < MIN_N})
    # T15 出戻り馬: previous start at another venue, and whether the horse had run at this venue before that move.
    group('T15_RETURNEE', lambda r: None if r['move'] is None else (r['venue'], r['move'], finish_band(r['last_finish'])),
          ('venue', 'move', 'last_finish'))
    # T16-T18: 浦和攻略条項 v1.6-URW（v1.5 全文継承部）の仮説・危険人気の検証表（2026-11-20 Drive 精読 q48）。Evidence only.
    def fnb_prev(r):
        if r['venue'] != 'URW' or r['prev_venue'] != 'FNB' or not r['prev_dist']:
            return None
        front = None if r['prev_lc'] is None else ('LC<=3' if r['prev_lc'] <= 3 else 'LC4+')
        chg = None if not r['distance'] else ('SHORTER' if r['distance'] < r['prev_dist'] else 'NOT_SHORTER')
        return (r['venue'], 'FNB1500/1800' if r['prev_dist'] in (1500, 1800) else 'FNB_OTHER', front, chg)
    group('T16_URW_FROM_FNB', fnb_prev, ('venue', 'previous_fnb_distance', 'previous_last_corner', 'distance_change'))
    def aged(r):
        if not r['pop'] or r['pop'] > 2 or not r['distance'] or r['distance'] < 1500 or not r['age'] or r['prev_fc'] is None \
                or r['last_finish'] is None or r['days_since'] is None:
            return None
        fade = r['prev_fc'] <= 2 and r['last_finish'] >= 4
        return (r['venue'], '7+' if r['age'] >= 7 else '<=6', 'FRONT_FADED' if fade else 'OTHER',
                '<=7d' if r['days_since'] <= 7 else '8-14d' if r['days_since'] <= 14 else '15d+')
    group('T17_AGED_FRONT_FAV', aged, ('venue', 'age', 'previous_start', 'days_since_last'))
    group('T18_FAV_FRAME', lambda r: None if not r['pop'] or r['pop'] > 2 else (r['venue'], r['distance'], r['frame']),
          ('venue', 'distance', 'frame'))
    return {'profile': PROFILE, 'class': CLASS, 'source': source, 'period': per, 'races': len(by_race), 'starts': len(rows),
            'min_n': MIN_N, 'leakage_note': LEAK_NOTE, 'tables': dict(tables)}


# ------------------------------------------------------------------ research helpers
def bh_qvalues(cells, key='ae_top3'):
    """Benjamini-Hochberg q-values for 'A/E != 1' over cells (normal approx on top3 counts). Discovery only."""
    ps = []
    for i, c in enumerate(cells):
        e, a = c.get('expected_top3'), (c.get('n1', 0) + c.get('n2', 0) + c.get('n3', 0))
        if not e or not c.get('starts'):
            continue
        var = e * (1 - e / c['starts'])
        if var <= 0:
            continue
        z = (a - e) / math.sqrt(var)
        ps.append((math.erfc(abs(z) / math.sqrt(2)), i))
    ps.sort()
    m, q, prev = len(ps), {}, 1.0
    for rank in range(m, 0, -1):
        p, i = ps[rank - 1]
        prev = min(prev, p * m / rank)
        q[i] = round(prev, 4)
    return q


def time_split(races, cut):
    """(discovery, validation) by date: a lead found before `cut` must hold after it, never re-chosen on both."""
    a = {k: v for k, v in races.items() if v['date'] < cut}
    b = {k: v for k, v in races.items() if v['date'] >= cut}
    return a, b


SPLIT_CUT = '2025-07-01'                           # discovery = before, validation = on/after (Drive q273, 2026-11-25)
SPLIT_Q = 0.10


def _ckey(table, cond):
    return table + '|' + json.dumps(cond, ensure_ascii=False, sort_keys=True)


def split_check(races, source, cut=SPLIT_CUT, q_max=SPLIT_Q):
    """Discovery / validation split for every A/E table (Drive 精読 q273「発見と検証の期間分割」, B3, 2026-11-25).

    The cells are built twice from the same pre-race history: discovery (date < cut) and validation (date >= cut).
    BH q-values are computed on the discovery cells only (per table). A discovery lead (not small sample, q <= q_max)
    is HOLDS when the validation A/E is on the same side of 1.0 with a validation cell of MIN_N starts or more,
    FAILS when it is on the other side, UNTESTED when the validation cell is missing or small. Everything else is
    NOT_A_LEAD. Evidence only (HISTORICAL_BACKFILL_LEARNING): never changes Production, roles or tickets, and a
    HOLDS cell is still only a candidate for an Owner pre-registration."""
    disc = build(races, source, (None, cut))
    val = build(races, source, (cut, None))
    vmap = {_ckey(t, c['conditions']): c for t, cs in val['tables'].items() for c in cs if c.get('ae_top3') is not None}
    out, summary = [], {}
    for t, cs in sorted(disc['tables'].items()):
        cs = [c for c in cs if c.get('ae_top3') is not None]
        if not cs:
            continue
        q = bh_qvalues(cs)
        sm = summary.setdefault(t, {'cells': 0, 'leads': 0, 'HOLDS': 0, 'FAILS': 0, 'UNTESTED': 0})
        for i, c in enumerate(cs):
            v = vmap.get(_ckey(t, c['conditions']))
            lead = not c['small_sample'] and q.get(i) is not None and q[i] <= q_max and c['ae_top3'] != 1
            if not lead:
                verdict = 'NOT_A_LEAD'
            elif v is None or v['small_sample'] or not v.get('ae_top3'):
                verdict = 'UNTESTED'
            else:
                verdict = 'HOLDS' if (c['ae_top3'] > 1) == (v['ae_top3'] > 1) and v['ae_top3'] != 1 else 'FAILS'
            sm['cells'] += 1
            if lead:
                sm['leads'] += 1
                sm[verdict] += 1
            out.append({'table': t, 'conditions': c['conditions'], 'verdict': verdict,
                        'discovery': {'starts': c['starts'], 'top3': c['top3'], 'ae_top3': c['ae_top3'], 'q': q.get(i),
                                      'small_sample': c['small_sample']},
                        'validation': None if v is None else {'starts': v['starts'], 'top3': v['top3'],
                                                              'ae_top3': v['ae_top3'], 'small_sample': v['small_sample']}})
    return {'profile': PROFILE + '+SPLIT', 'class': CLASS, 'source': source, 'cut': cut, 'q_max': q_max, 'min_n': MIN_N,
            'discovery_period': disc['period'], 'validation_period': val['period'],
            'discovery_starts': disc['starts'], 'validation_starts': val['starts'],
            'summary': summary, 'cells': out}


def split_md(sp, top=30):
    L = [f"# 地方 統計表の期間分割（{sp['class']}）", '',
         f"発見 {sp['discovery_period']}（{sp['discovery_starts']}出走）／ 検証 {sp['validation_period']}（{sp['validation_starts']}出走）。"
         f"境目 {sp['cut']}。BH の q 値は発見側だけ（q≤{sp['q_max']}、{sp['min_n']}出走以上を「手がかり」）。"
         '検証側で A/E が同じ向きなら HOLDS、逆なら FAILS、検証側が少数・無しなら UNTESTED。証拠のみ。', '',
         '| 表 | 区分 | 手がかり | HOLDS | FAILS | UNTESTED |', '|---|---|---|---|---|---|']
    for t, s in sp['summary'].items():
        L.append(f"| {t} | {s['cells']} | {s['leads']} | {s['HOLDS']} | {s['FAILS']} | {s['UNTESTED']} |")
    held = [c for c in sp['cells'] if c['verdict'] == 'HOLDS']
    held.sort(key=lambda c: c['discovery']['q'])
    if held:
        L += ['', f'## 検証期間でも同じ向きだった手がかり（q の小さい順、上位{top}）', '',
              '| 表 | 条件 | 発見 出走 / A/E / q | 検証 出走 / A/E |', '|---|---|---|---|']
        for c in held[:top]:
            d, v = c['discovery'], c['validation']
            L.append(f"| {c['table']} | {' / '.join(f'{k}={x}' for k, x in c['conditions'].items())} | "
                     f"{d['starts']} / {d['ae_top3']:.2f} / {d['q']} | {v['starts']} / {v['ae_top3']:.2f} |")
    return '\n'.join(L) + '\n'


def runner_cells(stats, venue, distance, going, field, frame, pop=None):
    """Cells that match one runner today (listed side by side, never multiplied). UNKNOWN stays UNKNOWN."""
    out = []
    want = {'T3_GATE': {'venue': venue, 'distance': distance, 'going': going_class(going), 'field_band': field_band(field), 'frame': frame},
            'T2_POP': {'venue': venue, 'band': dist_band(distance), 'pop': pop_band(pop)}}
    for t, cond in want.items():
        hit = [c for c in stats['tables'].get(t, []) if c['conditions'] == cond]
        out.append(hit[0] if hit else {'table': t, 'conditions': cond, 'status': 'UNKNOWN_NO_CELL'})
    return out


def md(stats, top=20):
    L = [f"# 地方 統計表（{stats['class']}）", '',
         f"出典 {stats['source']} ／ 期間 {stats['period']} ／ {stats['races']}R・{stats['starts']}出走。"
         f"{MIN_N}出走未満は参考値。{stats['leakage_note']}", '']
    t2 = stats['tables'].get('T2_POP', [])
    if t2:
        L += ['## 人気別 着順の内訳（場×距離帯）', '', '| 場 | 距離帯 | 人気 | 出走 | 1着 | 2着 | 3着 | 3着内率(95%) | 単回収 | 複回収 |',
              '|---|---|---|---|---|---|---|---|---|---|']
        for c in t2:
            k = c['conditions']
            ci = c['top3_ci95'] or ['-', '-']
            L.append(f"| {k['venue']} | {k['band']} | {k['pop']} | {c['starts']}{'※' if c['small_sample'] else ''} | {c['n1']} | {c['n2']} | {c['n3']} | "
                     f"{c['top3']:.1%} ({ci[0]:.0%}–{ci[1]:.0%}) | {c['roi_win']:.0%} | {c['roi_place']:.0%} |")
    for name, title in (('T3_GATE', '枠（A/E＝人気から見た期待3着内に対する実績）'), ('T5_DIST_CHANGE', '距離変更'),
                        ('T5_INTERVAL', '出走間隔'), ('T4_FRONT_FINISH', '4角位置→着順'),
                        ('T6_JOCKEY', '騎手×距離（YouTube主張の検証用・未検証）'),
                        ('T7_LAST3F', '上がり最速×4角位置（YouTube主張の検証用・未検証）'),
                        ('T10_CRZ', 'クラス×4角位置→着順（佐賀CRZ-SAG／盛岡の検証用）'),
                        ('T11_MPA', '近5走の最大進出（1角→4角）（MPA-SAG／MAI-MORの検証用）'),
                        ('T12_DIRECT', '同場同距離の勝利歴×前走着順（浦和v1.7候補 Direct Evidenceの検証用）'),
                        ('T16_URW_FROM_FNB', '船橋→浦和替わり（浦和v1.6 第21条 仮説の検証用）'),
                        ('T17_AGED_FRONT_FAV', '1・2番人気×高齢×前走先行失速×間隔（浦和 第28条14 危険人気の検証用）'),
                        ('T18_FAV_FRAME', '1・2番人気×枠（浦和 第28条12 外枠人気馬の検証用）')):
        cs = [c for c in stats['tables'].get(name, []) if not c['small_sample'] and c.get('ae_top3')]
        if not cs:
            continue
        cs.sort(key=lambda c: -abs(math.log(c['ae_top3'])))
        L += ['', f'## {title}：A/E の偏りが大きい区分（{MIN_N}出走以上、上位{top}）', '',
              '| 条件 | 出走 | 3着内率 | A/E | 単回収 |', '|---|---|---|---|---|']
        for c in cs[:top]:
            L.append(f"| {' / '.join(f'{k}={v}' for k, v in c['conditions'].items())} | {c['starts']} | {c['top3']:.1%} | "
                     f"{c['ae_top3']:.2f} | {c['roi_win']:.0%} |")
    return '\n'.join(L) + '\n'


def dump(stats, path):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(stats, f, ensure_ascii=False)


def load_sources(root, nar_root=None, kaku=False):
    """All historical races available under the autopilot output root: NAR CSV months (hist/nar/<YYYYMM>/*.csv,
    preferred when present) and the Rakuten backfill results (backfill/results/<date>/*.json).
    kaku=True also reads the passing orders of the venues whose page says '3角' (official_corners). The evidence tables
    and krs_calib pass True; the production EXT tables pass ext_connect.kaku_reading(): True only after the rule the
    Owner fixed on 2026-12-25 for OD-LOCAL-20261220-EXT-KAKU (table_window.decide_kaku) recorded READ_KAKU."""
    from pathlib import Path
    root = Path(root)
    races = {}
    for rec in sorted((root / 'backfill' / 'results').glob('*/*.json')):
        try:
            # Owner 2026-12-18「１外す」(OD-LOCAL-20261218-EXT-NONSTART): 取消/除外 stored as 競走中止 before 2026-12-07
            # are not starts, for the production EXT tables as well as the evidence tables. Stored files are unchanged.
            races.update(from_rakuten_backfill(relabel_nonstarters(json.loads(rec.read_text()))[0], kaku))
        except (ValueError, KeyError, TypeError, AttributeError):
            continue
    src = ['RAKUTEN_RESULT_PAGE'] if races else []
    months = {m.name: m for m in sorted((root / 'hist' / 'nar').glob('*'))}
    if nar_root:                                   # e.g. the Owner's NAR ZIPs extracted on the runner (not in Git)
        months.update({m.name: m for m in sorted((Path(nar_root) / 'hist' / 'nar').glob('*')) if m.name not in months})
    for _, m in sorted(months.items()):
        rl, hl, pb = (sorted(m.glob(f'*_{k}.csv')) for k in ('racelist', 'horselist', 'payback'))
        if rl and hl and pb:
            races.update(from_nar_csv(rl[0].read_bytes(), hl[0].read_bytes(), pb[0].read_bytes()))
            src.append('NAR_OFFICIAL_CSV:' + m.name)
    nar = sorted(x.split(':')[1] for x in src if x.startswith('NAR_OFFICIAL_CSV:'))
    src = [x for x in src if not x.startswith('NAR_OFFICIAL_CSV:')] + (
        [f'NAR_OFFICIAL_CSV:{nar[0]}-{nar[-1]} ({len(nar)} months)'] if nar else [])
    return races, '+'.join(src) or 'NONE'


def write(root, name='hist_stats'):
    from pathlib import Path
    races, src = load_sources(root, kaku=True)
    if not races:
        return None
    relabelled = relabel_evidence(root, races, kaku=True)
    st = build(races, src)
    st['nonstart_relabel'] = relabelled
    dump(st, Path(root) / f'{name}.json')
    Path(root, f'{name}.md').write_text(md(st))
    write_split(root, name, races, src)
    return st


def write_split(root, name='hist_stats', races=None, src=None, min_age_h=20):
    """Discovery / validation split files (evidence only, never raises). Uses the NAR official CSVs when the runner
    has them (KM_NAR_ROOT, as ext_connect does) so the discovery side (before SPLIT_CUT) is not empty; rebuilt at
    most once per `min_age_h` hours because it builds the tables twice."""
    import os
    import time
    from pathlib import Path
    out = Path(root) / f'{name}_split.json'
    try:
        if out.exists() and time.time() - out.stat().st_mtime < min_age_h * 3600:
            return None
        nar = os.environ.get('KM_NAR_ROOT')
        if nar or races is None:
            races, src = load_sources(root, nar, kaku=True)
            relabel_evidence(root, races, kaku=True)
        sp = split_check(races, src)
        from runtime.local_autopilot import key_audit   # B5 n267: NAR/Rakuten horse_key link rate (evidence only)
        key_audit.write(root, races)
        dump(sp, out)
        Path(root, f'{name}_split.md').write_text(split_md(sp))
        return sp
    except Exception:
        return None
