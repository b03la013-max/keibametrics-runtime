"""LOCAL per-race delivery ledger (derived from queue.json every tick; no new scheduler or channel).

States are kept separate (P0-A 2.3) for the PAPER track and the formal Signed FINAL track:
  RACE_DISCOVERED -> SOURCE_READY -> PREDICTION_FROZEN -> SIGNED_FINAL_VERIFIED (formal only) -> STORED
  -> PUSH_VERIFIED -> DELIVERY_SUBMITTED -> DELIVERY_ACCEPTED (comment read back byte-identical)
  -> USER_REACHED (Owner's own confirmation only, delivery_owner_ack.json) -> OWNER_ACK_VERIFIED (NOT_REQUIRED)
A submission at or after the official post time never counts as pre-start delivery.
"""
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

PROFILE = 'KM-LOCAL-DELIVERY-LEDGER-v1.0-20261117'
JST = timezone(timedelta(hours=9))
TERMINAL = ('POSTRESULT_DIAGNOSTIC', 'SETTLED', 'MISSED_DEADLINE', 'SOURCE_HOLD', 'PREDICTION_FAILURE', 'CANCELLED',
            'ABANDONED', 'RESULT_UNAVAILABLE')
CALLED_OFF = ('ABANDONED',)   # race called off (天候不良など, Owner 2026-12-06): not a delivery failure


def _t(s):
    if not s or not isinstance(s, str) or not s[:4].isdigit():
        return None
    try:
        return datetime.fromisoformat(s.replace('Z', '+00:00')).astimezone(JST)
    except ValueError:
        return None


def _iso(t):
    return t.isoformat() if t else None


def _acks(day_dir):
    p = Path(day_dir) / 'delivery_owner_ack.json'
    if not p.exists():
        return {}
    try:
        doc = json.loads(p.read_text())
    except ValueError:
        return {}
    out = {}
    for x in doc.get('races') or []:
        out.setdefault(x.get('race'), []).append(x)
    for x in doc.get('paper_deliveries') or []:
        out.setdefault(x.get('race'), []).append(dict(x, channel='PAPER ' + (x.get('edition') or '')))
    return out


# P0-07 (2026-12-01): Owner 2026-11-20「配信は届いている。配信ごとの受領操作はしたくない」. USER_REACHED stays recorded
# (only the Owner's own statement sets it) but is not a required stage: it is never a first failed stage, a stop or an
# improvement item, and the reports show it as 記録のみ.
NOT_REQUIRED_STAGES = ('USER_REACHED',)
OWNER_RECEIPT_POLICY = 'OWNER_20261120_DELIVERY_REACHES_NO_PER_DELIVERY_ACK (record only, not counted as failure)'


def _track(states, post, cut):
    order = [k for k in states if k not in NOT_REQUIRED_STAGES]
    first_missing = next((k for k in order if not states[k]['ok']), None)
    for k in NOT_REQUIRED_STAGES:
        if k in states:
            states[k]['required'] = False
    sub = states.get('DELIVERY_SUBMITTED', {}).get('at')
    return {'states': states, 'first_failed_stage': first_missing,
            'prestart_delivery': bool(sub and post and _t(sub) < post),
            'before_cutoff_delivery': bool(sub and cut and _t(sub) < cut)}


# ChatGPT 司令部20 12/16 夜間独立監査 P0: the audit recomputed Check10 at 5.472 / 8.897 / 9.961 min before the post
# (min / median / max) while a report said 6.5 / 9.9. The ledger now writes the minutes with one fixed definition so
# both sides read the same number. Evidence only; nothing here changes when or whether a check runs.
TIMING_DEFINITIONS = {
    'check10_minutes_before_post': 'official_post（post_current, 変更後の発走時刻）− check10.checked_at, 分',
    'submitted_minutes_before_cutoff': 'cutoff（official_post − cutoff_min）− DELIVERY_SUBMITTED.at, 分',
    'submitted_minutes_before_post': 'official_post − DELIVERY_SUBMITTED.at, 分',
}


