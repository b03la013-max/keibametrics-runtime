"""KeibaMetrics BAN (ばんえい・帯広) Static engine — v4.0-BAN implementation spec (Owner-approved 2026-11-19).

Implements the executable core of ばんえい攻略条項 (2026-08-03) + v2.3-BAN as one deterministic pass:
base indices (水分ボンバー first, own fallback) -> ISV/LIS -> BTA/MPA/BRS (キンタロー 区間実測) ->
WDA/FLA (no double count) -> JBR/ADF/BWL/CPU/POF/MOP/PCH/CCI -> DCR -> TPI ->
three rankings (1着 / 3着以内 / 穴複勝) -> roles W/P2/P3 -> marks, F3S, S3H, AKI, ASI.

Owner decisions applied: BSI weights 0.40/0.35/0.25 (provisional), TPI adjustments = midpoint of each
条項 range, 水分ボンバー weight 0.30 inside BSI source blend. Nothing here is a probability or EV
(全版共通: 未較正値の確率・EV表示禁止). Unknown values stay None -> neutral, never 0 (v2.3 第8条).
"""
from statistics import mean

BSI_W = {'recent': 0.40, 'track': 0.35, 'avg': 0.25}          # Owner 2026-11-19: provisional
SBO_SHARE = 0.30                                              # Owner 2026-11-18: 水分ボンバー 30% start
MID = lambda lo, hi: (lo + hi) / 2.0                          # Owner 2026-11-19: midpoint of ranges
PICKS_W = 0.0                                                 # production 0; shadow PICKS (キンタロー推奨ボックス)
TRACKFIT_W = None                                             # production None; shadow TRACKFIT (軽馬場/重馬場の評価)
# 変換・合成の係数（改善の仕組みで影の候補として動かせるように名前を付けた。値は現行どおり）
BTA_BANDS = ((18, 6.0), (22, 3.0), (27, 0.0), (34, -3.0), (999, -6.0))   # 攻略条項 BTA-B（秒以下 → 補正）
MPA_BANDS = ((5, 5.0), (3, 3.0), (1, 1.5), (0, 0.0))                     # 攻略条項 MPA-B（前進頭数以上 → 補正、後退は MPA_BACK）
MPA_BACK = -2.0
BRS_BANDS = ((2, 4.0), (1, 2.0), (0, 0.0))                               # BRS-B（障害後の順位上昇 → 補正、後退は BRS_BACK）
BRS_BACK = -2.0
SCORE = {'win_brs': 0.5, 'win_bta': 0.5, 'unconfirmed_pen': 2.0,         # 1着・3着内・穴の合成（実装時の仮置き）
         'place_stable': 2.0, 'hole_longshot': 3.0, 'longshot_pop': 7,
         'isv': {'VERY_STABLE': 4, 'STABLE': 2, 'STANDARD': 0, 'UNSTABLE': -2, 'UNKNOWN': 0}}
COMP_W = {'bta': 1.0, 'mpa': 1.0, 'brs': 1.0, 'wda': 1.0, 'front': 1.0, 'jbr': 1.0,   # production all 1.0 (TPI 不変)。
          'adf': 1.0, 'bwl': 1.0, 'cci': 1.0, 'cpu': 1.0}                        # KCP-BAN: 識別力の低い成分を0にする影の候補用
MARKET_FREE = False      # production False; shadow NOMKT: 第1段階（競走予測）で人気・オッズを一切使わない（予想ファースト・オッズセカンドの検証）
MARKET_W = 0.0                                                # production 0 (market not blended); shadow challengers only
MARKET_W_PLACE = 0.0     # production 0; shadow MKT_PLACE50: 人気を複勝順位（2・3着の列）だけに混ぜる。勝ちの順位（◎・1着候補）は変えない（2026-12-02 開催の無い日の作業、ROLE_P2_MISS）
MARKET_W_CLOSE = 0.0     # production 0; shadow MKT50_CLOSE: レースの型（intel.race_structure、人気を混ぜる前の win_score）が MARKET_CLOSE_STRUCTS のときだけ人気を混ぜる
BENTER_CL = None         # production None; shadow BENTER_CL（2026-12-26 開催の無い日の作業 (h)、benter_study.py）: {'own': a, 'mkt': b}。
                         # 勝ちの順位（win_rank）だけを a·(レース内で標準化した win_score)＋b·log(単勝オッズの正規化勝率) の順に付け直す。
                         # 全馬にオッズが無いレースは本番どおり。複勝順位・役割の人数・券面規則は不変。順位にだけ使い、確率・EV は出さない
