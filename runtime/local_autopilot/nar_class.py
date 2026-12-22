"""地方の近走の格の読み取り補正（B9, Drive 精読 n366/n367, KMI_Astra63_HK018B を受けた当方の照合 2026-12-18）.

正式 Full29 は近走欄の競走名から格を読む（local_nar_evidence_candidate._class_score）。地方の近走で
  - A/B/C の級が書いてあるのに読めない名前（高知「A-3」「B-2 B B」、笠松「C級サバイバ」、名古屋「金シャチ最終 C」、
    「師走特別 A A一組」「AB混合」など）は 52（C3 と同じ値）になり、
  - 省略された「(S」と後ろの年齢がつながる名前（「鎌倉記念(S 2歳」）は S1〜S3 の重賞と読まれる。
11/13〜12/19 の凍結予想で地方の近走 54,564件のうち 2,018件・48件、該当馬がいるレース 344R（n366、data_coverage.class_read
で毎日記録）。

この候補は地方の近走（venue が J で始まらないもの）だけについて、data_coverage.class_read が LETTER_MISS / GRADE_MISREAD
と判定した名前の class_score を次の規則で置き換える（それ以外の入力・式・重み・登録は不変）:
  - 「A-3」「B-2」のように級の文字と数字が書いてあれば、その級（A1..A3, B1..B3, C1..C3 の既存の値）。数字が 4 以上
    （高知の A-4・B-4 など）はその文字の最下級（A3=80 / B3=70 / C3=52）。
  - 文字だけ（「A一組」「B級」「最終 C」）は、その文字の3級の平均（A=84, B=74, C=58）。複数の文字（「AB混合」）は平均。
  - GRADE_MISREAD は格の分からない重賞として最も低い重賞の値 92（S3 と同じ）。年齢を級と読んだ S1/S2 を直す。
係数は無い（既存の表の値だけを使う）ので、学習期間での当てはめはしない。
JRACLS（jra_transfer.py）と同じ作りで、凍結カードの shadow29.run_production を補正あり/なしで2回実行し、その差分だけを
凍結 Full29 に足して凍結 EXT と同じ ext_connect で順位を作り、build_static（幅3/6/9）→ build_mec_plan → cap_tickets(60)
→ 配信中の規則 G008（W＋人気3頭）を通す（同じ予算）。補正する近走の無いレースは配信中の規則そのもの。
本番の式・29指数の登録・60点上限・購入方針は変えない。採否は auto_promote の固定条件（100R・2場以上 ほか）だけが決める。

計測（2026-12-23、profiles/KM_LOCAL_NARCLS_MEASURE_20261223.json）：11/16〜12/22 の正式 1,295R のうち補正する近走があるのは
382R、順位が変わるのは114R。その114R で 3着内 AUC 0.7092→0.7067、勝ち馬1位 35→32 と改善しないため、auto_candidates には
登録していない（高知の悪化が最大）。場別の物差しを作るときは同じ作りで事前登録する。
"""
from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

PROFILE = 'KM-LOCAL-NAR-CLASS-READ-CORRECTION-v1.0-20261223'
FAMILY = 'NARCLS'
GRADE_UNKNOWN = 92.0
TABLE = {'A1': 88.0, 'A2': 84.0, 'A3': 80.0, 'B1': 78.0, 'B2': 74.0, 'B3': 70.0, 'C1': 64.0, 'C2': 58.0, 'C3': 52.0}
LETTER_MEAN = {L: sum(TABLE[f'{L}{i}'] for i in (1, 2, 3)) / 3 for L in 'ABC'}
DIGIT_RE = re.compile(r'(?<![A-Z])([ABC])\s*-\s*([1-9])')
LETTERS_RE = re.compile(r'(?<![A-Z])([ABC]{1,3})(?=級|-|混合|\s|$|[一二三四五六七八九十])')


def _nfkc(s):
    return unicodedata.normalize('NFKC', str(s or '')).strip()


def fixed_class(race_name):
    """-> (class_score, label) for a misread NAR race name, or (None, label) when the formal reading is kept."""
    from runtime.local_autopilot.data_coverage import class_read
    t = _nfkc(race_name)
    lab = class_read(t)
    if lab == 'GRADE_MISREAD':
        return GRADE_UNKNOWN, lab
    if lab != 'LETTER_MISS':
        return None, lab
    m = DIGIT_RE.search(t)
    if m:
        L, d = m.group(1), int(m.group(2))
        return TABLE[f'{L}{min(d, 3)}'], lab
    letters = sorted({L for tok in LETTERS_RE.findall(t) for L in tok})
    if not letters:
        return None, lab
    return round(sum(LETTER_MEAN[L] for L in letters) / len(letters), 4), lab


def inject(rows, params=None):
    """Rakuten parse_card rows -> deep copy with the misread NAR starts' class_score replaced; (rows, n)."""
    from runtime.local_autopilot.jra_transfer import is_jra
    out = json.loads(json.dumps(rows, ensure_ascii=False))
    n = 0
    for r in out:
        for s in r.get('starts') or []:
            if is_jra(s):
                continue
            cs, _ = fixed_class(s.get('race_name'))
            if cs is None:
                continue
            s['class_score'], s['class_parse_state'] = cs, 'NAR_CLASS_READ_CORRECTED'
            n += 1
    return out, n


def params_of(name):
    from runtime.local_autopilot import formal_mix
    fam, k = formal_mix.parse_gen(name)
    if fam != FAMILY:
        raise ValueError(name)
    return {'v': int(k.get('v', 0))}


def build(race_formal, receipt, active, html, fetched, full29, ext, utility, params):
    from runtime.local_autopilot import jra_transfer as jt
    return jt.build(race_formal, receipt, active, html, fetched, full29, ext, utility, params, injector=inject,
                    profile=PROFILE)


def ensure(formal_dir, key, queue_race, name):
    """Cached per race: <formal_dir>/<key>.narcls.v<v>.json, from the frozen pre-race artifacts only (source receipt,
    Full29, EXT, KRS utility). {'error': ...} when an artifact is missing (the candidate then keeps G008's tickets)."""
    from runtime.local_autopilot import jra_transfer as jt, rakuten
    from runtime.local_autopilot.formal_rakuten import FORMAL_VENUE
    p = params_of(name)
    d = Path(formal_dir)
    out = d / f"{key}.narcls.v{p['v']}.json"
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
        html, fetched, _ = jt.card_from_receipt(rec)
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


def ranking_for(formal_dir, key, queue_race):
    """-> (corrected ranking, uncorrected ranking, n corrected starts) from the frozen artifacts (result-blind)."""
    from runtime.local_autopilot import jra_transfer as jt, kiep, rakuten, shadow29
    from runtime.local_autopilot.formal_rakuten import FORMAL_VENUE
    d = Path(formal_dir)
    rec = json.loads((d / f'{key}.source_receipt.json').read_text())
    full29 = json.loads((d / f'{key}.full29.json').read_text())
    ecp = d / f'{key}.ext_connection.json'
    ext = (json.loads(ecp.read_text()).get('runners') or {}) if ecp.exists() else {}
    html, fetched, head = jt.card_from_receipt(rec)
    active, _ = rakuten.parse_card(html)
    v = queue_race['venue_id']
    race = jt.race_for(queue_race, FORMAL_VENUE.get(v, v), head)
    _, n0 = inject(active)
    if not n0:
        rk = kiep.ranking(full29, ext)
        return rk, rk, 0
    f2, _, n = jt.corrected_full29(race, active, html, fetched, full29, {}, injector=inject)
    return kiep.ranking(f2, ext), kiep.ranking(full29, ext), n
