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
thin/clean split above is unchanged. Starting to capture RT/CPU would change production F3S: that is an Owner
decision, not done here.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

PROFILE = 'KM-LOCAL-DATA-COVERAGE-v1.1-20261201'
PRIOR_MIN = 0.90
BLOOD_MIN = 0.50
BW_MIN = 0.80
KEY_RE = re.compile(r'^[A-Z]{3}_\d{2}$')


def _j(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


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
    edition = pred_doc.get('edition') or ''
    out['edition'] = edition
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

    flag_counts = {}
    for r in races:
        for fl in r['flags']:
            flag_counts[fl] = flag_counts.get(fl, 0) + 1
    return {'profile': PROFILE, 'day': dd.name, 'production_effect': 'NONE (evidence only)',
            'thresholds': {'prior_min': PRIOR_MIN, 'blood_min': BLOOD_MIN, 'bw_min_chokuzen': BW_MIN},
            'races_total': len(races), 'flag_counts': flag_counts,
            'keibabook': keibabook_summary(races),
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