MARKET_CLOSE_STRUCTS = ('MIXED', 'THREE')   # 混戦・三強（上位の差が小さく、本番の順位が決めきれていない型）
SECOND_EVAL = None       # production None; shadow SECOND_SPLIT（2026-12-07 開催の無い日の作業 (k)、PRED-SECOND・Head-local P2・Pair-local P3）:
                         # 2着の列（P2・三連複2列目・三連単2着）と3着の列（P3・3列目）を、複勝順位とは別の順位で並べる。
                         # {'second': {材料: 重み}, 'third': {材料: 重み}}、材料は place（複勝順位）・pop（人気）・picks（キンタロー推奨の数、多いほど上）。
                         # レース内の順位（同値は平均順位）の重み付き和が小さいほど上。人気の無い馬がいるレースは本番どおり（複勝順位）。
                         # 1着候補ごとの2着の順位は「この順位から1着候補を除いたもの」（Harville・Henery 型は勝ちの強さの比なので並びを変えない。
                         # 1着候補との脚質・重量差の交互作用は 105R で見つからなかった＝IMPROVEMENT_LOG の開催の無い日の作業台帳）。
SECOND_P3_SAME_COUNT = False   # production False; shadow SECOND_SPLIT_EQ（2026-12-09 開催の無い日の作業）: SECOND_EVAL の3着の列で P3 を作るとき、
                         # P3 の旗の頭数（BUY＋MONITOR）を本番（複勝順位6位以内 ∪ 穴順位6位以内）と同じにそろえる。BUY は third_rank 6位以内のまま、
                         # MONITOR は穴順位の上から、本番の頭数に届くまで（SECOND_SPLIT の 3着∈P3 の増加が頭数の増加によるかを分ける同数の対照）。
NEP_RULE = None          # production None; shadow NEP_TRIM（2026-12-08 開催の無い日の作業 (l)、来ない馬の識別＝逆方向の予測）:
                         # {'comment_neg': True} のとき、厩舎・公式コメントが否定的（cci<0 または BWL 信号 comment_weak）の馬を
                         # 勝ち・複勝・穴の順位の最下位へ移し、空いた役割（W/P2/P3）を次の馬へ回す（同じ人数・同じ30点上限）。
                         # 情報不足・初出走・転入・少キャリア・人気薄・総合指数下位だけを理由には外さない（UNKNOWN と能力不足を分ける）。
                         # 105R の参考値：外す16頭・3着内0頭（誤除外率 0%、q＝14/14）。0/16 の上側95%は約17%（n が小さい）。
                         # {'pop_bottom': k}（2026-12-24 開催の無い日の作業 (l)、NEP の人気版）：単勝人気の下から k 頭（全頭の人気が
                         # そろうレースだけ）を同じように最下位へ移す。12/23 の (f) で人気の下から2頭の誤除外が保留 9.6%・q＝0.81。
NO_HONMEI_MAJORITY_IGNORE = True    # 本番 True（2026-12-05 P0）。本命禁止（5-2 強制降格・MOP・POF・ADF）が出走の半数以上に付いたら、
                                    # 見分けに使えていないとみなし◎は勝ち順位1位（全頭禁止のときの従来の扱いと同じ）。
                                    # 12/04 11R：10頭中9頭が禁止→免れた勝ち順位10位の馬が◎になった（全頭なら1位、9頭なら10位という不連続）
NO_HONMEI_IGNORE_ALL = False         # 本番 False。影の候補 HONMEI_NO_BAN（2026-12-21）で True：本命禁止（5-2・MOP・POF・ADF）を
                                     # ◎選びに使わず、勝ち順位1位を◎にする（12/21 6R・10R は禁止された1位が勝った）

RULESET = 'KM-BAN-v4.0-static-r1'


def _f(x):
    try:
        return None if x is None or x == '' else float(x)
    except (TypeError, ValueError):
        return None


def moisture_band(m):
    """攻略条項 第6節: 乾燥 ~1.5%, 中間, 湿った軽い馬場. Value alone never fixes 時計 (第21-5)."""
    m = _f(m)
    if m is None:
        return 'UNKNOWN'
    if m <= 1.5:
        return 'DRY'
    if m < 2.6:
        return 'MID'
    return 'WET'