def _mins(a, b):
    return round((a - b).total_seconds() / 60, 3) if a and b else None


def _check10(c, post):
    out = {k: c.get(k) for k in ('checked_at', 'material', 'reasons', 'decision')}
    out['minutes_before_post'] = _mins(post, _t(c.get('checked_at')))
    return out


def _margins(paper, formal, post, cut):
    out = {}
    for name, tr in (('paper', paper), ('formal', formal)):
        at = _t((tr or {}).get('states', {}).get('DELIVERY_SUBMITTED', {}).get('at')) if tr else None
        out[name] = {'minutes_before_cutoff': _mins(cut, at), 'minutes_before_post': _mins(post, at)}
    return out


def _dist(vals):
    v = sorted(x for x in vals if x is not None)
    if not v:
        return None
    n = len(v)
    med = v[n // 2] if n % 2 else round((v[n // 2 - 1] + v[n // 2]) / 2, 3)
    return {'n': n, 'min': v[0], 'median': med, 'max': v[-1]}


def race_entry(q, key, r, acks, now, cutoff_min, max_attempts):
    post = _t(r.get('post_current'))
    cut = post - timedelta(minutes=cutoff_min) if post else None
    eds = r.get('editions') or []
    e = eds[-1] if eds else {}
    d = e.get('delivery') or {}
    ack = [a for a in acks.get(key, []) if a.get('USER_REACHED') == 'OWNER_CONFIRMED']
    paper_ack = [a for a in ack if 'PAPER' in (a.get('channel') or '')]
    formal_ack = [a for a in ack if 'formal' in (a.get('channel') or '').lower()]
    S = lambda ok, at=None, **kw: {'ok': bool(ok), 'at': at, **kw}
    sent = d.get('USER_DELIVERY_SENT')
    paper = _track({
        'RACE_DISCOVERED': S(q.get('discovered_at'), q.get('discovered_at')),
        'SOURCE_READY': S(r.get('source_fetched_at') or e.get('source_fetched_at'),
                          r.get('source_fetched_at') or e.get('source_fetched_at')),
        'PREDICTION_FROZEN': S(e.get('frozen_at'), e.get('frozen_at'), rev=e.get('rev'), edition=e.get('edition')),
        'STORED': S(d.get('COMMITTED'), d.get('COMMITTED')),
        'PUSH_VERIFIED': S(d.get('PUSH_VERIFIED'), d.get('PUSH_VERIFIED')),
        'DELIVERY_SUBMITTED': S(_t(sent), sent if _t(sent) else None, rev=r.get('delivered_rev'),
                                url=d.get('delivery_comment_url')),
        'DELIVERY_ACCEPTED': S(d.get('DELIVERY_READBACK_VERIFIED') is True, None),
        'USER_REACHED': S(paper_ack, None, evidence='OWNER_STATEMENT' if paper_ack else
                          (d.get('USER_REACHED') or 'NO_EVIDENCE')),
    }, post, cut)
    paper['OWNER_ACK_VERIFIED'] = 'NOT_REQUIRED'
    f = r.get('formal') or {}
    fd = f.get('delivery') or {}
    formal = None
    if f:
        formal = _track({
            'SIGNED_FINAL_VERIFIED': S(f.get('status') == 'SIGNED_FINAL' and f.get('final_verified_remote'), None,
                                       status=f.get('status'), no_bet=f.get('no_bet'), error=f.get('error'),
                                       first_failed_stage=f.get('first_failed_stage')),
            'DELIVERY_SUBMITTED': S(_t(fd.get('USER_DELIVERY_SENT')), fd.get('USER_DELIVERY_SENT'), url=fd.get('url')),
            'DELIVERY_ACCEPTED': S(fd.get('READBACK_VERIFIED') is True or fd.get('DELIVERY_READBACK_VERIFIED') is True),
            'USER_REACHED': S(formal_ack, None, evidence='OWNER_STATEMENT' if formal_ack else
                              (fd.get('USER_REACHED') or 'NO_EVIDENCE')),
        }, post, cut)
        formal['OWNER_ACK_VERIFIED'] = 'NOT_REQUIRED'
    status = r.get('status')
    open_ = status not in TERMINAL and not r.get('settlement')
    # a stop is only a stop once the deadline passed or the race is terminal; before that it is WAITING
    closed = (cut is not None and now >= cut) or status in TERMINAL
    stop = paper['first_failed_stage'] if closed and paper['first_failed_stage'] not in (None,) + NOT_REQUIRED_STAGES else None
    waiting = None if closed else paper['first_failed_stage']
    retry = {
        'reason_code': r.get('failed_code') or r.get('last_error') or (f.get('error') if f else None),
        'retry_eligible': bool(open_ and cut and now < cut and r.get('attempts', 0) < max_attempts),
        'next_retry': 'NEXT_TICK' if open_ and cut and now < cut else None,
        'remaining_deadline_min': round((cut - now).total_seconds() / 60, 1) if cut and open_ else None,
        'recovery_checkpoint': e.get('rev') or None,
    }
    return {'race': key, 'venue': r.get('venue_name'), 'race_no': r.get('race_no'), 'status': status,
            'official_post': _iso(post), 'post_changes': r.get('post_changes') or [], 'cutoff': _iso(cut),
            'paper': paper, 'formal': formal, 'first_stop': stop, 'waiting_for': waiting, 'recovery': retry,
            'check10': _check10(r.get('check10'), post) if r.get('check10') else None,
            'margins': _margins(paper, formal, post, cut), 'formal_revision': (r.get('formal') or {}).get('revision', 1 if f else None),
            'delivery_attempts': r.get('delivery_attempts', 0), 'abandoned': r.get('abandoned')}


def _observed_clock(x):
    import re

    if (
        type(x) is not str
        or not re.fullmatch(
            r"[0-9]{4}-[0-9]{2}-[0-9]{2}T(?:[01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](?:\.[0-9]{1,6})?(?:Z|[+-][0-9]{2}:[0-5][0-9])",
            x,
        )
        or x.endswith("-00:00")
    ):
        return None
    try:
        v = datetime.fromisoformat(x.replace("Z", "+00:00")) if type(x) is str else None
        return (
            v.astimezone(JST) if v is not None and v.utcoffset() is not None else None
        )
    except (ValueError, OverflowError):
        return None


def _observe_outcomes(q, asof):
    """Surface a retry that belongs to a previous card. Time is a warning, not a command."""
    if asof.utcoffset() is None:
        raise ValueError("timezone")
    observed = asof.astimezone(JST)
    date = q.get("race_date")
    out = {
        k: []
        for k in (
            "reported_results",
            "not_posted",
            "uncertain",
            "called_off",
            "no_result",
            "stop",
            "next_day",
            "receipt_flag",
            "check_time",
            "submitted_on_calloff",
        )
    }
    for key, r in sorted((q.get("races") or {}).items()):
        post = _observed_clock(r.get("post_current"))
        state = r.get("status")
        done = r.get("settlement")
        formal = r.get("formal_settlement")
        receipt = type(formal) is dict and formal.get("result_receipt_verified") is True
        skipped = state in ("ABANDONED", "CANCELLED")
        stopped = state == "RESULT_UNAVAILABLE"
        if (
            not post
            or post.date().isoformat() != date
            or r.get("race_date", date) != date
        ):
            out["uncertain"].append(key)
            continue
        if (done or formal) and (skipped or stopped or post > observed):
            out["uncertain"].append(key)
            continue
        if skipped:
            out["called_off"].append(key)
            f = r.get("formal") or {}
            sent = (f.get("delivery") or {}).get("USER_DELIVERY_SENT")
            if sent is not None and (f.get("status") != "SIGNED_FINAL" or
                    not _observed_clock(sent) or _observed_clock(sent) > observed):
                out["check_time"].append(key)
            elif sent is not None:
                out["submitted_on_calloff"].append(key)
            continue
        if stopped and observed < post:
            out["uncertain"].append(key)
            continue
        if post > observed:
            out["not_posted"].append(key)
            continue
        if done:
            if (
                type(done) is not dict
                or not isinstance(done.get("order"), list)
                or not done["order"]
                or any(type(i) not in (int, str) or not str(i).isascii() or not str(i).isdigit()
                       or len(str(i)) > 2 or int(i) <= 0 for i in done["order"])
                or len(set(map(int, done["order"]))) != len(done["order"])
                or state
                not in (
                    "POSTRESULT_DIAGNOSTIC",
                    "SETTLED",
                )
            ):
                out["uncertain"].append(key)
                continue
            out["reported_results"].append(key)
            if receipt:
                out["receipt_flag"].append(key)
            continue
        if formal or state in ("POSTRESULT_DIAGNOSTIC", "SETTLED"):
            out["uncertain"].append(key)
            continue
        out["no_result"].append(key)
        if stopped:
            out["stop"].append(key)
            continue
        due = r.get("result_next_at")
        if due is None:
            continue
        at = _observed_clock(due)
        if at is None or at < post:
            out["check_time"].append(key)
            continue
        if at.date() > post.date():
            out["next_day"].append(
                dict(
                    race=key,
                    card_day=date,
                    next_at=at.isoformat(),
                    elapsed=at <= observed,
                )
            )
    return out


def _observe_outcomes_safe(q, asof):
    # Record-only (Drive HQ3 LOCAL CP049 n499): the extra display never stops the delivery ledger.
    try:
        return _observe_outcomes(q, asof)
    except Exception:  # noqa: BLE001
        return None


def _outcomes_text(data):
    if not data:
        return "結果照合の追加記録なし"

    def show(k):
        return "、".join(data[k]) or "なし"

    late = (
        "、".join(
            t["race"] + " " + t["next_at"][:10] + " " + t["next_at"][11:19] + " JST"
            for t in data["next_day"]
        )
        or "なし"
    )
    return (
        f"結果記録 {len(data['reported_results'])}件（正式結果の受領フラグ {len(data['receipt_flag'])}件）。"
        f"結果未確認 {show('no_result')}。取得終了 {show('stop')}。日付をまたぐ再照会予定 {late}。"
        f"時刻・状態の要照合 {show('uncertain')} / {show('check_time')}。"
        f"キューで中止判定済みの正式送信記録 {show('submitted_on_calloff')}。返還と本人受領は別途確認。"
    )


def build(q, day_dir, now=None, cutoff_min=3, max_attempts=3):
    now = now or datetime.now(JST)
    acks = _acks(day_dir)
    rows = [race_entry(q, k, r, acks, now, cutoff_min, max_attempts) for k, r in sorted(q.get('races', {}).items())]
    def cnt(track, cond):
        return sum(1 for x in rows if x[track] and cond(x[track]))
    off = [x['race'] for x in rows if x['status'] in CALLED_OFF]
    past = [x for x in rows if x['official_post'] and _t(x['official_post']) <= now and x['status'] not in CALLED_OFF]
    summary = {
        'races_managed': len(rows),
        'result_watch': _observe_outcomes_safe(q, now),
        'called_off': off,   # 取り止め: excluded from every delivery failure list and from all scores
        # ChatGPT 12/06 P0 (audit only): formal deliveries made to races that were later called off. The runner learns of
        # a call-off only from the result page, so the official notice time is not known here; the list shows the send
        # time next to the detection time so the audit can match them against the organiser's notice. Not a failure.
        'formal_sent_to_called_off': [
            {'race': x['race'], 'sent_at': x['formal']['states']['DELIVERY_SUBMITTED']['at'],
             'abandon_detected_at': (x.get('abandoned') or {}).get('detected_at'),
             'abandon_evidence': (x.get('abandoned') or {}).get('evidence'),
             'inferred_from': (x.get('abandoned') or {}).get('inferred_from')}
            for x in rows if x['status'] in CALLED_OFF and x['formal'] and x['formal']['states']['DELIVERY_SUBMITTED']['ok']],
        'paper': {'frozen': cnt('paper', lambda t: t['states']['PREDICTION_FROZEN']['ok']),
                  'push_verified': cnt('paper', lambda t: t['states']['PUSH_VERIFIED']['ok']),
                  'submitted': cnt('paper', lambda t: t['states']['DELIVERY_SUBMITTED']['ok']),
                  'submitted_prestart': cnt('paper', lambda t: t['prestart_delivery']),
                  'accepted': cnt('paper', lambda t: t['states']['DELIVERY_ACCEPTED']['ok']),
                  'user_reached_owner_confirmed': cnt('paper', lambda t: t['states']['USER_REACHED']['ok'])},
        'formal': {'attempted': sum(1 for x in rows if x['formal']),
                   'signed_final': cnt('formal', lambda t: t['states']['SIGNED_FINAL_VERIFIED']['ok']),
                   'no_bet': sum(1 for x in rows if x['formal'] and x['formal']['states']['SIGNED_FINAL_VERIFIED'].get('no_bet')),
                   'submitted_prestart': cnt('formal', lambda t: t['prestart_delivery']),
                   'accepted': cnt('formal', lambda t: t['states']['DELIVERY_ACCEPTED']['ok']),
                   'user_reached_owner_confirmed': cnt('formal', lambda t: t['states']['USER_REACHED']['ok'])},
        'posted_races': len(past),
        'posted_without_prestart_paper_delivery': [x['race'] for x in past if not x['paper']['prestart_delivery']],
        'posted_without_prestart_formal': [x['race'] for x in past if not (x['formal'] and x['formal']['prestart_delivery'])],
        'formal_stops': {x['race']: (x['formal']['states']['SIGNED_FINAL_VERIFIED'].get('first_failed_stage')
                                     or x['formal']['first_failed_stage'])
                         for x in rows if x['formal'] and not x['formal']['prestart_delivery'] and x['status'] not in CALLED_OFF},
        # ChatGPT 12/07 P0 (12/06 KOC_12・SAG_11): a called-off race is terminal, not a delivery stop. Its unfinished
        # stage stays visible in called_off_unsent for the audit, but it is no longer listed as a first stop.
        'first_stops': {x['race']: x['first_stop'] for x in rows if x['first_stop'] and x['status'] not in CALLED_OFF},
        'called_off_unsent': {x['race']: x['first_stop'] for x in rows if x['first_stop'] and x['status'] in CALLED_OFF},
        'duplicate_attempts': [x['race'] for x in rows if x['delivery_attempts'] > 1],
        'check10': {'checked': sum(1 for x in rows if x['check10']),
                    'material': sum(1 for x in rows if (x['check10'] or {}).get('material')),
                    'revision2_signed': sum(1 for x in rows if x['formal_revision'] == 2),
                    'minutes_before_post': _dist((x['check10'] or {}).get('minutes_before_post') for x in rows
                                                 if x['status'] not in CALLED_OFF)},
        'timing': {'definitions': TIMING_DEFINITIONS,
                   'paper_minutes_before_cutoff': _dist(x['margins']['paper']['minutes_before_cutoff'] for x in rows
                                                        if x['status'] not in CALLED_OFF),
                   'formal_minutes_before_cutoff': _dist(x['margins']['formal']['minutes_before_cutoff'] for x in rows
                                                         if x['status'] not in CALLED_OFF)},
    }
    return {'profile': PROFILE, 'race_date': q.get('race_date'), 'generated_at': now.isoformat(),
            'note': 'USER_REACHED counts only the Owner\'s own confirmation; GitHub post/read-back is not proof of reading.',
            'owner_receipt_policy': OWNER_RECEIPT_POLICY,
            'summary': summary, 'races': rows}


def _mark(x, track):
    """○ delivered before the post, × post passed without it, … not yet due."""
    if track['prestart_delivery']:
        return '○'
    post = _t(x['official_post'])
    return '×' if post and datetime.now(JST) >= post else '…'


def _timing_line(s):
    def f(d):
        return f"{d['min']}／{d['median']}／{d['max']}分（{d['n']}R）" if d else '-'
    t = s.get('timing') or {}
    return ("- 時刻の余裕（最小／中央値／最大）：10分前チェックの発走前 " + f(s['check10'].get('minutes_before_post'))
            + "・PAPER送信の締切前 " + f(t.get('paper_minutes_before_cutoff'))
            + "・正式送信の締切前 " + f(t.get('formal_minutes_before_cutoff'))
            + "（定義：発走時刻は変更後の post_current、締切＝発走−cutoff_min）")


def md(L):
    s = L['summary']
    p, f = s['paper'], s['formal']
    out = [f"# 地方版 配送台帳 {L['race_date']}（{L['generated_at'][11:16]}時点）", '',
           f"- 管理Race {s['races_managed']}／発走予定時刻経過（既知中止を除く） {s['posted_races']}",
           '- ' + _outcomes_text(s.get('result_watch')),
           f"- PAPER：凍結 {p['frozen']}・Push検証 {p['push_verified']}・送信 {p['submitted']}（発走前 {p['submitted_prestart']}）"
           f"・読み戻し一致 {p['accepted']}（本人の受領操作は不要＝Owner 11/20、失敗に数えない）",
           f"- 正式：試行 {f['attempted']}・Signed FINAL {f['signed_final']}（NO-BET {f['no_bet']}）・発走前送信 {f['submitted_prestart']}"
           f"・読み戻し一致 {f['accepted']}",
           f"- 発走予定時刻までのPAPER配送未確認　{s['posted_without_prestart_paper_delivery'] or 'なし'}",
           f"- 発走予定時刻までの正式配送未確認（未試行を含む）　{s['posted_without_prestart_formal'] or 'なし'}",
           f"- 取り止め（配送の失敗に数えない・成績から除外）：{'・'.join(s.get('called_off') or []) or 'なし'}",
           f"- 取り止めになったレースへの正式送信（監査用の記録、失敗ではない）：" + ('・'.join(
               f"{y['race']} 送信 {(y['sent_at'] or '')[11:19]}／検知 {(y['abandon_detected_at'] or '')[11:19]}"
               for y in s.get('formal_sent_to_called_off') or []) or 'なし'),
           f"- 正式の停止工程：{s['formal_stops'] or 'なし'}",
           f"- 10分前チェック：確認 {s['check10']['checked']}／重要変更 {s['check10']['material']}／Revision 2署名 {s['check10']['revision2_signed']}",
           _timing_line(s),
           f"- 停止工程：{s['first_stops'] or 'なし'}／配送再試行：{s['duplicate_attempts'] or 'なし'}", '',
           '| Race | 発走 | 状態 | PAPER送信 | 発走前 | 正式 | 正式送信 | 発走前 | 停止工程 |', '|---|---|---|---|---|---|---|---|---|']
    for x in L['races']:
        ps = x['paper']['states']['DELIVERY_SUBMITTED']['at']
        fo = x['formal']
        out.append(f"| {x['race']} | {(x['official_post'] or '')[11:16]} | {x['status']} | {(_iso(_t(ps)) or '-')[11:16]} | "
                   f"{_mark(x, x['paper'])} | "
                   f"{(fo['states']['SIGNED_FINAL_VERIFIED'].get('status') if fo else '-')} | "
                   f"{((_iso(_t(fo['states']['DELIVERY_SUBMITTED']['at'])) or '-')[11:16]) if fo else '-'} | "
                   f"{_mark(x, fo) if fo else '-'} | {x['first_stop'] or ''} |")
    out += ['', f"<sub>{L['note']}</sub>", '']
    return '\n'.join(out)


def write(q, day_dir, now=None, cutoff_min=3, max_attempts=3):
    L = build(q, day_dir, now, cutoff_min, max_attempts)
    (Path(day_dir) / 'delivery_ledger.json').write_text(json.dumps(L, ensure_ascii=False, indent=1) + '\n')
    (Path(day_dir) / 'delivery_ledger.md').write_text(md(L))
    return L
