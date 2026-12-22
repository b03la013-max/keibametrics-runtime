"""JRA 転入初戦のクラス換算（P0-03 大井10R の根本原因への同予算候補、Owner 2026-12-01「今夜始める（推奨）」）.

確定した原因（2026-12-01、コードと 12/1 大井10R の凍結カードで確認）:
  正式 Full29 の着順・クラス入力は local_nar_evidence_candidate._class_score が近走欄の競走名から作る。楽天の近走欄は
  JRA の条件戦を「3歳上2勝ク」「4歳上1勝ク」と省略し、特別・ステークスは「松戸特別」「欅S」のように格付けを書かない。
  表は「2勝クラス」「1勝クラス」の完全表記しか読まないため、JRA の 1勝・2勝クラスと特別・S 戦はすべて
  CLASS_UNRESOLVED（52 = 地方 C3 と同じ）になり、未勝利・新馬は 54（C3 と C2 の間）になる。
  → JRA の上級条件での大敗は「C3 級で大敗」と読まれ、HPI-L（class_level・opponent_strength・recent_finish）、
    NCI（previous_class・recent_opponent_class・class_change_pressure・transfer_class）、DRS・URP・HCS が下がる。
    transfer_class は JRA 転入を 1.2 倍で扱うが、前走クラスが 52 なので C2 以上へは「昇級」として減点される。
    class_move（PAPER 側の JRA_TRANSFER_FIRST ラベル）は正式 29 指数に一切つながっていない。

この候補は、JRA の近走（venue が 'J' で始まる）だけについて、競走名から JRA の格（新馬・未勝利=0、1勝=1、2勝・特別=2、
3勝・S/賞/杯=3、OP・重賞=4）を読み、地方の同じ物差しへ換算した class_score（c0 + step×格）を与え、着順・着差の減点を
係数 f だけ中立（52）側へ縮める。既存の正式計算（shadow29.run_production → numerical_ranking → ext_connect）を
そのまま通し、凍結した Full29 に「換算あり − 換算なし」の差分だけを足して順位を作る（外部証拠 EXT は凍結値のまま）。
換算の係数は 11/13〜11/30 の正式レースだけで決め、事前登録に書く。本番の式・29指数の登録・60点上限・購入方針は変えない。
"""
from __future__ import annotations

import base64
import gzip
import json
import re
import unicodedata
from pathlib import Path

PROFILE = 'KM-LOCAL-JRA-TRANSFER-CLASS-CONVERSION-v1.0-20261201'
NEUTRAL = 52.0
INDEX_IDS = ['HPI-L', 'CFIg-L', 'RFIg-L', 'BVIg-L', 'JTI-L', 'CSI-L', 'BWI-L', 'DCR', 'NCI', 'TPI-L', 'EVI/CEV', 'CCI',
             'TRI', 'PRI', 'OPI-V', 'DRS', 'URP', 'HCS', 'ZAI-WIN', 'ZAI-PLACE', 'SRI-L', 'T3I-L', 'F3S-L', 'WCI',
             'W-AKI', 'P2-AKI', 'P3-AKI', 'ASI', 'RSI']


def _nfkc(s):
    return unicodedata.normalize('NFKC', str(s or ''))


def is_jra(start):
    return _nfkc((start or {}).get('venue')).startswith('J')


def jra_level(race_name):
    """JRA 競走名（楽天近走欄の省略形）→ 格 0..4。読めなければ None（既存の扱いのまま）。"""
    t = re.sub(r'\s+(内|外)?\d{3,4}[右左直]?(ダ|芝).*$', '', _nfkc(race_name)).strip()
    if not t:
        return None
    if re.search(r'G[1-3]|GI|Jpn|重賞|オープン|OP\b|\(L\)|^第\d+回', t):
        return 4
    if re.search(r'3勝|1600万', t):
        return 3
    if re.search(r'2勝|1000万', t):
        return 2
    if re.search(r'1勝|500万', t):
        return 1
    if re.search(r'新馬|未勝', t):
        return 0
    if re.search(r'(S|ステークス|賞|杯|カップ|C)(\s|\d|$)', t):
        return 3
    if '特別' in t:
        return 2
    return None