# ---------------------------------------------------------------- base indices (spec 3-1)
def base_indices(h, moisture):
    """近走 / 馬場 / 平均 from 水分ボンバー speed indices (h['sbo_past'] = [{'idx','moisture'}...], newest
    first); fallback h['own_past'] (same shape, own time-based index). Provenance kept per value."""
    band = moisture_band(moisture)
    out = {}
    pre = h.get('idx_pre')                         # precomputed (e.g. NAR-ledger own index), lowest priority
    for src_key, src in (('sbo_past', 'SBO'), ('own_past', 'OWN')):
        past = [p for p in (h.get(src_key) or []) if _f(p.get('idx')) is not None]
        if not past:
            continue
        rec = _f(past[0]['idx'])
        same = [_f(p['idx']) for p in past if moisture_band(p.get('moisture')) == band and band != 'UNKNOWN']
        trk = mean(same) if same else None
        avg = mean(_f(p['idx']) for p in past[:5])
        for k, v in (('recent', rec), ('track', trk), ('avg', avg)):
            if v is not None and k not in out:
                out[k] = (round(v, 2), src)
    sbo = h.get('idx_sbo') or {}
    for k in BSI_W:                                 # Owner: 水分ボンバー first, blended at SBO_SHARE with own
        sv = _f(sbo.get(k))
        if sv is None:
            continue
        if k in out and out[k][1] in ('OWN',):
            out[k] = (round(SBO_SHARE * sv + (1 - SBO_SHARE) * out[k][0], 2), 'SBO+OWN')
        elif k not in out:
            out[k] = (round(sv, 2), 'SBO')
    for k, v in (pre or {}).items():
        if k in BSI_W and k not in out and v is not None and v == v:
            out[k] = (round(float(v), 2), 'OWN-NAR')
    return {k: (out[k][0] if k in out else None) for k in BSI_W}, {k: out[k][1] for k in out}


def bsi(idx):
    have = {k: v for k, v in idx.items() if v is not None}
    if not have:
        return None
    w = sum(BSI_W[k] for k in have)
    return round(sum(BSI_W[k] * v for k, v in have.items()) / w, 2)


def isv(idx):
    v = [x for x in idx.values() if x is not None]
    if len(v) < 2:
        return None, 'UNKNOWN'
    d = max(v) - min(v)
    lab = 'VERY_STABLE' if d <= 2 else 'STABLE' if d <= 5 else 'STANDARD' if d <= 9 else 'UNSTABLE'
    return round(d, 2), lab


# ---------------------------------------------------------------- barrier / stage (spec 3-2, 3-4)
def bta(past):
    """BTA-B on the newest up-to-5 measured 第2障害 times (sec). Midpoint adjustments (TPI-equivalent)."""
    t = [_f(p.get('barrier_sec')) for p in (past or [])[:5]]
    t = [x for x in t if x is not None]
    if not t:
        return None, 'UNCONFIRMED', None
    m = mean(t)
    adj = next(v for lim, v in BTA_BANDS if m <= lim)
    spread = max(t) - min(t) if len(t) >= 2 else None
    ev = ('STABLE' if len(t) >= 3 and spread is not None and spread <= 6 else
          'CONDITIONAL' if len(t) >= 2 else 'PROVISIONAL')       # v2.7 BAN-BRES: 1回成功≠Stable
    return adj, ev, round(m, 1)


def mpa(past):
    g = []
    for p in (past or [])[:5]:
        a, b = _f(p.get('pos_first')), _f(p.get('pos_barrier'))
        if a is not None and b is not None:
            g.append(a - b)
    if not g:
        return None
    m = mean(g)
    return MPA_BACK if m < 0 else next(v for lim, v in MPA_BANDS if m >= lim)


def brs(past):
    g = []
    for p in (past or [])[:5]:
        b, f = _f(p.get('pos_barrier')), _f(p.get('pos_finish'))
        if b is not None and f is not None:
            g.append(b - f)
    if not g:
        return None
    m = mean(g)
    return BRS_BACK if m < 0 else next(v for lim, v in BRS_BANDS if m >= lim)


# ---------------------------------------------------------------- weight (spec 3-2, no double count)
def weight_terms(h, field, special, front_ok):
    """WDA-B vs FLA-B: the '軽量＋先行' bonus is taken once (max of the two), per v4.0 spec 3-2."""
    loads = [_f(x.get('load')) for x in field if _f(x.get('load')) is not None]
    me = _f(h.get('load'))
    if me is None or len(loads) < 2:
        return 0.0, 0.0, 'UNKNOWN'
    top = sorted(loads, reverse=True)[:3]
    diff = mean(top) - me                         # lighter than the heavy top group
    if diff >= 30:
        wda = MID(8, 12)
    elif diff >= 20:
        wda = MID(5, 8)
    elif diff >= 10:
        wda = MID(2, 4)
    else:
        wda = 0.0
    if not special and wda:                       # v2.3 第81条: 規定戦以外は逆転主因にしない
        wda *= 0.5
    front_bonus_wda = MID(2, 4) if wda and front_ok else 0.0
    fla_ok = diff >= 10 and front_ok and h.get('barrier_stable') and h.get('body_stable')
    front_bonus_fla = MID(2, 4) if fla_ok else 0.0
    return wda, max(front_bonus_wda, front_bonus_fla), ('FLA' if fla_ok else 'WDA' if wda else 'NONE')


