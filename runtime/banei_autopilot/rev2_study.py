"""直前見直し（Rev2）で良くなる条件・悪くなる条件（開催の無い日の作業 (m)、2026-12-15）。

Rev2 が券面を変えたレースごとに、変えた理由と Rev1・Rev2 の払戻の差を並べ、条件ごとに集計する（記録のみ・結果既知の研究）。
券面・指数・点数・Rev2 の判定（run.check10）には影響しない。Rev2 そのものを止める・変えるのは registry の自動昇格だけ。

材料（公開の記録だけ。会員向けの生の値は使わない）：
  output_ban/<日>/R<k>.json（Rev1）・R<k>.rev2.json（Rev2）・review/R<k>.review.json（rev_audit：Rev1/Rev2 の投資と払戻）
  R<k>.shadow.json の production_version（2026-12-13〜。無い日は None）

変えた理由（reasons、重複あり）：
  HONMEI    … ◎の入れ替わり
  W         … 勝ち候補 W の集合の変化
  P2 / P3   … 2着・3着候補の集合の変化
  SHAPE     … 券面の型（STANDARD／SELECT／UPSET-GUARD／LOW-CONFIDENCE 等）の変化
  RUNNER    … 出走馬の変化（取消）
  JOCKEY    … 騎手の変化
  ODDS_ONLY … 上のどれも無く券だけが変わった（並びの小さな入れ替わり）
オッズの動き：◎（Rev1）の単勝オッズの対数比（負＝売れた）、1〜3番人気（Rev1）の最大の |対数比|。
"""
import json
import math
from collections import defaultdict
from pathlib import Path

ODDS_MOVE_BANDS = ((0.25, 'SMALL'), (0.5, 'MID'), (float('inf'), 'LARGE'))   # 1〜3番人気の最大 |log 比|
MKT50_SINCE = '2026-12-13'    # MKT50 の本番（12/12 夜の自動昇格）で凍結した最初の開催日。これより前は「見直しの効果が出ない設定だった期間」
# 期間は本番の版（shadow.json の production_version・production_config_sha）で分ける（ChatGPT 司令部3 2026-12-16 P1：
# 日付で分けると、MKT30 への昇格や PREV への戻しの後も「12/13 以降＝MKT50」と数えてしまう）。順に、予想に凍結した
# evaluation.ruleset_version（券を作った版）→ shadow.json の production_version → 日付。版の記録が無い日だけ日付で補い、
# 12/13 より前は最初の昇格の前なので BASE（period_source=INFERRED_DATE）、12/13 以降で版が無いものは UNKNOWN（推測しない）。


def production_id(version):
    """'KM-BAN-v4.0-static-r1+MKT50@20261212' → 'MKT50'。'+' が無ければ 'BASE'。"""
    if not version:
        return None
    tail = version.rsplit('+', 1)
    return tail[1].split('@', 1)[0] if len(tail) == 2 else 'BASE'


def period_of(day, production_version):
    pid = production_id(production_version)
    if pid:
        return pid, 'PRODUCTION_VERSION'
    return ('BASE', 'INFERRED_DATE') if day < MKT50_SINCE else ('UNKNOWN', 'MISSING')


def _tickets(t):
    return ({('T',) + tuple(sorted(x)) for x in t.get('trio') or []}
            | {('E',) + tuple(x) for x in t.get('exact') or []}
            | {('X',) + tuple(x) for x in t.get('exacta') or []})


def _rows(rec):
    return {x['no']: x for x in rec['evaluation']['rows']}


def _role(rows, key):
    return {n for n, x in rows.items() if x.get(key)}


def _lr(a, b):
    try:
        return math.log(float(b) / float(a)) if a and b and float(a) > 0 and float(b) > 0 else None
    except (TypeError, ValueError):
        return None


def odds_band(v):
    if v is None:
        return 'UNKNOWN'
    for hi, name in ODDS_MOVE_BANDS:
        if v < hi:
            return name
    return 'LARGE'