def converted_class(race_name, c0, step):
    lv = jra_level(race_name)
    return None if lv is None else max(0.0, min(100.0, c0 + step * lv))


def inject(rows, params):
    """Rakuten parse_card rows -> deep copy with the JRA starts' class_score / finish_score / margin converted."""
    c0, step, f = float(params['c0']), float(params['step']), float(params.get('f', 0)) / 100.0
    out = json.loads(json.dumps(rows, ensure_ascii=False))
    n = 0
    for r in out:
        for s in r.get('starts') or []:
            if not is_jra(s):
                continue
            cs = converted_class(s.get('race_name'), c0, step)
            if cs is None:
                continue
            s['class_score'], s['class_parse_state'] = cs, 'JRA_CLASS_CONVERTED'
            fin, fs = s.get('finish'), s.get('field_size')
            if f and fin is not None and fs and fs > 1:
                base = max(0.0, min(100.0, 100.0 * (fs - fin) / (fs - 1)))
                s['finish_score'] = NEUTRAL + (1 - f) * (base - NEUTRAL) if base < NEUTRAL else base
                if s.get('margin') is not None:
                    s['margin'] = float(s['margin']) * (1 - f)
            n += 1
    return out, n


def card_from_receipt(receipt):
    snap = next(s for s in receipt['artifact']['sources'] if s['source_id'] == 'RAKUTEN_RACE_CARD')
    html = gzip.decompress(base64.b64decode(snap['raw_gzip_b64'])).decode('utf-8', errors='replace')
    return html, snap['fetched_at'], receipt['artifact'].get('rakuten_card_header') or {}


def _table(sh):
    return {int(r['no']): r['indices'] for r in sh['runners']}


def corrected_full29(race, active, html, fetched_at, stored_full29, params, base_table=None, injector=None):
    """Stored (frozen) Full29 + (converted − unconverted) from the same Production materializer.
    injector (rows, params) -> (rows, n) defaults to the JRA conversion; nar_class passes its own (B9)."""
    from runtime.local_autopilot import shadow29
    B = base_table if base_table is not None else _table(shadow29.run_production(race, active, html, fetched_at))
    rows, n = (injector or inject)(active, params)
    if not n:
        return stored_full29, B, 0
    I = _table(shadow29.run_production(race, rows, html, fetched_at))
    out = []
    for x in stored_full29['runners']:
        no = int(x['no'])
        iv = dict(x['indices'])
        if no in B and no in I:
            for k in INDEX_IDS:
                a, b, s = B[no].get(k), I[no].get(k), iv.get(k)
                if isinstance(a, (int, float)) and isinstance(b, (int, float)) and isinstance(s, (int, float)):
                    iv[k] = round(max(0.0, min(100.0, s + (b - a))), 4)
        out.append(dict(x, indices=iv))
    return {'runners': out}, B, n


def race_for(queue_race, venue_formal, head):
    q = queue_race
    return {'venue_id': venue_formal, 'venue_name': q['venue_name'], 'race_no': q['race_no'], 'race_date': q['race_date'],
            'distance': head.get('distance'), 'surface': head.get('surface'), 'going': head.get('going'),
            'race_name': head.get('race_name'), 'post_current': q['post_current'], 'rid': q['rid']}


def ranking_for(formal_dir, key, queue_race, params):
    """-> (corrected ranking, n converted starts) from the frozen artifacts of one formal race (result-blind)."""
    from runtime.local_autopilot import kiep, rakuten
    from runtime.local_autopilot.formal_rakuten import FORMAL_VENUE
    d = Path(formal_dir)
    rec = json.loads((d / f'{key}.source_receipt.json').read_text())
    full29 = json.loads((d / f'{key}.full29.json').read_text())
    ecp = d / f'{key}.ext_connection.json'
    ext = (json.loads(ecp.read_text()).get('runners') or {}) if ecp.exists() else {}
    html, fetched, head = card_from_receipt(rec)
    active, _ = rakuten.parse_card(html)
    v = queue_race['venue_id']
    race = race_for(queue_race, FORMAL_VENUE.get(v, v), head)
    f2, _, n = corrected_full29(race, active, html, fetched, full29, params)
    return kiep.ranking(f2, ext), n