def bwl(h):
    """BWL-B / BAN-BWR: only outside the good-run range with >=2 worsening signals."""
    bw, d = _f(h.get('body_weight')), _f(h.get('body_delta'))
    rng = h.get('good_bw_range')                  # (lo, hi) from 1-3着 runs
    if bw is None or d is None:
        return 0.0, 'UNKNOWN'
    pct = _f(h.get('body_delta_pct'))
    if pct is not None and abs(pct) < 0.8:          # 4-16: ±0.8%未満は原則中立
        return 0.0, 'NEUTRAL_PCT'
    if not rng:
        return 0.0, 'HOLD'                        # レンジ未取得: 保留 (21-4)
    lo, hi = rng
    if lo - 10 <= bw <= hi + 10:
        return 0.0, 'IN_RANGE'
    bad = sum(1 for k in ('state_bad', 'comment_weak', 'consecutive_loss') if h.get(k))
    return (-3.0, 'OUT_BAD') if bad >= 2 else (0.0, 'OUT_UNCONFIRMED')


def adf(h, race):
    """4-15 ADF-B: 乾燥馬場が前提。8歳以上・690kg以上・想定ペースH・馬体重減・好位/先行負荷のうち3項目以上で TPI-4~8."""
    if moisture_band(race.get('moisture')) != 'DRY':
        return 0.0, 0
    c = sum([(_f(h.get('age')) or 0) >= 8, (_f(h.get('load')) or 0) >= 690, race.get('pace') == 'H',
             (_f(h.get('body_delta')) or 0) < 0, bool(h.get('front_type'))])
    return (-MID(4, 8), c) if c >= 3 else (0.0, c)


def dcr(h, idx, bta_ev):
    pts = [any(v is not None for v in idx.values()), bta_ev != 'UNCONFIRMED',
           bool(h.get('kintaro_past')), h.get('mpa') is not None, h.get('brs') is not None,
           bool(h.get('good_bw_range')), h.get('cci') is not None, h.get('body_weight') is not None,
           h.get('odds') is not None, h.get('moisture_known', True)]
    return round(100 * sum(1 for p in pts if p) / len(pts))


