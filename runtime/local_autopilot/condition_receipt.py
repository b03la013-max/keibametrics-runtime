"""B5 n17 (Drive 精読, due 2026-12-05): Condition Satisfaction Receipt (evidence only).

大井競馬攻略条項 v2.3-OHI 第320条：厩舎コメント等で事前に示された条件（「良馬場なら」「距離短縮で」「外枠歓迎」など）が
当日成立したら Role 再監査の Trigger とする。runtime には条件句の取り出しも当日の成立判定も無かった。

ここでは競馬ブック「厩舎の話」（Owner セッションで取得した pages、本文は private のみ）から、条件句を **コードだけ** に
変換して公開 bands（external/keibabook_bands.json の horses[no]['cond']）に載せ（keibabook_local_ingest.page_bands）、
予想時に当日条件（馬場・距離・馬番位置）と突き合わせて MET / NOT_MET / UNKNOWN を記録する。条件が成立し、
かつその馬が凍結時の W/P2/P3 に入っていなければ reaudit_trigger=True（記録だけ。役割は変えない）。

コード（2026-12-03 計測前に固定。条件句・肯定語・否定語の辞書はこのファイルの定数がすべて）：
  GOING_DRY   良馬場・乾いた馬場を望む（または渋った馬場が苦手）   成立：当日の馬場が「良」
  GOING_WET   渋った馬場・脚抜きのいい馬場・重/不良を望む（または良馬場が苦手） 成立：稍重・重・不良
  FRAME_OUTER 外枠・外め・砂を被らない位置を望む                   成立：馬番 > 頭数/2
  FRAME_INNER 内枠・最内・１〜２枠を望む                           成立：馬番 <= 頭数/2
  DIST_SHORT  距離短縮を望む／プラスとする                          成立：今回距離 < 前走距離
  DIST_LONG   距離延長を望む／プラスとする                          成立：今回距離 > 前走距離
  DIST_BACK   距離戻り（適距離へ戻る）                              成立：今回距離 != 前走距離 かつ 2〜5走前に同距離
各コードに conditional（文に「なら・れば・たら」がある＝条件の形）を付ける。否定語（苦手・心配・気になる・課題・
捌き・嫌）のある文の枠コードは付けない（「１枠に入ったのでその捌きだけ」は条件ではなく懸念）。

Nothing here is read by the indices, KRS, Role, MEC, the 60-point cap, tickets, settlement or auto_promote.
Rollback: delete this file, its run.py hooks, the 'cond' lines in keibabook_local_ingest.page_bands and
tests/test_local_b5_condition_receipt.py.
"""
from __future__ import annotations

import json
import re
from datetime import date, timedelta
from pathlib import Path

PROFILE = 'KM-LOCAL-CONDITION-RECEIPT-OHI320-v1.0-20261203'
KEY_RE = re.compile(r'^[A-Z]{3}_\d{2}$')
CODES = ('GOING_DRY', 'GOING_WET', 'FRAME_OUTER', 'FRAME_INNER', 'DIST_SHORT', 'DIST_LONG', 'DIST_BACK')
COND_WORDS = re.compile(r'なら|れば|たら')
NEG = re.compile(r'苦手|心配|気になる|課題|捌き|嫌|ダメ|だめ|良くない|よくない|向かない|不安')
POS = re.compile(r'歓迎|好材料|プラス|いい|良い|良さ|合う|向く|理想|なら|れば|たら|当たって|引け|好枠|問題ない')
PAT = {
    'GOING_DRY': re.compile(r'良馬場|乾いた馬場|パサパサ|パサついた'),
    'GOING_WET': re.compile(r'渋[っれるいかけ]|脚抜き|重馬場|不良馬場|湿った馬場|水の浮いた|稍重'),
    'FRAME_OUTER': re.compile(r'外枠|外め枠|外目枠|外めの枠|外目の枠|外めが当た|砂を(?:被|かぶ)(?:ら|る)'),
    'FRAME_INNER': re.compile(r'内枠|内め枠|内目枠|最内枠|[１1２2]枠(?:を|が|は|も|で|なら|に)'),
    'DIST_SHORT': re.compile(r'距離短縮|距離が短くな|距離を短く|距離を詰め|距離が詰ま'),
    'DIST_LONG': re.compile(r'距離延長|距離を延ば|距離を伸ば|距離が延び|距離が伸び'),
    'DIST_BACK': re.compile(r'距離戻り|距離が戻|適距離に戻|距離に戻'),
}
WET_GOING = ('稍重', '重', '不良')


