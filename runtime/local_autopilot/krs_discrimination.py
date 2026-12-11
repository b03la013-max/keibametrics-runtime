"""KRS low-discrimination ledger (B5 監査・記録の基盤; Drive 精読 n47, 02_KRS-Engine 運用接続規程 v1.6 Rev.4
「LOW-DISCRIMINATION：neutral 中心入力で馬間 Support が近接」).

Evidence only. Reads the signed KRS run receipt (formal/<KEY>.krs_run_receipt.json, artifact.raw_output.summary[]
SSR-W per runner) and the Full29 coverage (formal/<KEY>.full29.json numeric_coverage) of each race, and records how
far the KRS top horse is from the second one and how much of the 29-index input was RULED-NEUTRAL. After settlement
(<KEY>.result.json order) the winner's SSR-W rank is added, so a reviewer can see whether races with a flat KRS
are the ones where the KRS top horse fails. SSR are uncalibrated occurrence rates (KRS warnings) and are used only
as a ranking / spread here, never as probabilities or EV.

Thresholds are fixed before any measurement (2026-12-03): LOW_DISCRIMINATION when SSR-W(top1) - SSR-W(top2) <
LOW_GAP; NEUTRAL_HEAVY when ruled_neutral / required >= NEUTRAL_HEAVY. Missing receipts stay missing (never 0).
No index, weight, KRS, Role, MEC, 60-point cap or ticket is changed; using the flag for anything is an Owner decision.

2026-12-12 (Drive 精読 ChatGPT 司令部20 12/11 P0-03, 船橋11R): the receipt is read from the DELIVERED revision
(checkpoint10.effective_dir, the same folder formal_eval uses) and horses in result.non_starters are dropped before
ranking (kept in 'excluded_non_starters'). Before this, the Rev1 receipt still ranked the scratched No.8 first, so
the winner showed KRS rank 2 here against rank 1 in formal_eval. Record only.
"""
from __future__ import annotations

import json
import math
import re
from pathlib import Path

PROFILE = 'KM-LOCAL-KRS-DISCRIMINATION-v1.0-20261203'
LOW_GAP = 0.05
NEUTRAL_HEAVY = 0.25
KEY_RE = re.compile(r'^[A-Z]{3}_\d{2}$')