def compare(r1, r2):
    """Rev1 と Rev2 の公開の記録から、券面の差と変えた理由・オッズの動きを出す（結果は使わない）。"""
    a, b = _rows(r1), _rows(r2)
    t1, t2 = r1['tickets'], r2['tickets']
    A, B = _tickets(t1), _tickets(t2)
    h1, h2 = r1['evaluation'].get('honmei'), r2['evaluation'].get('honmei')
    reasons = []
    if h1 != h2:
        reasons.append('HONMEI')
    for key, name in (('role_w', 'W'), ('role_p2', 'P2'), ('role_p3', 'P3')):
        if _role(a, key) != _role(b, key):
            reasons.append(name)
    if t1.get('shape') != t2.get('shape'):
        reasons.append('SHAPE')
    if set(a) != set(b):
        reasons.append('RUNNER')
    if any(n in b and a[n].get('jockey') != b[n].get('jockey') for n in a):
        reasons.append('JOCKEY')
    if A != B and not reasons:
        reasons.append('ODDS_ONLY')
    top = [n for n, x in a.items() if (x.get('pop') or 99) <= 3]
    moves = [abs(m) for m in (_lr(a[n].get('odds'), (b.get(n) or {}).get('odds')) for n in top) if m is not None]
    hmove = _lr((a.get(h1) or {}).get('odds'), (b.get(h1) or {}).get('odds')) if h1 is not None else None
    top_move = max(moves) if moves else None
    return {'changed_tickets': len(A ^ B), 'reasons': reasons, 'honmei': [h1, h2],
            'shape': [t1.get('shape'), t2.get('shape')],
            'aki': [r1['evaluation'].get('aki'), r2['evaluation'].get('aki')],
            'honmei_odds_logratio': None if hmove is None else round(hmove, 3),
            'top3_max_abs_logratio': None if top_move is None else round(top_move, 3),
            'odds_band': odds_band(top_move)}


def race_row(day, key, r1, r2, review, production_version=None, production_config_sha=None):
    c = compare(r1, r2)
    ra = (review or {}).get('rev_audit') or {}
    cond = (review or {}).get('condition') or {}
    r1ret, r2ret = ra.get('rev1_return'), ra.get('rev2_return')
    diff = None if r1ret is None or r2ret is None else (r2ret - r1ret) - ((ra.get('rev2_stake') or 0) - (ra.get('rev1_stake') or 0))
    c.update(day=day, key=key, rev1_return=r1ret, rev2_return=r2ret, net_diff=diff,
             outcome=None if diff is None else ('BETTER' if diff > 0 else 'WORSE' if diff < 0 else 'SAME'),
             structure=(review or {}).get('structure'), age=cond.get('age'), klass=cond.get('class'),
             production_version=production_version, production_config_sha=production_config_sha)
    rv = (r2.get('evaluation') or {}).get('ruleset_version') or (r1.get('evaluation') or {}).get('ruleset_version')
    c['ruleset_version'] = rv
    if rv:                                        # 予想そのものに凍結した本番の版（券を作った版）を最優先
        c['period'], c['period_source'] = production_id(rv), 'RULESET_VERSION'
    else:
        c['period'], c['period_source'] = period_of(day, production_version)
    return c


def collect(root):
    """output_ban の全開催日から Rev2 のあるレースを集める。"""
    root = Path(root)
    out = []
    for f2 in sorted(root.glob('20??-??-??/R*.rev2.json')):
        day, key = f2.parent.name, f2.name[1:3]
        f1, fr = f2.parent / f'R{key}.json', f2.parent / 'review' / f'R{key}.review.json'
        if not f1.exists() or not fr.exists():
            continue
        try:
            r1, r2, rv = (json.loads(p.read_text()) for p in (f1, f2, fr))
        except (OSError, ValueError):
            continue
        pv = ps = None
        try:
            sh = json.loads((f2.parent / f'R{key}.rev2.shadow.json').read_text())
            pv, ps = sh.get('production_version'), sh.get('production_config_sha')
        except (OSError, ValueError):
            pass
        out.append(race_row(day, key, r1, r2, rv, pv, ps))
    return out


def _cell():
    return {'R': 0, 'BETTER': 0, 'WORSE': 0, 'SAME': 0, 'net_diff': 0, 'rev1': 0, 'rev2': 0}


def summarize(rows, period=None):
    """条件ごとの集計：券面が変わったレースだけ（払戻の記録が無いレースは数えない）。"""
    rows = [r for r in rows if r['changed_tickets'] and r['net_diff'] is not None and (period is None or r['period'] == period)]
    groups = defaultdict(_cell)

    def add(g, r):
        c = groups[g]
        c['R'] += 1
        c[r['outcome']] += 1
        c['net_diff'] += r['net_diff']
        c['rev1'] += r['rev1_return'] or 0
        c['rev2'] += r['rev2_return'] or 0

    for r in rows:
        add('ALL', r)
        add('HONMEI_CHANGED' if 'HONMEI' in r['reasons'] else 'HONMEI_SAME', r)
        add(f"SHAPE_{'CHANGED' if 'SHAPE' in r['reasons'] else 'SAME'}", r)
        add(f"ODDS_{r['odds_band']}", r)
        add(f"STRUCT_{r['structure']}", r)
        add('AGE_2' if r['age'] == '2歳' else 'AGE_OTHER', r)
        if 'HONMEI' not in r['reasons'] and 'SHAPE' in r['reasons']:
            add('HONMEI_SAME_SHAPE_CHANGED', r)
    return dict(groups)