def codes(text):
    """Keibabook 厩舎の話 text -> sorted list of 'CODE' or 'CODE?' (? = conditional form). No text is returned."""
    out = {}
    t = str(text or '').strip()
    t = t[1:] if t[:1] in '◎○▲△☆注' else t
    head = ''
    m = re.match(r'^\s*[（(]([^）)]*)[）)]', t)
    if m:   # 見出し（距離短縮）= the stable's own summary: a matching heading counts as positive
        head, t = m.group(1), t[m.end():]
    t = re.sub(r'^\s*【[^】]*】', '', t)
    sents = [(s, False) for s in re.split(r'[。！!？?]', t)] + ([(head, True)] if head else [])
    for sent, is_head in sents:
        if not sent.strip():
            continue
        neg, cond = bool(NEG.search(sent)), bool(COND_WORDS.search(sent))
        pos = (is_head and not re.search(r'(…|\.\.\.|・・)\s*$', sent)) or bool(POS.search(sent))
        fo, fi = PAT['FRAME_OUTER'].search(sent), PAT['FRAME_INNER'].search(sent)
        skip = None
        if fo and fi:   # 「内枠では難しいので、外枠替わりは好材料」: the later frame word is the wanted one
            skip = 'FRAME_INNER' if fo.start() > fi.start() else 'FRAME_OUTER'
        for c, p in PAT.items():
            if c == skip or not p.search(sent):
                continue
            code = c
            if c.startswith('GOING'):   # 「渋った馬場は苦手」= wants the other going (NEG right after the going word)
                mm = p.search(sent)
                if NEG.search(sent[mm.end():mm.end() + 8]):
                    code = 'GOING_DRY' if c == 'GOING_WET' else 'GOING_WET'
                elif not pos:
                    continue
            elif c == 'FRAME_OUTER' and '砂を' in p.search(sent).group(0):
                code = c                        # 砂を被ると嫌がる → outer wanted (NEG word is about the sand)
            elif neg or not pos:
                continue
            out[code] = out.get(code, False) or cond
    return sorted(f'{c}?' if v else c for c, v in out.items())


def _int(v):
    s = str(v if v is not None else '').strip()
    return int(s) if s.isdigit() else None


def judge(code, going, distance, no, field, prior_dists):
    if code == 'GOING_DRY':
        return None if not going else going == '良'
    if code == 'GOING_WET':
        return None if not going else going in WET_GOING
    if code in ('FRAME_OUTER', 'FRAME_INNER'):
        if not no or not field:
            return None
        return no > field / 2 if code == 'FRAME_OUTER' else no <= field / 2
    last = prior_dists[0] if prior_dists else None
    if not distance or not last:
        return None
    if code == 'DIST_SHORT':
        return distance < last
    if code == 'DIST_LONG':
        return distance > last
    if code == 'DIST_BACK':
        return distance != last and distance in prior_dists[1:5]
    return None


def race_receipt(race, runners, kb_evidence, roles=None):
    """At prediction time: kb_evidence = keibabook_aux evidence_only {no: {..., 'cond': [...]}}."""
    if not kb_evidence:
        return {'profile': PROFILE, 'status': 'NOT_PROVIDED'}
    have = {int(k): v.get('cond') for k, v in kb_evidence.items() if isinstance(v, dict) and 'cond' in v}
    if not have:
        return {'profile': PROFILE, 'status': 'NO_COND_CODES'}
    field = len(runners)
    role_set = {x for x in (roles or []) if x is not None}
    horses = {}
    for x in runners:
        no = x['horse_no']
        cs = have.get(no) or []
        if not cs:
            continue
        dists = [_int(s.get('distance')) for s in (x.get('starts') or [])[:5]]
        dists = [d for d in dists if d]
        items = []
        for c in cs:
            base = c.rstrip('?')
            if base not in CODES:
                continue
            ok = judge(base, race.get('going'), _int(race.get('distance')), no, field, dists)
            items.append({'code': base, 'conditional': c.endswith('?'),
                          'status': 'UNKNOWN' if ok is None else 'MET' if ok else 'NOT_MET'})
        if items:
            met = any(i['status'] == 'MET' for i in items)
            horses[str(no)] = {'items': items, 'any_met': met,
                               'reaudit_trigger': bool(met and role_set and no not in role_set)}
    return {'profile': PROFILE, 'status': 'OK', 'going': race.get('going'), 'distance': race.get('distance'),
            'field': field, 'horses': horses, 'reaudit_triggers': sorted(int(k) for k, v in horses.items() if v['reaudit_trigger']),
            'production_effect': 'NONE (evidence only)'}