# ---------------------------------------------------------------- main
def evaluate(race):
    """race = {'moisture', 'special', 'young'(2歳), 'pace'('H'|'M'|'S'|None), 'horses':[...]}.
    Each horse: no, name, age, load, body_weight, body_delta, odds, pop, jockey_barrier(bool),
    cci ('VERY_STRONG'|'STRONG'|'NEUTRAL'|'CAUTION'|None), front_ok, promoted, kintaro_past=[...],
    sbo_past=[...], own_past=[...], good_bw_range, barrier_stable, body_stable.
    Returns a ledger dict (rows per horse + race-level marks / F3S / S3H / AKI / ASI)."""
    H = [h for h in race['horses'] if not h.get('scratched')]
    rows = []
    for h in H:
        idx, prov = base_indices(h, race.get('moisture'))
        b = bsi(idx)
        d, isv_lab = isv(idx)
        kp = h.get('kintaro_past') or []
        bta_adj, bta_ev, bta_mean = bta(kp)
        h = dict(h, mpa=mpa(kp), brs=brs(kp))
        wda, front_bonus, wsrc = weight_terms(h, H, race.get('special'), h.get('front_ok'))
        nj = len(h.get('jbr_hits') or ([1] if h.get('jockey_barrier') else []))
        jbr = MID(3, 6) if nj >= 2 else MID(2, 3) if nj == 1 else 0.0          # 4-2 軽度 / 複数該当
        adf_adj, adf_n = adf(h, race)
        bwl_adj, bwl_lab = bwl(h)
        cci = {'VERY_STRONG': 3.0, 'STRONG': 1.5, 'NEUTRAL': 0.0, 'CAUTION': -1.5}.get(h.get('cci'), 0.0)
        cpu = -1.5 if h.get('promoted') and not h.get('win_streak') else 0.0
        lis = (2.0 if d is not None and d <= 1 else 1.0 if d is not None and d <= 3 else 0.0)
        cw = COMP_W
        tpi = None if b is None else round(b + cw['bta'] * (bta_adj or 0) + cw['mpa'] * (h['mpa'] or 0)
                                           + cw['brs'] * (h['brs'] or 0) + cw['wda'] * wda + cw['front'] * front_bonus
                                           + cw['jbr'] * jbr + cw['adf'] * adf_adj + cw['bwl'] * bwl_adj + cw['cci'] * cci
                                           + cw['cpu'] * cpu, 2)
        rows.append({'no': h['no'], 'name': h.get('name'),
                     'pop': None if MARKET_FREE else h.get('pop'), 'odds': None if MARKET_FREE else h.get('odds'),
                     'idx': idx, 'idx_src': prov, 'bsi': b, 'isv': d, 'isv_label': isv_lab, 'lis': lis,
                     'bta': bta_adj, 'bta_evidence': bta_ev, 'barrier_mean_sec': bta_mean,
                     'mpa': h['mpa'], 'brs': h['brs'], 'wda': wda, 'front_bonus': front_bonus,
                     'weight_source': wsrc, 'jbr': jbr, 'adf': adf_adj, 'adf_hits': adf_n,
                     'bwl': bwl_adj, 'bwl_label': bwl_lab, 'cci': cci, 'cpu': cpu, 'tpi': tpi,
                     'dcr': dcr(h, idx, bta_ev), 'age': h.get('age'), 'load': h.get('load'),
                     # evidence only (not in TPI): 馬体重の増減率・好走体重レンジの出所・NAR過去走数
                     'body_delta_pct': h.get('body_delta_pct'), 'good_bw_src': h.get('good_bw_src'),
                     'nar_starts': h.get('nar_starts'), 'jbr_hits': h.get('jbr_hits'),
                     'jockey': h.get('jockey'), 'jockey_changed_from': h.get('jockey_changed_from'),
                     'body_weight': h.get('body_weight'),   # 直前見直しの変更台帳用
                     '_sbo_avg': _f((h.get('idx_sbo') or {}).get('avg')),
                     'front_type': h.get('front_type'), 'fades_after_barrier': h.get('fades_after_barrier'),
                     'promoted': h.get('promoted'), 'win_streak': h.get('win_streak'),
                     'bwl_signals': [k for k in ('state_bad', 'comment_weak', 'consecutive_loss') if h.get(k)],
                     'track_fit_grade': h.get('track_fit_grade'), 'tm_marks': h.get('tm_marks'),
                     'kintaro_picks': h.get('kintaro_picks'), 'demoted': h.get('demoted'), 'last_class': h.get('last_class'),
                     '_flags': {k: h.get(k) for k in ('front_ok', 'barrier_stable', 'body_stable', 'recovered',
                                                      'body_delta', 'cci_band')} | {'cci_band': h.get('cci')}})
    _rank(rows, race)
    return {'ruleset': RULESET, 'moisture_band': moisture_band(race.get('moisture')), 'rows': rows,
            **_race_level(rows, race), 'probability_status': 'NOT-PROBABILITY / NOT-EV'}


def _benter_rank(rows):
    import math
    ws = [r['win_score'] for r in rows]
    m = mean(ws)
    sd = math.sqrt(sum((x - m) ** 2 for x in ws) / len(ws)) or 1.0
    tot = sum(1.0 / r['odds'] for r in rows)
    u = {id(r): BENTER_CL['own'] * (r['win_score'] - m) / sd + BENTER_CL['mkt'] * math.log((1.0 / r['odds']) / tot) for r in rows}
    for i, r in enumerate(sorted(rows, key=lambda x: (-u[id(x)], x['win_rank']))):
        r['win_rank'] = i + 1


def _neutral(rows, key):
    vals = [r[key] for r in rows if r[key] is not None]
    return mean(vals) if vals else 0.0


