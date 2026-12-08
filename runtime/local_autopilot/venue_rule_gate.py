"""Venue rule adoption checklist + hindsight-rule validator (B5 監査・記録の基盤; Drive 精読 n73,
ケイバメトリクス_Venue_Canon_Candidate_改定セットアップ_Rev7_20260927 第25条「Venue固有Mechanism採用条件」8条件・
第26条「後知恵Ruleを禁止する」; due 2026-12-12).

Use: when a venue clause (場条項) revision proposes a new venue rule, write it as a proposal dict and run check().
The result says which of the 8 conditions pass / fail / are unknown, and whether the rule is a hindsight rule.

  V1 結果前に入力条件を判定可能   every input is a pre-race field of feature_timing.TIMING (or HISTORY); a result field
                                  (feature_timing.RESULT_FIELDS) or an unknown field fails
  V2 Venue固有Mechanismとして説明可能  mechanism text and venue given; if the same effect is seen at the other venues
                                  (other_venue_effect >= MOVE_TO_COMMON_SHARE x venue effect) -> FAIL (MOVE-TO-COMMON, 第23・24条)
  V3 Common Failureではない       common_failure must be explicitly False
  V4 単一Raceだけに依存しない     the rule fired in >= MIN_FIRE_RACES evidence races over >= MIN_FIRE_DAYS race days
  V5 Positive Controlを大きく破壊しない  positive-control hits after >= before - max(1, POSITIVE_TOL x before)
  V6 Unknown OOSで反証可能        an OOS plan whose start date is after registration and after every evidence race
  V7 Candidate Count増加だけが効果ではない  if the candidate count grows, a same-count control must exist and be beaten
  V8 Current Productionより期待Prediction Utilityが明確  candidate utility > production utility (strict)
  H  後知恵Rule禁止 (第26条)     with fire_fn and cases: firing is unchanged when the current race's result fields are
                                  rewritten, and every history row is dated strictly before the race

Verdict: CANDIDATE_FOR_OOS (all pass; the rule may only enter as a pre-registered shadow / auto_promote candidate),
DIAGNOSTIC (some unknown), HYPOTHESIS (some fail), HISTORY (hindsight). Nothing here is read by the indices, KRS,
Role, MEC, the 60-point cap, tickets or settlement; adoption into Production stays with auto_promote / the Owner.
Rollback: delete this file and tests/test_local_venue_rule_gate.py.
"""
from __future__ import annotations

import copy
from datetime import date

from runtime.local_autopilot import feature_timing as ft

PROFILE = 'KM-LOCAL-VENUE-RULE-GATE-v1.0-20261209'
MIN_FIRE_RACES = 5
MIN_FIRE_DAYS = 2
POSITIVE_TOL = 0.10
MOVE_TO_COMMON_SHARE = 0.8
HISTORY_FIELDS = {'hist', 'history'}   # inputs taken from the horse's earlier starts
CONDITIONS = {
    'V1': '結果前に入力条件を判定可能',
    'V2': 'Venue固有Mechanismとして説明可能',
    'V3': 'Common Failureではない',
    'V4': '単一Raceだけに依存しない',
    'V5': 'Positive Controlを大きく破壊しない',
    'V6': 'Unknown OOSで反証可能',
    'V7': 'Candidate Count増加だけが効果ではない',
    'V8': 'Current Productionより期待Prediction Utilityが明確',
    'H': '後知恵Ruleではない（第26条）',
}
PASS, FAIL, UNKNOWN = 'PASS', 'FAIL', 'UNKNOWN'


def _d(s):
    try:
        return date.fromisoformat(str(s)[:10])
    except ValueError:
        return None


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def v1(p):
    ins = p.get('inputs')
    if not ins:
        return UNKNOWN, 'inputs 未記入'
    res = [f for f in ins if f in ft.RESULT_FIELDS]
    unk = [f for f in ins if f not in ft.TIMING and f not in HISTORY_FIELDS and f not in ft.RESULT_FIELDS]
    if res:
        return FAIL, f"結果の欄を入力に使用: {', '.join(res)}"
    if unk:
        return FAIL, f"発走前に分かるか台帳に無い入力: {', '.join(unk)}"
    late = sorted({ft.TIMING[f] for f in ins if f in ft.TIMING} - ft.MORNING_OK)
    return PASS, ('入力は全て発走前' + (f"（朝版に無い時点: {', '.join(late)}）" if late else ''))


def v2(p):
    if not (p.get('mechanism') or '').strip() or not p.get('venue'):
        return UNKNOWN, 'mechanism または venue 未記入'
    ve, oe = p.get('venue_effect'), p.get('other_venue_effect')
    if _num(ve) and _num(oe) and ve > 0 and oe >= MOVE_TO_COMMON_SHARE * ve:
        return FAIL, f'他場でも同程度の効果（{oe} ≥ {MOVE_TO_COMMON_SHARE}×{ve}）→ MOVE-TO-COMMON'
    if not (_num(ve) and _num(oe)):
        return PASS, 'mechanism 記入あり（他場比較は未記入）'
    return PASS, f'場固有の効果（当場 {ve} / 他場 {oe}）'


def v3(p):
    cf = p.get('common_failure')
    if cf is None:
        return UNKNOWN, 'common_failure 未判定'
    return (FAIL, '共通の失敗（Common へ）') if cf else (PASS, '場固有')