def _j(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def day(day_dir, backfill_root=None):
    dd = Path(day_dir)
    bdir = (Path(backfill_root) if backfill_root else dd.parent / 'backfill' / 'results') / dd.name
    rows, races, not_provided = [], 0, 0
    for f in sorted(dd.glob('*.json')):
        key = f.name[:-5]
        if not KEY_RE.match(key):
            continue
        pred = (_j(f) or {}).get('prediction') or {}
        rc = pred.get('condition_receipt') or {}
        if rc.get('status') != 'OK':
            not_provided += 1
            continue
        races += 1
        res = _j(dd / f'{key}.result.json') or {}
        bf = _j(bdir / f'{key}.json') or {}
        order = res.get('order') or (bf.get('result') or {}).get('order') or []
        top3 = {_int(n) for n in order[:3]}
        roles = {x.get('no') for x in (pred.get('ranking') or [])[:3]}
        for no, h in (rc.get('horses') or {}).items():
            for it in h['items']:
                rows.append({'race': key, 'no': int(no), 'code': it['code'], 'conditional': it['conditional'],
                             'status': it['status'], 'role': int(no) in roles,
                             'in3': (int(no) in top3) if order else None})
    return dict({'profile': PROFILE, 'day': dd.name, 'production_effect': 'NONE (evidence only)'},
                **summarize(rows, races, not_provided), detail=rows)


def summarize(rows, races, not_provided):
    def g(sel):
        s = [r for r in rows if sel(r)]
        k = [r for r in s if r['in3'] is not None]
        return {'n': len(s), 'with_result': len(k), 'in3': sum(1 for r in k if r['in3'])}
    by = {c: {st: g(lambda r, c=c, st=st: r['code'] == c and r['status'] == st) for st in ('MET', 'NOT_MET', 'UNKNOWN')}
          for c in CODES}
    return {'races_with_codes': races, 'races_without_codes': not_provided, 'items': len(rows),
            'by_code': by,
            'met_all': g(lambda r: r['status'] == 'MET'), 'not_met_all': g(lambda r: r['status'] == 'NOT_MET'),
            'met_conditional': g(lambda r: r['status'] == 'MET' and r['conditional']),
            'reaudit_trigger': g(lambda r: r['status'] == 'MET' and not r['role']),
            'met_in_role': g(lambda r: r['status'] == 'MET' and r['role'])}


def md(o):
    pct = lambda d: f"{d['in3']}/{d['with_result']}" if d['with_result'] else '—'
    L = [f"# {o['day']} 厩舎の話の条件と当日の成立（第320条 Condition Satisfaction Receipt、証拠のみ）", '',
         f"- 条件コードのあるレース {o['races_with_codes']}R（コードなし・bands 未提供 {o['races_without_codes']}R）、条件 {o['items']}件。"
         '本文は private のみ、ここはコードと成立判定だけ。',
         f"- 成立 {o['met_all']['n']}件（3着内 {pct(o['met_all'])}）／不成立 {o['not_met_all']['n']}件（{pct(o['not_met_all'])}）"
         f"／条件形で成立 {o['met_conditional']['n']}件（{pct(o['met_conditional'])}）。",
         f"- 再監査 Trigger（成立かつ W/P2/P3 外）{o['reaudit_trigger']['n']}件（3着内 {pct(o['reaudit_trigger'])}）、"
         f"成立で役割内 {o['met_in_role']['n']}件（{pct(o['met_in_role'])}）。役割は変えない（記録のみ）。", '',
         '| コード | 成立 | 3着内 | 不成立 | 3着内 | 不明 |', '|---|---|---|---|---|---|']
    for c, d in o['by_code'].items():
        L.append(f"| {c} | {d['MET']['n']} | {pct(d['MET'])} | {d['NOT_MET']['n']} | {pct(d['NOT_MET'])} | {d['UNKNOWN']['n']} |")
    L += ['', '- 指数・KRS・Role・券面・MEC・60点上限・精算・昇格判定は変えない。']
    return '\n'.join(L) + '\n'


def write_one(day_dir, backfill_root=None):
    o = day(day_dir, backfill_root)
    rv = Path(day_dir) / 'review'
    rv.mkdir(parents=True, exist_ok=True)
    (rv / 'condition_receipt.json').write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
    (rv / 'condition_receipt.md').write_text(md(o))
    return o


def write_daily(day_dir, backfill_root=None):
    dd = Path(day_dir)
    out = [write_one(dd, backfill_root)]
    try:
        prev = dd.parent / (date.fromisoformat(dd.name) - timedelta(days=1)).isoformat()
    except ValueError:
        prev = None
    if prev is not None and prev.is_dir():
        out.append(write_one(prev, backfill_root))
    return out