# ---------------------------------------------------------------- same-budget candidate GEN:JRACLS (formal_mix)
FAMILY = 'JRACLS'
CHAMPION_ADD = 3   # the candidate applies the delivered champion's ticket rule (G008 = GEN:WPLUS:add=3) to its ranking


def params_of(name):
    from runtime.local_autopilot import formal_mix
    fam, k = formal_mix.parse_gen(name)
    if fam != FAMILY:
        raise ValueError(name)
    return {'c0': k['c0'], 'step': k['step'], 'f': k.get('f', 0)}


def build(race_formal, receipt, active, html, fetched, full29, ext, utility, params, injector=None, profile=None):
    """Corrected ranking -> the same Static (widths 3/6/9) -> the same MEC -> the same 60-point cap (R54 rule).
    Returns {'ranking','roles','r54','converted_starts'}; the ticket rule on top (W + market heads) is applied by
    formal_mix exactly as for the champion."""
    from datetime import datetime, timezone
    from minimum_efficient_coverage import build_mec_plan, canonicalize_role_pair_third_closure
    from runtime.local_autopilot import kiep
    from runtime.local_autopilot import formal_rakuten as fr
    v = race_formal['venue_id']
    race = race_for(race_formal, v, receipt['artifact'].get('rakuten_card_header') or {})
    f2, _, n = corrected_full29(race, active, html, fetched, full29, params, injector=injector)
    rank = [str(x) for x in kiep.ranking(f2, ext)]
    policy = json.loads(fr.POLICY_PATH.read_text())
    req, _ = fr.build_static(race_formal, receipt, active, {'required_indices': INDEX_IDS}, policy,
                             datetime.now(timezone.utc), ranked_override=rank, consumer={'profile': profile or PROFILE})
    roles = req['static_prediction']['roles']
    req, _ = canonicalize_role_pair_third_closure(req)
    mec = build_mec_plan(req, utility, strict_head_closure=True, min_stake=100)
    cap = fr.cap_tickets(mec['tickets'], rank, 60)
    return {'profile': profile or PROFILE, 'params': params, 'ranking': rank, 'roles': roles, 'converted_starts': n,
            'r54': [[t['bet_type'], [int(x) for x in t['selection']]] for t in cap['tickets']]}


def ensure(formal_dir, key, queue_race, name):
    """Cached per race and parameter set: <formal_dir>/<key>.jracls.<c0>-<step>-<f>.json, from the frozen pre-race
    artifacts only (source receipt, Full29, EXT, KRS utility). None when an artifact is missing."""
    from runtime.local_autopilot import rakuten
    from runtime.local_autopilot.formal_rakuten import FORMAL_VENUE
    p = params_of(name)
    d = Path(formal_dir)
    out = d / f"{key}.jracls.{p['c0']}-{p['step']}-{p['f']}.json"
    if out.exists():
        try:
            return json.loads(out.read_text())
        except ValueError:
            pass
    try:
        rec = json.loads((d / f'{key}.source_receipt.json').read_text())
        full29 = json.loads((d / f'{key}.full29.json').read_text())
        util = json.loads((d / f'{key}.krs_prediction_utility.json').read_text())
        ecp = d / f'{key}.ext_connection.json'
        ext = (json.loads(ecp.read_text()).get('runners') or {}) if ecp.exists() else {}
        html, fetched, _ = card_from_receipt(rec)
        active, _ = rakuten.parse_card(html)
        q = dict(queue_race)
        fv = FORMAL_VENUE.get(q['venue_id'], q['venue_id'])
        rf = dict(q, venue_id=fv, formal_race_id=f"KM-LOCAL-{fv}-{q['race_date'].replace('-', '')}-R{int(q['race_no']):02d}-RKT")
        res = build(rf, rec, active, html, fetched, full29, ext, util, p)
    except Exception as exc:   # evidence only: a failure leaves the candidate on the champion's tickets for that race
        return {'error': f'{type(exc).__name__}:{str(exc)[:160]}'}
    try:
        out.write_text(json.dumps(res, ensure_ascii=False) + '\n')
    except OSError:
        pass
    return res