def _j(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _ssr_w(receipt):
    """{horse_no: SSR-W} from a signed KRS run receipt (or {} when absent)."""
    if not isinstance(receipt, dict):
        return {}
    a = receipt.get('artifact', receipt)
    summ = ((a or {}).get('raw_output') or {}).get('summary') or []
    out = {}
    for x in summ:
        if isinstance(x, dict) and _num(x.get('SSR-W')) and x.get('horse_no') is not None:
            out[int(x['horse_no'])] = float(x['SSR-W'])
    return out


def _neutral_share(full29):
    if not isinstance(full29, dict):
        return None
    nc = full29.get('numeric_coverage') or (full29.get('artifact') or {}).get('numeric_coverage') or {}
    req, neu = nc.get('required_count'), nc.get('ruled_neutral_count')
    if not _num(req) or not _num(neu) or req <= 0:
        return None
    return round(neu / req, 4)


def race_measure(ssr, neutral_share=None, order=None, non_starters=None):
    """ssr: {no: SSR-W}. order: finishing order (horse numbers) or None before settlement.
    non_starters: horse numbers that did not start (result.non_starters); dropped before ranking."""
    ns = sorted({int(h) for h in (non_starters or []) if str(h).lstrip('-').isdigit()} & set(ssr))
    ssr = {h: v for h, v in ssr.items() if h not in ns}
    o = {'runners': len(ssr), 'excluded_non_starters': ns, 'top1': None, 'top2': None, 'gap': None, 'norm_entropy': None,
         'neutral_share': neutral_share, 'flags': [], 'winner': None, 'winner_ssr_rank': None, 'krs_top_won': None}
    if neutral_share is not None and neutral_share >= NEUTRAL_HEAVY:
        o['flags'].append('NEUTRAL_HEAVY')
    if len(ssr) < 2:
        o['status'] = 'UNMEASURED'
        return o
    ranked = sorted(ssr, key=lambda h: (-ssr[h], h))
    o['top1'], o['top2'] = ranked[0], ranked[1]
    o['gap'] = round(ssr[ranked[0]] - ssr[ranked[1]], 4)
    tot = sum(v for v in ssr.values() if v > 0)
    if tot > 0 and len(ssr) > 1:
        ps = [v / tot for v in ssr.values() if v > 0]
        o['norm_entropy'] = round(-sum(p * math.log(p) for p in ps) / math.log(len(ssr)), 4)
    if o['gap'] < LOW_GAP:
        o['flags'].append('LOW_DISCRIMINATION')
    o['status'] = 'MEASURED'
    if order:
        w = int(order[0])
        o['winner'] = w
        o['winner_ssr_rank'] = ranked.index(w) + 1 if w in ssr else None
        o['krs_top_won'] = (w == ranked[0])
    return o


def _median(xs):
    xs = sorted(xs)
    if not xs:
        return None
    m = len(xs) // 2
    return round(xs[m] if len(xs) % 2 else (xs[m - 1] + xs[m]) / 2, 4)


def _rate(rs):
    s = [r for r in rs if r['krs_top_won'] is not None]
    return {'settled': len(s), 'krs_top_won': sum(1 for r in s if r['krs_top_won']),
            'rate': round(sum(1 for r in s if r['krs_top_won']) / len(s), 4) if s else None}


def day(day_dir):
    dd = Path(day_dir)
    fd = dd / 'formal'
    races = []
    for f in sorted(fd.glob('*.krs_run_receipt.json')) if fd.is_dir() else []:
        key = f.name.split('.')[0]
        if not KEY_RE.match(key):
            continue
        res = _j(dd / f'{key}.result.json') or {}
        src, rev = f, 1
        try:
            from runtime.local_autopilot.checkpoint10 import effective_dir
            ed = Path(effective_dir(dd, key))
            if ed != fd and (ed / f'{key}.krs_run_receipt.json').exists():
                src, rev = ed / f'{key}.krs_run_receipt.json', 2
        except Exception:
            pass
        o = race_measure(_ssr_w(_j(src)), _neutral_share(_j(src.parent / f'{key}.full29.json')), res.get('order'),
                         res.get('non_starters'))
        o['race'], o['receipt_revision'] = key, rev
        races.append(o)
    m = [r for r in races if r['status'] == 'MEASURED']
    low = [r for r in m if 'LOW_DISCRIMINATION' in r['flags']]
    rest = [r for r in m if 'LOW_DISCRIMINATION' not in r['flags']]
    try:
        from runtime.local_autopilot.double_count import spearman
        pairs = [(r['neutral_share'], r['gap']) for r in m if r['neutral_share'] is not None]
        rho = spearman([a for a, _ in pairs], [b for _, b in pairs]) if pairs else None
    except Exception:
        rho = None
    summary = {'races_total': len(races), 'races_measured': len(m), 'low_discrimination': len(low),
               'low_rate': round(len(low) / len(m), 4) if m else None,
               'neutral_heavy': sum(1 for r in races if 'NEUTRAL_HEAVY' in r['flags']),
               'median_gap': _median([r['gap'] for r in m]),
               'median_neutral_share': _median([r['neutral_share'] for r in m if r['neutral_share'] is not None]),
               'rho_neutral_share_vs_gap': rho,
               'krs_top_won_low': _rate(low), 'krs_top_won_rest': _rate(rest)}
    return {'profile': PROFILE, 'day': dd.name, 'production_effect': 'NONE (evidence only)',
            'thresholds': {'low_gap': LOW_GAP, 'neutral_heavy': NEUTRAL_HEAVY},
            'notice': 'SSR は未較正の発生率。順位と差の比較にだけ使い、確率・EV にしない',
            'summary': summary, 'races': races}


def md(o):
    s = o['summary']
    f = lambda v: '—' if v is None else v
    L = [f"# {o['day']} KRS の識別力（上位2頭の SSR-W 差・中立入力の割合、証拠のみ）", '',
         f"- 対象 {s['races_total']}R（計測 {s['races_measured']}R）。上位2頭の差 {LOW_GAP} 未満を『識別力低』："
         f"{s['low_discrimination']}R（{f(s['low_rate'])}）。中立入力 {int(NEUTRAL_HEAVY * 100)}%以上：{s['neutral_heavy']}R。",
         f"- 差の中央値 {f(s['median_gap'])}、中立入力の割合の中央値 {f(s['median_neutral_share'])}、"
         f"中立の割合と差の順位相関 {f(s['rho_neutral_share_vs_gap'])}。",
         f"- KRS 1位の勝ち：識別力低 {s['krs_top_won_low']['krs_top_won']}/{s['krs_top_won_low']['settled']}、"
         f"それ以外 {s['krs_top_won_rest']['krs_top_won']}/{s['krs_top_won_rest']['settled']}（1日分は参考）。",
         '- SSR は未較正の発生率で、確率・EV には使わない。指数・KRS・Role・券面は変えない（使うかは Owner 判断）。', '',
         '| レース | 頭数 | KRS1位 | 2位 | 差 | 中立割合 | 勝ち馬のKRS順位 | 該当 |', '|---|---|---|---|---|---|---|---|']
    for r in o['races']:
        L.append(f"| {r['race']} | {r['runners']} | {f(r['top1'])} | {f(r['top2'])} | {f(r['gap'])} | "
                 f"{f(r['neutral_share'])} | {f(r['winner_ssr_rank'])} | {' '.join(r['flags']) or '—'}{(' 除外' + ','.join(map(str, r.get('excluded_non_starters')))) if r.get('excluded_non_starters') else ''} |")
    return '\n'.join(L) + '\n'


def write_daily(day_dir):
    o = day(day_dir)
    rv = Path(day_dir) / 'review'
    rv.mkdir(parents=True, exist_ok=True)
    (rv / 'krs_discrimination.json').write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
    (rv / 'krs_discrimination.md').write_text(md(o))
    return o