def _rank(rows, race):
    nt = _neutral(rows, 'tpi')
    for r in rows:
        t = r['tpi'] if r['tpi'] is not None else nt            # unknown -> neutral, flagged
        if PICKS_W and r.get('kintaro_picks'):                 # shadow only (production 0)
            t += PICKS_W * r['kintaro_picks']
        if TRACKFIT_W:                                           # shadow only (production None)
            t += TRACKFIT_W.get(r.get('track_fit_grade'), 0.0)
        r['tpi_eff'] = t
        r['win_score'] = round(t + (r['brs'] or 0) * SCORE['win_brs'] + (r['bta'] or 0) * SCORE['win_bta']
                               - (SCORE['unconfirmed_pen'] if r['bta_evidence'] == 'UNCONFIRMED' else 0), 2)
        stab = SCORE['isv'][r['isv_label']]
        r['place_score'] = round(t + stab + r['lis'] + (SCORE['place_stable'] if r['bta_evidence'] == 'STABLE' else 0), 2)
        longshot = (r['pop'] or 0) >= SCORE['longshot_pop']
        r['hole_score'] = round(r['place_score'] + (SCORE['hole_longshot'] if longshot else 0) + r['lis'], 2)
    for key, name in (('win_score', 'win_rank'), ('place_score', 'place_rank'), ('hole_score', 'hole_rank')):
        for i, r in enumerate(sorted(rows, key=lambda x: -x[key])):
            r[name] = i + 1
    if MARKET_W and all(r['pop'] for r in rows):              # shadow: rank-average of model and market (人気)
        for name in ('win_rank', 'place_rank'):
            blend = sorted(rows, key=lambda x: (1 - MARKET_W) * x[name] + MARKET_W * x['pop'])
            for i, r in enumerate(blend):
                r[name] = i + 1
    if MARKET_W_CLOSE and all(r['pop'] for r in rows):        # shadow only (production 0): 混戦・三強のときだけ人気を混ぜる
        import intel
        if intel.race_structure(rows) in MARKET_CLOSE_STRUCTS:
            for name in ('win_rank', 'place_rank'):
                blend = sorted(rows, key=lambda x: (1 - MARKET_W_CLOSE) * x[name] + MARKET_W_CLOSE * x['pop'])
                for i, r in enumerate(blend):
                    r[name] = i + 1
    if BENTER_CL and rows and all(r.get('odds') for r in rows):   # shadow only (production None): 条件付きロジットの効用で勝ち順位
        _benter_rank(rows)
    if MARKET_W_PLACE and all(r['pop'] for r in rows):        # shadow only (production 0): 複勝順位だけに人気を混ぜる
        blend = sorted(rows, key=lambda x: (1 - MARKET_W_PLACE) * x['place_rank'] + MARKET_W_PLACE * x['pop'])
        for i, r in enumerate(blend):
            r['place_rank'] = i + 1
    if NEP_RULE:                                                # shadow only (production None)
        _nep_demote(rows)
    n = len(rows)
    split = _second_third(rows) if SECOND_EVAL else None          # shadow only (production None)
    for r in rows:
        # roles (spec 3-3). Hard EXCL only with explicit evidence flag, never from rank alone.
        r['role_w'] = ('STRONG' if r['win_rank'] <= 2 else 'CONDITIONAL' if r['win_rank'] <= 4
                       else 'RESIDUAL' if r['place_rank'] <= 3 else None)
        p2k = r['second_rank'] if split else r['place_rank']
        p3k = r['third_rank'] if split else r['place_rank']
        r['role_p2'] = 'BUY' if p2k <= 4 else 'MONITOR' if p2k <= 6 else None
        r['role_p3'] = 'BUY' if p3k <= min(6, n) else 'MONITOR' if r['hole_rank'] <= 6 else None
        # 強制降格 (5-2): 3項目以上で本命禁止
        r['no_honmei'] = r['adf_hits'] >= 3 or (r['bta_evidence'] == 'UNCONFIRMED' and race.get('young'))
    if split and SECOND_P3_SAME_COUNT:                              # shadow only (production False)
        _p3_same_count(rows)
    _rules(rows, race)


def nep_pop_bottom(rows, k):
    """人気の下から k 頭の馬番の集合（全頭の人気がそろい、頭数が k+3 以上のときだけ）。k 頭目の境目に同じ人気の馬が
    並ぶときは、その値の馬を含めない（馬番などで恣意的に切らない＝外す頭数が k より少なくなる）。"""
    if not k or not rows or len(rows) < k + 3 or not all(r.get('pop') for r in rows):
        return set()
    pops = sorted((r['pop'] for r in rows), reverse=True)
    cut = pops[k - 1]
    out = {r['no'] for r in rows if r['pop'] >= cut}
    return out if len(out) == k else {r['no'] for r in rows if r['pop'] > cut}


def nep_excluded(r, rule=None, bottom=None):
    """NEP（来ない馬の識別、影のみ）の除外の判定。コメントの否定（能力・状態の理由）、または人気の下から k 頭
    （pop_bottom。bottom＝nep_pop_bottom の集合を _nep_demote が渡す）。"""
    rule = rule if rule is not None else (NEP_RULE or {})
    if rule.get('pop_bottom') and bottom and r.get('no') in bottom:
        return True
    if rule.get('comment_neg'):
        if (r.get('cci') or 0) < 0 or 'comment_weak' in (r.get('bwl_signals') or []):
            return True
    return False