def v4(p):
    ev = [r for r in (p.get('evidence') or []) if r.get('fired')]
    days = {str(r.get('date'))[:10] for r in ev}
    if not p.get('evidence'):
        return UNKNOWN, 'evidence 未記入'
    ok = len(ev) >= MIN_FIRE_RACES and len(days) >= MIN_FIRE_DAYS
    return (PASS if ok else FAIL), f'発火 {len(ev)}R・{len(days)}日（基準 {MIN_FIRE_RACES}R・{MIN_FIRE_DAYS}日）'


def v5(p):
    pc = p.get('positive_control') or {}
    b, a = pc.get('before'), pc.get('after')
    if not (_num(b) and _num(a)):
        return UNKNOWN, 'positive_control 未記入'
    floor = b - max(1, POSITIVE_TOL * b)
    return (PASS if a >= floor else FAIL), f'既存の成功 {b} → {a}（下限 {round(floor, 2)}）'


def v6(p):
    plan = p.get('oos_plan') or {}
    st, reg = _d(plan.get('start_date')), _d(p.get('registered_at'))
    if not st or not reg or not plan.get('min_races'):
        return UNKNOWN, 'oos_plan（start_date・min_races）または registered_at 未記入'
    last_ev = max((_d(r.get('date')) for r in (p.get('evidence') or []) if _d(r.get('date'))), default=None)
    if st <= reg:
        return FAIL, f'OOS 開始 {st} が登録 {reg} 以前'
    if last_ev and st <= last_ev:
        return FAIL, f'OOS 開始 {st} が根拠レース {last_ev} 以前'
    return PASS, f"登録 {reg} → OOS {st} から {plan['min_races']}R"


def v7(p):
    dc = p.get('candidate_count_delta')
    if not _num(dc):
        return UNKNOWN, 'candidate_count_delta 未記入'
    if dc <= 0:
        return PASS, f'候補数 {dc:+}'
    u = p.get('utility') or {}
    c, ctl = u.get('candidate'), u.get('control_same_count')
    if not _num(ctl):
        return FAIL, f'候補数 +{dc} で同数対照なし'
    if not _num(c):
        return UNKNOWN, 'utility.candidate 未記入'
    return (PASS if c > ctl else FAIL), f'候補数 +{dc}・同数対照 {ctl} に対し {c}'


def v8(p):
    u = p.get('utility') or {}
    c, pr = u.get('candidate'), u.get('production')
    if not (_num(c) and _num(pr)):
        return UNKNOWN, 'utility（candidate・production）未記入'
    return (PASS if c > pr else FAIL), f"{u.get('metric', 'utility')} 候補 {c} / 本番 {pr}"


def _rewrite_result(cur):
    c = copy.deepcopy(cur)
    for k in ft.RESULT_FIELDS:
        if k in c:
            v = c[k]
            c[k] = (v + 7) if _num(v) else ({} if isinstance(v, dict) else None)
    return c


def hindsight(p, fire_fn=None, cases=None):
    """cases: [(cur, hist)] with pre-race facts of each race; cur may carry result fields (they must not matter)."""
    if fire_fn is None or not cases:
        return UNKNOWN, 'fire_fn・cases 未指定（入力欄の判定のみ V1）'
    bad, late = 0, 0
    for cur, hist in cases:
        d0 = _d(cur.get('date'))
        if d0 and any((_d(h.get('date')) or d0) >= d0 for h in hist or []):
            late += 1
        try:
            if bool(fire_fn(cur, hist)) != bool(fire_fn(_rewrite_result(cur), hist)):
                bad += 1
        except (KeyError, TypeError):
            bad += 1
    if bad or late:
        return FAIL, f'結果で発火が変わる {bad}件・当日以降の履歴 {late}件'
    return PASS, f'{len(cases)}件で結果を書き換えても発火は不変'


def check(p, fire_fn=None, cases=None):
    res = {k: f(p) for k, f in (('V1', v1), ('V2', v2), ('V3', v3), ('V4', v4), ('V5', v5), ('V6', v6),
                                ('V7', v7), ('V8', v8))}
    res['H'] = hindsight(p, fire_fn, cases)
    st = [s for s, _ in res.values()]
    if res['H'][0] == FAIL or res['V1'][0] == FAIL:
        verdict = 'HISTORY'
    elif FAIL in st:
        verdict = 'HYPOTHESIS'
    elif UNKNOWN in st:
        verdict = 'DIAGNOSTIC'
    else:
        verdict = 'CANDIDATE_FOR_OOS'
    return {'profile': PROFILE, 'rule_id': p.get('id'), 'venue': p.get('venue'), 'verdict': verdict,
            'production_effect': 'NONE (checklist only; Production changes go through auto_promote / Owner)',
            'conditions': {k: {'label': CONDITIONS[k], 'status': s, 'why': w} for k, (s, w) in res.items()}}


def md(o):
    L = [f"# 場ルール採用の点検：{o['rule_id']}（{o['venue']}）→ {o['verdict']}", '',
         '| 条件 | 内容 | 判定 | 理由 |', '|---|---|---|---|']
    for k, c in o['conditions'].items():
        L.append(f"| {k} | {c['label']} | {c['status']} | {c['why']} |")
    return '\n'.join(L) + '\n'