def keep_rev1_unless(rows, reason='HONMEI', period=None):
    """条件で Rev2 の変え方を絞る案の参考値（結果既知・前向きに数えない）：reason が無いレースは Rev1 の券を残す。
    戻り値：Rev1 のみ・Rev2（今）・案 の払戻の合計（変えたレースの投資はほぼ同じなので払戻で並べる）。"""
    rows = [r for r in rows if r['rev1_return'] is not None and (period is None or r['period'] == period)]
    rev1 = sum(r['rev1_return'] for r in rows)
    rev2 = sum(r['rev2_return'] for r in rows)
    plan = sum(r['rev2_return'] if reason in r['reasons'] else r['rev1_return'] for r in rows)
    differ = sum(1 for r in rows if (reason in r['reasons']) is False and r['rev1_return'] != r['rev2_return'])
    return {'R': len(rows), 'rev1': rev1, 'rev2': rev2, 'plan': plan, 'races_where_plan_differs_from_rev2': differ}


# 司令部3 2026-12-16 P1-1：成功・悪化の対照として固定して残すレース（Rev2 の変え方を研究するとき毎回この2Rの結果を並べる）
CONTROLS = {('2026-12-14', '05'): 'SUCCESS：◎の入れ替わり（W・P2・P3・券の型も変化）で的中、純収支 +12,900円',
            ('2026-12-14', '11'): 'WORSE：◎は同じまま AKI 30→42・券の型 SELECT→STANDARD で Rev1 の三連複 3,570円を失った',
            # 12/19（司令部 12/19 指令：Rev2 の採否条件 3・4・6・8・9R）
            ('2026-12-19', '03'): 'WORSE：Rev1 の正順（PFS 138.6%）が Rev2 で消え 26.8%',
            ('2026-12-19', '04'): 'WORSE：Rev1 の三連複 4,850円が Rev2 で0円',
            ('2026-12-19', '06'): 'SUCCESS：Rev2 で三連複・三連単とも的中 8,060円（Rev1 は0円）',
            ('2026-12-19', '08'): 'SUCCESS：Rev2 で三連複 1,930円（正しい三連単 4-3-9 は圧縮で削除）',
            ('2026-12-19', '09'): 'SUCCESS：Rev2 で三連複 7,230円（Rev1 は0円）',
            # 1/2（司令部 1/2 指令：Rev2 の採否条件 2・4R）
            ('2027-01-02', '02'): 'WORSE：9番の本命禁止（MOP）がオッズの変化で外れて◎が4→9番、Rev1 の三連複 1,130円が消えた',
            ('2027-01-02', '04'): 'SUCCESS：◎は同じまま Rev2 で三連複 2,790円（Rev1 は0円）'}


def controls_md(rows):
    lines = ['| 対照 | 日 | R | 変えた理由 | AKI Rev1→Rev2 | ◎のオッズ対数比 | 純収支の差 |', '|---|---|---|---|---|---|---|']
    for r in rows:
        why = CONTROLS.get((r['day'], r['key']))
        if why:
            lines.append(f"| {why} | {r['day']} | {r['key']} | {','.join(r['reasons'])} | {r['aki'][0]}→{r['aki'][1]} | "
                         f"{r['honmei_odds_logratio']} | {r['net_diff']:+,} |")
    return '\n'.join(lines)


def periods(rows):
    """現れた順の期間（本番の版）。"""
    out = []
    for r in rows:
        if r['period'] not in out:
            out.append(r['period'])
    return out


def summary_md(rows):
    lines = ['| 期間（本番の版） | 条件 | R | 良 | 悪 | 同 | Rev1→Rev2 払戻 | 純収支の差 |', '|---|---|---|---|---|---|---|---|']
    for period in periods(rows):
        for g, c in sorted(summarize(rows, period).items()):
            lines.append(f"| {period} | {g} | {c['R']} | {c['BETTER']} | {c['WORSE']} | {c['SAME']} | "
                         f"{c['rev1']:,}→{c['rev2']:,} | {c['net_diff']:+,} |")
    return '\n'.join(lines)


if __name__ == '__main__':
    import sys
    rs = collect(sys.argv[1] if len(sys.argv) > 1 else 'output_ban')
    print(summary_md(rs))
    print(controls_md(rs))
    for p in periods(rs):
        print(p, keep_rev1_unless(rs, 'HONMEI', p))