def _nep_demote(rows):
    """除外の馬を勝ち・複勝・穴の順位の最下位へ（それ以外の馬の並びは変えない）。"""
    bottom = nep_pop_bottom(rows, (NEP_RULE or {}).get('pop_bottom'))
    for r in rows:
        r['nep'] = nep_excluded(r, bottom=bottom)
    if not any(r['nep'] for r in rows):
        return
    for name in ('win_rank', 'place_rank', 'hole_rank'):
        for i, r in enumerate(sorted(rows, key=lambda x: (x['nep'], x[name]))):
            r[name] = i + 1


def _avg_rank(rows, val):
    """レース内の順位（1が最良、同値は平均順位）。val(r) は大きいほど良い値。"""
    order = sorted(rows, key=lambda r: -val(r))
    out, i = {}, 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and val(order[j + 1]) == val(order[i]):
            j += 1
        for t in range(i, j + 1):
            out[order[t]['no']] = (i + j) / 2 + 1
        i = j + 1
    return out


SECOND_SOURCES = {'place': lambda r: -r['place_rank'], 'pop': lambda r: -(r['pop'] or 99),
                  'picks': lambda r: r.get('kintaro_picks') or 0}


def _p3_same_count(rows):
    """SECOND_P3_SAME_COUNT（影のみ）: P3 の旗の頭数を本番（複勝順位6位以内 ∪ 穴順位6位以内）と同じにする。
    BUY（third_rank 6位以内）は残し、MONITOR を穴順位の上から本番の頭数に届くまで付け直す（BUY だけで超えるときは BUY のみ）。"""
    target = sum(1 for r in rows if r['place_rank'] <= 6 or r['hole_rank'] <= 6)
    buy = sum(1 for r in rows if r['role_p3'] == 'BUY')
    room = max(0, target - buy)
    for r in sorted(rows, key=lambda r: r['hole_rank']):
        if r['role_p3'] == 'BUY':
            continue
        r['role_p3'] = 'MONITOR' if room > 0 and r['hole_rank'] <= 6 else None
        room -= r['role_p3'] == 'MONITOR'


def _second_third(rows):
    """SECOND_EVAL（影のみ）: second_rank・third_rank を付ける。人気の欠けたレースは付けずに False（本番どおり）。"""
    if not all(r.get('pop') for r in rows):
        return False
    ranks = {k: _avg_rank(rows, f) for k, f in SECOND_SOURCES.items()}
    for name, key in (('second', 'second_rank'), ('third', 'third_rank')):
        w = SECOND_EVAL.get(name) or {'place': 1.0}
        sc = {r['no']: sum(wt * ranks[src][r['no']] for src, wt in w.items()) for r in rows}
        for i, r in enumerate(sorted(rows, key=lambda r: (sc[r['no']], r['place_rank']))):
            r[key] = i + 1
    return True


def _rules(rows, race):
    """攻略条項 5-1 強制昇格 / 5-2 強制降格 / 4-8 POF-B / 4-20 MOP-B / 4-19 PHV-B / 4-7 PCH-B (categorical effects only:
    本命禁止・最低▲・三連複2列目・評価フラグ; no new point values)."""
    n = len(rows)
    loads = [r['load'] for r in rows if r['load']]
    fwd = sum(1 for r in rows if r['_flags'].get('front_ok'))
    same_type = sum(1 for r in rows if r['front_type'])
    dry = moisture_band(race.get('moisture')) == 'DRY'
    bsi_sorted = sorted([r['bsi'] for r in rows if r['bsi'] is not None], reverse=True)
    # XDI-G (司令部 情報源台帳): 外部指数(水分ボンバー平均)上位3頭なのに内部で下位半分 -> 再点検フラグ（証拠のみ）
    sb = sorted([r for r in rows if r.get('_sbo_avg') is not None], key=lambda r: -r['_sbo_avg'])
    for i, r in enumerate(sb):
        r['sbo_rank'] = i + 1
    for r in rows:
        r['xdi'] = bool(r.get('sbo_rank') and r['sbo_rank'] <= 3 and r['win_rank'] > n / 2)
        r.pop('_sbo_avg', None)
    for r in rows:
        f = r['_flags']
        hits52 = sum([(r['age'] or 0) >= 8, (r['load'] or 0) >= 690, (f.get('body_delta') or 0) <= -15,
                      race.get('pace') == 'H', fwd >= n / 2, dry])
        r['force_down'] = hits52 >= 3
        b_rank = (bsi_sorted.index(r['bsi']) + 1) if r['bsi'] is not None else None
        r['mop'] = bool(r['odds'] and r['odds'] < 3.0 and b_rank and b_rank > 3)
        r['pof'] = bool((r['pop'] or 99) <= 3 and r['front_type'] and same_type >= 2
                        and (dry or (r['load'] or 0) >= max(loads or [0])))
        if r['force_down'] or r['mop'] or r['pof']:
            r['no_honmei'] = True
        light20 = bool(loads and r['load'] and max(loads) - r['load'] >= 20)
        up = [light20, bool(f.get('front_ok')), bool(f.get('recovered'))]          # 調教良化: 情報なし
        r['force_up'] = sum(up) == 3
        third = bsi_sorted[2] if len(bsi_sorted) >= 3 else (bsi_sorted[-1] if bsi_sorted else None)
        r['phv'] = bool((r['pop'] or 0) >= 7 and f.get('body_stable') and (f.get('front_ok') or (r['mpa'] or 0) > 0)
                        and f.get('cci_band') in ('STRONG', 'VERY_STRONG') and f.get('barrier_stable')
                        and r['bsi'] is not None and third is not None and r['bsi'] >= third - 5)
        r['pch'] = bool(race.get('pace') == 'H' and f.get('barrier_stable') and not r['front_type']
                        and not r['fades_after_barrier'])


def _race_level(rows, race):
    by_win = sorted(rows, key=lambda r: r['win_rank'])
    by_place = sorted(rows, key=lambda r: r['place_rank'])
    banned = sum(1 for r in rows if r['no_honmei'])
    if NO_HONMEI_IGNORE_ALL:                                      # 影の候補 HONMEI_NO_BAN だけ
        honmei = by_win[0]
    elif NO_HONMEI_MAJORITY_IGNORE and banned * 2 >= len(rows):   # 過半数が禁止なら禁止で◎を選ばない（P0 2026-12-05）
        honmei = by_win[0]
    else:
        honmei = next((r for r in by_win if not r['no_honmei']), by_win[0])
    marks = {honmei['no']: '◎'}
    for r in by_win:
        if r['no'] not in marks and len(marks) < 2:
            marks[r['no']] = '○'
    for r in by_place:
        if r['no'] not in marks and len([m for m in marks.values() if m == '▲']) < 1:
            marks[r['no']] = '▲'
    for r in rows:                                   # 5-1 強制昇格: 最低▲
        if r.get('force_up') and r['no'] not in marks:
            marks[r['no']] = '▲'
    f3s = [honmei['no']]
    for r in by_place:
        if r['no'] not in f3s and len(f3s) < 3:
            f3s.append(r['no'])
    s3h = [r['no'] for r in sorted(rows, key=lambda r: r['hole_rank'])
           if (r['pop'] or 0) >= 6 and r['no'] not in f3s][:3]
    for n_ in s3h:
        marks.setdefault(n_, '穴')
    for r in by_place:
        if r['no'] not in marks and r['role_p3'] == 'BUY':
            marks[r['no']] = '△'
    # AKI (13節): 加点要素の数から 0-100 の目安。確率ではない。
    t = sorted([r['tpi_eff'] for r in rows], reverse=True)
    close = 1 if len(t) >= 3 and t[0] - t[2] <= 4 else 0
    pops = sorted([r['odds'] for r in rows if r['odds']])
    split = 1 if len(pops) >= 2 and pops[0] >= 2.5 else 0
    unsure = sum(1 for r in rows if r['bta_evidence'] in ('UNCONFIRMED', 'PROVISIONAL')) >= len(rows) / 2
    old = sum(1 for r in rows if (r['age'] or 0) >= 8) >= 3
    big_w = sum(1 for r in rows if r['wda']) >= 2
    aki = min(100, 30 + 12 * close + 12 * split + 10 * unsure + 6 * old + 8 * big_w + (10 if race.get('young') else 0))
    # ASI (v2.3 第39条) for ◎: separation of place_score to the 4th horse, minus data gaps
    ps = sorted([r['place_score'] for r in rows], reverse=True)
    gap = (honmei['place_score'] - ps[3]) if len(ps) >= 4 else 10
    asi = max(0, min(100, round(55 + 4 * gap + (honmei['dcr'] - 70) * 0.3 - (10 if honmei['no_honmei'] else 0))))
    return {'marks': marks, 'f3s': f3s, 's3h': s3h, 'aki': aki, 'asi': asi, 'honmei': honmei['no']}
