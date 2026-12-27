"""Race-day autopilot: run EVERY JRA race of the day through the canonical
Formal pipeline at the right time, and publish a per-race status index.

Plan: runtime/jra_race_day_plan/<YYYY-MM-DD>.json. With ``"all_races": true``
(or when no plan file exists and --all-races-default is set) every race of every
venue on the OFFICIAL JRA calendar is planned. For each race whose official
post time is inside the dispatch window (default 55..30 minutes before post:
after official body weights, before the 5-minute cutoff) the canonical
km-jra-race-intent-resolver.yml is dispatched exactly once. Nothing is
predicted here and nothing is ever dispatched late.

Status index: runtime/jra_race_day_status/<date>.json (+ .md) lists, for every
race, its official post time and its real state: WAITING / DISPATCHED /
FINAL (with the 買い目 tree) / EVIDENCE_NO_BET (with the exact unclosed runner x
index cells) / MISSED_WINDOW / SETTLED. A chat or a person asking about
"競馬場 + R番号" reads this index instead of computing anything after cutoff.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import glob
import itertools
import json
import os
import subprocess
import sys
import time
import uuid
from pathlib import Path

# This file is also executed directly from runtime/jra_source_runtime in the
# production workflow. Resolve sibling runtime modules before Status reads a
# delivered FINAL; pytest's runtime path must not be required for live intake.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from jra_race_day_resolver import (JST, VENUES, resolve_day, resolve_meetings,
                                   venue_code, official_navigation_failure,
                                   official_jump_race, JUMP_SCOPE_REASON)

PROFILE = "KM-JRA-RACE-DAY-AUTOPILOT-v1.3-20261012"
DEFAULT_WINDOW = (55, 30)


def _failure_identity(fault):
    """Ignore public observation metadata, never race/claim/signature clocks."""
    out={k:v for k,v in fault.items() if k!='attempt'}
    out['response_headers']={k:v for k,v in (fault.get('response_headers') or {}).items()
                             if k.lower()!='date'}
    return out


def _failure_record(previous, status, fault, now):
    if (previous.get('status')==status and
            _failure_identity(previous.get('source_fault') or {})==_failure_identity(fault)):
        return previous
    return {'status':status,'source_fault':fault,'first_observed_at':now.isoformat()}


def _write_status_json(path, value):
    """A refreshed observation alone is not a new derived status revision."""
    try:
        old=json.loads(path.read_text(encoding='utf-8'))
    except (OSError,ValueError):
        old=None
    if (isinstance(old,dict) and {k:v for k,v in old.items() if k!='generated_at'}==
            {k:v for k,v in value.items() if k!='generated_at'}):
        return old
    path.write_text(json.dumps(value,ensure_ascii=False,indent=1,sort_keys=True)+'\n',encoding='utf-8')
    return value


def due(post: _dt.datetime, now: _dt.datetime, window=DEFAULT_WINDOW) -> str:
    lead = (post - now).total_seconds() / 60
    if lead > window[0]:
        return "WAIT"
    if lead < window[1]:
        return "MISSED_WINDOW"
    return "DISPATCH"


def plan_entries(plan: dict, race_date: str, *, meetings=resolve_meetings, resolve=resolve_day, days=None):
    days = {} if days is None else days
    if plan.get("all_races"):
        try:
            venues = meetings(race_date)
            if not isinstance(venues,(list,tuple)):
                raise ValueError('JRA_OFFICIAL_CALENDAR_RESPONSE_INVALID')
        except Exception as exc:  # report, never guess
            yield None, None, None, "OFFICIAL_CALENDAR_UNAVAILABLE:" + type(exc).__name__ + ":" + str(exc)[:160]
            return
        for v in venues:
            if v not in days:
                try:
                    days[v] = resolve(race_date, v)
                except Exception as exc:
                    days[v] = exc
            if isinstance(days[v], Exception):
                yield v, None, None, "OFFICIAL_CARD_UNAVAILABLE:" + str(days[v])[:200]
                continue
            for r in days[v][1]:
                yield v, int(r["race_no"]), int(plan.get("run_count") or 5000), None
        return
    for e in plan.get("entries") or []:
        races = e.get("races") or [e.get("race_no")]
        for r in races:
            yield str(e["venue"]), int(r), int(e.get("run_count") or plan.get("run_count") or 5000), None


def race_id_for(race_date: str, venue: str, race_no: int) -> str:
    vid = VENUES[venue_code(venue)][0]
    return f"KM-JRA-{vid}-{_dt.date.fromisoformat(race_date).strftime('%Y%m%d')}-R{race_no:02d}"


def _independent_plan_routes(root, plan, race_date, schedule):
    """Approved routing targets, not substitute SOURCE or Runner evidence."""
    allowed=set((plan.get('cohort') or {}).get('race_ids') or [])
    for entry in plan.get('entries') or []:
        for number in entry.get('races') or [entry.get('race_no')]:
            allowed.add(race_id_for(race_date,entry['venue'],int(number)))
    routes={}
    for rid in sorted(allowed):
        row=schedule.get(rid) or {}
        try:
            post=_dt.datetime.fromisoformat(row['post'])
            venue=row['venue'];number=int(row['race_no'])
            if (post.tzinfo is None or post.date().isoformat()!=race_date or
                    race_id_for(race_date,venue,number)!=rid):continue
            if row.get('status') and not row.get('source_fault'):continue
            if plan.get('cohort'):
                from jra_race_day_registration import verify_registration
                record=json.loads((root/'runtime/jra_race_registrations'/race_date/(rid+'.json')).read_text())
                verify_registration(record,plan,race_id=rid,official_post=post)
        except (ValueError,KeyError,TypeError,OSError):
            continue
        routes.setdefault(venue,[]).append({'race_no':number,'post_time':post.strftime('%H:%M'),
            'title':row.get('title'),'raw':row.get('official_day_row')})
    return routes


def _result_eligible_after(final_path):
    try:
        post=_dt.datetime.fromisoformat(json.loads(final_path.read_text())['scheduled_post_at'])
    except (OSError,ValueError,KeyError,TypeError):
        return None
    if post.tzinfo is not None:
        # Match the result worker's official publication polling boundary.
        return post+_dt.timedelta(minutes=1)
    return None


def _has_result_worker_outputs(root, rid):
    return all((root/'runtime'/directory/name).is_file() for directory,name in (
        ('results',rid+'.json'), ('reviews_auto',rid+'-AUTO.json'),
        ('learning_states',rid+'.json'),
    ))


def _pending_work(root, race_date, now):
    schedule_path=root/'runtime/jra_race_day_plan'/f'{race_date}.schedule.json'
    if not schedule_path.exists():return False
    schedule=json.loads(schedule_path.read_text())
    state_path=schedule_path.with_name(f'{race_date}.state.json')
    state=json.loads(state_path.read_text()) if state_path.exists() else {}
    denied=bool(((schedule.get(race_date+':ALL') or {}).get('source_fault') or {}).get('access_denied'))
    for rid,row in schedule.items():
        if not rid.startswith('KM-JRA-'):continue
        final_path=root/'runtime/final_artifacts'/(rid+'.json')
        if final_path.exists():
            # A request or ACK may predate the last race or publication of its
            # official result. Keep the bounded loop available for a later poll.
            if not _has_result_worker_outputs(root,rid) and _result_eligible_after(final_path) is not None:
                return True
            continue
        if row.get('status') or not row.get('dispatch_window_close'):continue
        if denied and row.get('routing_basis')!='EXISTING_APPROVED_PLAN_FRESH_RESOLVER_REQUIRED':continue
        cell=state.get(rid) or {}
        if (cell and cell.get('dispatch_state')!='CLAIM_PUBLISH_FAILED_NO_SEND') or list(
                (root/'runtime/jra_formal_intents').glob(rid+'-LIVE-*.json')):continue
        try:close=_dt.datetime.fromisoformat(row['dispatch_window_close'])
        except (ValueError,TypeError):continue
        if close.tzinfo is not None and close>=now:return True
    return False


def tick(root: Path, race_date: str, now: _dt.datetime, *, resolve=resolve_day,
         meetings=resolve_meetings, dispatch=None, default_all=False, cache=None,
         publish=None, resolver_runs=None, retry_resolver=None) -> list[dict]:
    tick_started = time.monotonic()
    plan_dir = root / "runtime" / "jra_race_day_plan"
    plan_path = plan_dir / f"{race_date}.json"
    if plan_path.exists():
        plan = json.loads(plan_path.read_text(encoding="utf-8"))
    elif default_all:
        plan = {"race_date": race_date, "all_races": True, "auto_generated": True}
    else:
        return []
    window = tuple(plan.get("dispatch_window_minutes_before_post") or DEFAULT_WINDOW)
    if not (window[0] > window[1] > 5):
        raise ValueError("AUTOPILOT_WINDOW_INVALID")
    plan_dir.mkdir(parents=True, exist_ok=True)
    state_path = plan_dir / f"{race_date}.state.json"
    schedule_path = plan_dir / f"{race_date}.schedule.json"
    state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {}
    schedule = json.loads(schedule_path.read_text(encoding="utf-8")) if schedule_path.exists() else {}
    # Existing approved Scope exclusions are management rows, never dispatch
    # entries. Preserve them even when the registered cohort contains flat only.
    for held in plan.get('scope_exclusions') or []:
        rid=held.get('race_id') or ''
        automatic=bool(plan.get('automatic_generation'))
        if (held.get('race_type') not in ({'JUMP','UNKNOWN','FLAT'} if automatic else {'JUMP'})
                or held.get('status') not in ({'HOLD','SCOPE_HOLD','SOURCE_HOLD'} if automatic else {'HOLD','SCOPE_HOLD'})
                or held.get('action')!='EXCLUDE_FROM_FLAT_DISPATCH_ONLY'
                or not rid.startswith('KM-JRA-') or race_date.replace('-','') not in rid):
            continue
        previous=schedule.get(rid) or {}
        details={k:held[k] for k in ('post','title','venue','race_no','official_day_row') if k in held}
        scope_status='SOURCE_HOLD' if held.get('status')=='SOURCE_HOLD' else 'SCOPE_HOLD'
        temporal=previous.get('temporal_status')
        if (previous.get('status')=='MISSED_WINDOW'
                or (state.get(rid) or {}).get('dispatch_state')=='MISSED_WINDOW'):
            temporal='MISSED_WINDOW'
        schedule[rid]={**details,**previous,'status':scope_status,
                       'scope_decision':{'race_type':held['race_type'],'status':scope_status,
                                         'reason':held.get('reason') or JUMP_SCOPE_REASON},
                       'temporal_status':temporal,
                       'dispatch_eligibility':{'eligible':False,
                           'blocking_stage':'SOURCE' if scope_status=='SOURCE_HOLD' else 'SCOPE',
                           'reason':held.get('reason') or JUMP_SCOPE_REASON}}
        schedule[rid].setdefault('scope_hold_reason',held.get('reason') or JUMP_SCOPE_REASON)
    # Official cards are cached across loop ticks (refreshed by the caller) so
    # the official site is not polled every tick.
    days: dict = cache.setdefault("days", {}) if cache is not None else {}
    if plan.get("all_races"):
        memo = cache if cache is not None else {}
        if "meetings" not in memo:
            try:
                memo["meetings"] = meetings(race_date)
                if not isinstance(memo['meetings'],(list,tuple)):
                    raise ValueError('JRA_OFFICIAL_CALENDAR_RESPONSE_INVALID')
            except Exception as exc:
                memo["meetings"] = exc
        cached = memo["meetings"]
        if not isinstance(cached,Exception):
            schedule.pop(f'{race_date}:ALL',None)
        if isinstance(cached, (list, tuple)) and not cached:
            # Official calendar answered: no JRA meeting on this date. Nothing
            # to plan, dispatch or publish (no empty state/status files).
            if schedule_path.exists():
                schedule_path.write_text(json.dumps(schedule,ensure_ascii=False,indent=1,sort_keys=True)+'\n')
                write_status(root,race_date,now,schedule,state)
            return [{"race_id": race_date, "status": "NO_OFFICIAL_MEETINGS"}]
        def meetings(_d, _c=cached):
            if isinstance(_c, Exception):
                raise _c
            return _c
    out = []
    resolver_runs = observed_resolver_runs(root) if resolver_runs is None else resolver_runs
    entries=plan_entries(plan,race_date,meetings=meetings,resolve=resolve,days=days)
    routing={}
    if plan.get('all_races') and isinstance(cached,Exception):
        routing=_independent_plan_routes(root,plan,race_date,schedule)
        entries=itertools.chain(entries,((venue,r['race_no'],int(plan.get('run_count') or 5000),None)
            for venue,rows in routing.items() for r in rows))
    for venue, race_no, run_count, err in entries:
        if err:
            key = f"{race_date}:{venue or 'ALL'}"
            exc=days.get(venue) if venue else memo.get('meetings')
            fault=official_navigation_failure(exc,race_date=race_date,
                stage='OFFICIAL_CARD' if venue else 'OFFICIAL_CALENDAR')
            schedule[key] = _failure_record(schedule.get(key) or {},err,fault,now)
            out.append({"race_id": key, "status": err,'source_fault':fault})
            continue
        schedule.pop(f'{race_date}:{venue}',None)
        rid = race_id_for(race_date, venue, race_no)
        if venue not in days and venue not in routing:
            try:
                days[venue] = resolve(race_date, venue)
            except Exception as exc:  # official card not available: report, never guess
                days[venue] = exc
        day=('EXISTING_PLAN_ROUTING_ONLY',routing[venue]) if venue in routing else days[venue]
        if isinstance(day, Exception):
            fault=official_navigation_failure(days[venue],race_date=race_date,stage='OFFICIAL_CARD')
            status="OFFICIAL_CARD_UNAVAILABLE:"+str(days[venue])[:200]
            out.append({"race_id":rid,"status":status,'source_fault':fault})
            schedule[rid]={**schedule.get(rid,{}),**_failure_record(schedule.get(rid) or {},status,fault,now)}
            continue
        race = next((r for r in day[1] if r["race_no"] == race_no), None)
        if race is None:
            out.append({"race_id": rid, "status": "NOT_ON_OFFICIAL_CARD"})
            schedule[rid] = {"status": "NOT_ON_OFFICIAL_CARD"}
            continue
        if plan.get('automatic_generation'):
            from jra_race_day_registration import automatic_row_hold
            hold=automatic_row_hold(race)
            if hold:
                _,status,reason=hold
                existing_pipeline=((root/'runtime/final_artifacts'/(rid+'.json')).exists() or
                    bool(list((root/'runtime/jra_no_bet_terminals').glob(rid+'-LIVE-*.json'))) or
                    bool(list((root/'runtime/jra_formal_intents').glob(rid+'-LIVE-*.json'))) or
                    (rid in state and (state[rid] or {}).get('dispatch_state')!='CLAIM_PUBLISH_FAILED_NO_SEND'))
                if existing_pipeline:
                    previous=schedule.setdefault(rid,{})
                    own_hold=previous.get('current_official_row_hold') or {}
                    if (previous.get('status')==own_hold.get('status') and
                            previous.get('scope_hold_reason')==own_hold.get('reason')):
                        previous.pop('status',None);previous.pop('scope_hold_reason',None)
                    previous['current_official_row_hold']={'status':status,'reason':reason}
                    out.append({'race_id':rid,'status':'ALREADY_DISPATCHED','reason':reason})
                else:
                    schedule[rid]={**schedule.get(rid,{}),'venue':venue,'race_no':race_no,
                        'title':race.get('title'),'official_day_row':race.get('raw'),
                        'status':status,'scope_hold_reason':reason,
                        'current_official_row_hold':{'status':status,'reason':reason}}
                    out.append({'race_id':rid,'status':status,'reason':reason})
                continue  # No claim/recovery/send; keep already-running actors and canonical artifacts.
        hh, mm = map(int, race["post_time"].split(":"))
        d = _dt.date.fromisoformat(race_date)
        post = _dt.datetime(d.year, d.month, d.day, hh, mm, tzinfo=JST)
        previous_schedule = schedule.get(rid) or {}
        schedule[rid] = {"post": post.isoformat(), "title": race.get("title"), "venue": venue,
                         "race_no": race_no, "official_day_row": race.get("raw"),
                         "dispatch_window_open": (post - _dt.timedelta(minutes=window[0])).isoformat(),
                         "dispatch_window_close": (post - _dt.timedelta(minutes=window[1])).isoformat()}
        if official_jump_race(race):
            prior_hold = previous_schedule if previous_schedule.get("status") == "SCOPE_HOLD" else {}
            schedule[rid] = {**prior_hold, **schedule[rid], "status": "SCOPE_HOLD"}
            schedule[rid].setdefault("scope_hold_reason", JUMP_SCOPE_REASON)
            out.append({"race_id": rid, "status": "SCOPE_HOLD",
                        "reason": schedule[rid]["scope_hold_reason"]})
            continue  # No registration/claim/recovery/dispatch for the jump lane.
        if venue in routing:
            schedule[rid].update(routing_basis='EXISTING_APPROVED_PLAN_FRESH_RESOLVER_REQUIRED',
                                 source_accepted=False)
        if plan.get('cohort'):
            try:
                sys.path.insert(0,str(root/'runtime'))
                from jra_race_day_registration import verify_registration
                record=json.loads((root/'runtime/jra_race_registrations'/race_date/(rid+'.json')).read_text())
                schedule[rid]['registration_reconciliation']=verify_registration(record,plan,race_id=rid,official_post=post)
                schedule[rid]['registered_intake']=True
            except (ValueError,OSError,KeyError,TypeError) as exc:
                schedule[rid]['status']='HOLD_PREREGISTRATION_INTEGRITY'
                out.append({'race_id':rid,'status':'HOLD_PREREGISTRATION_INTEGRITY','error':str(exc)[:300]})
                continue
        # Recovery reruns the SAME completed Resolver run at most once. The
        # durable claim precedes the API call; ambiguous sends are never resent.
        if rid in state and not list((root / "runtime/jra_formal_intents").glob(rid + "-LIVE-*.json")):
            failure = resolver_failure(root, rid)
            run = matched_resolver_run(rid, resolver_runs)
            deadline = (post - _dt.timedelta(minutes=15))
            if failure and failure.get("retry_deadline"):
                deadline = min(deadline, _dt.datetime.fromisoformat(failure["retry_deadline"]))
            if (failure and failure.get('retryable') is True and run
                    and str(failure.get('workflow_run_id')) == str(run['databaseId'])
                    and run.get('status') == 'completed' and run.get('conclusion') == 'failure'
                    and int(run.get('attempt') or 1) < 2
                    and now + _dt.timedelta(seconds=time.monotonic()-tick_started) < deadline and publish is not None
                    and not state[rid].get('resolver_recovery_claim')):
                state[rid]['resolver_recovery_claim'] = {'workflow_run_id':str(run['databaseId']),
                    'claimed_at':now.isoformat(),'state':'CLAIMED_NOT_ACKNOWLEDGED'}
                state_path.write_text(json.dumps(state,ensure_ascii=False,sort_keys=True,indent=1)+'\n')
                try:
                    publish()
                except Exception as exc:
                    # Known no-send; a future tick may publish the claim again.
                    state[rid].pop('resolver_recovery_claim',None)
                    out.append({'race_id':rid,'status':'RECOVERY_CLAIM_PUBLISH_FAILED_NO_SEND','error':str(exc)[:200]})
                    continue
                if now + _dt.timedelta(seconds=time.monotonic()-tick_started) >= deadline:
                    state[rid]['resolver_recovery_claim']['state']='DEADLINE_EXCEEDED_NO_SEND'
                    out.append({'race_id':rid,'status':'RESOLVER_DEADLINE_EXCEEDED'})
                    continue
                try:
                    (retry_resolver or _gh_retry_resolver)(root, run['databaseId'])
                    state[rid]['resolver_recovery_claim']['state']='ACKNOWLEDGED'
                except Exception as exc:
                    state[rid]['resolver_recovery_claim']['state']='HOLD_AMBIGUOUS_NO_AUTOMATIC_RETRY'
                    state[rid]['resolver_recovery_claim']['error']=str(exc)[:200]
                out.append({'race_id':rid,'status':'RESOLVER_RECOVERY_REQUESTED'})
                continue
        # Only a failure known to precede the dispatch call may be retried.
        # An ambiguous acknowledgement retains the existing no-resend hold.
        known_no_send = (state.get(rid) or {}).get('dispatch_state') == 'CLAIM_PUBLISH_FAILED_NO_SEND'
        if (rid in state and not known_no_send) or list((root / "runtime" / "jra_formal_intents").glob(rid + "-LIVE-*.json")):
            out.append({"race_id": rid, "status": "ALREADY_DISPATCHED"})
            continue
        decision = due(post, now+_dt.timedelta(seconds=time.monotonic()-tick_started), window)
        if decision == "DISPATCH":
            if dispatch is None and publish is None:
                raise ValueError('DURABLE_DISPATCH_PUBLISH_REQUIRED')
            if publish is not None:
                state[rid]={**state.get(rid,{}),'claimed_at':now.isoformat(),'post':post.isoformat(),
                            'profile':PROFILE,'dispatch_state':'CLAIMED_NOT_ACKNOWLEDGED',
                            'dispatch_claim_token':uuid.uuid4().hex,
                            'cohort_sha256':(plan.get('cohort') or {}).get('sha256')}
                claim_token=state[rid]['dispatch_claim_token']
                schedule_path.write_text(json.dumps(schedule,ensure_ascii=False,sort_keys=True,indent=1)+'\n')
                state_path.write_text(json.dumps(state,ensure_ascii=False,sort_keys=True,indent=1)+'\n')
                try:
                    write_status(root,race_date,now,schedule,state)
                    publish()  # The claim must exist on main BEFORE the API call.
                    merged=json.loads(state_path.read_text())
                    state.clear();state.update(merged)
                except Exception as exc:
                    state[rid]['dispatch_state']='CLAIM_PUBLISH_FAILED_NO_SEND'
                    state[rid]['first_failure']={'stage':'CLAIM_PUBLICATION','error':str(exc)[:300]}
                    out.append({'race_id':rid,'status':'CLAIM_PUBLISH_FAILED_NO_SEND'})
                    continue
                cell=state.get(rid) or {}
                if (cell.get('dispatched_at') or cell.get('dispatch_state')!='CLAIMED_NOT_ACKNOWLEDGED'
                        or cell.get('dispatch_claim_token')!=claim_token
                        or list((root/'runtime/jra_formal_intents').glob(rid+'-LIVE-*.json'))):
                    out.append({'race_id':rid,'status':'ALREADY_DISPATCHED'})
                    continue
            # Publication and other venue acquisition consume real time. A
            # durable claim never authorizes a send after its existing window.
            dispatch_at=now+_dt.timedelta(seconds=time.monotonic()-tick_started)
            if due(post,dispatch_at,window)!='DISPATCH':
                if publish is not None:
                    state[rid].update(dispatch_state='MISSED_WINDOW',temporal_eligible=False,
                                      retry_eligible=False,reconciled_at=dispatch_at.isoformat())
                out.append({'race_id':rid,'status':'MISSED_WINDOW'})
                continue
            try:
                acknowledgement=(dispatch or _gh_dispatch)(venue, race_no, race_date, run_count)
            except Exception as exc:
                # One resolver/API failure must not prevent other due races.
                out.append({"race_id":rid,"status":"DISPATCH_FAILED",
                            "error":type(exc).__name__+":"+str(exc)[:200]})
                if publish is not None:
                    state[rid]['dispatch_state']='HOLD_AMBIGUOUS_DISPATCH_NO_AUTOMATIC_RETRY'
                    state[rid]['first_failure']={'stage':'INTENT_WORKFLOW_DISPATCH',
                        'observed_at':now.isoformat(),'error':str(exc)[:300],
                        'returncode':getattr(exc,'returncode',None),
                        'response':str(getattr(exc,'stderr','') or '')[:500]}
                continue
            state[rid] = {**state.get(rid,{}),"dispatched_at": now.isoformat(), "post": post.isoformat(),
                          "profile": PROFILE,'dispatch_state':'DISPATCH_ACKNOWLEDGED',
                          'acknowledgement':acknowledgement}
        out.append({"race_id": rid, "post": post.isoformat(), "status": decision, "title": race.get("title")})
    schedule_path.write_text(json.dumps(schedule, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    state_path.write_text(json.dumps(state, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    write_status(root, race_date, now, schedule, state)
    return out


# --------------------------------------------------------------- status index
def _blocked_cells(gap: dict) -> list[str]:
    rows = ((gap.get("base_index_coverage_diagnostic") or {}).get("rows") or [])
    per: dict[str, list[str]] = {}
    for x in rows:
        if x.get("status") == "BLOCKED":
            per.setdefault(str(x.get("runner_id")), []).append(f"{x.get('index_id')}({x.get('profile')})")
    return [f"{rid}番:{'/'.join(v)}" for rid, v in sorted(per.items(), key=lambda z: int(z[0]) if z[0].isdigit() else 99)]



def _result_original_paths(rid):
    return {'final':'runtime/final_artifacts/'+rid+'.json',
            'result':'runtime/results/'+rid+'.json',
            'review':'runtime/reviews_auto/'+rid+'-AUTO.json',
            'learning':'runtime/learning_states/'+rid+'.json'}


def _result_signature_readback(root, rid, final, result, envelope, envelope_path,
                               review, learning, verification_report):
    """Bind an unsigned audit reference to originals, then run existing verifiers.

    Audit PASS flags are never authority. The status contains a fresh local
    verification receipt; SOURCE, prediction and signed originals stay untouched.
    """
    import hashlib
    from jra_presentation import archived_trust, _receipt, digest
    from jra_delivery import verify_signed_final
    from jra_production_postresult import settle_final
    from post_result_learning import build_post_result_review, build_learning_state
    proof={'profile':'KM-JRA-RESULT-SIGNATURE-READBACK-v1','performed':False,
        'verified':False,'status':'BLOCKED','source_report_is_trust_root':False,
        'source_report_path':verification_report['path'],
        'source_report_sha256':verification_report['sha256'],
        'verifier':'EXISTING_ARCHIVED_KEY_PIN_AND_ED25519',
        'verifier_code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope':'FINAL_RESULT_SIGNATURES_AND_DETERMINISTIC_REVIEW_STATE_REBUILD',
        'observation_time_source':'PARENT_STATUS_GENERATED_AT',
        'production_numeric_learning_consumption':'NOT_ESTABLISHED'}
    try:
        report=verification_report['body']
        rows=[r for r in report['rows'] if r.get('race_id')==rid]
        if len(rows)!=1:raise ValueError('AUDIT_RACE_REFERENCE_NOT_UNIQUE')
        row=rows[0]
        paths=_result_original_paths(rid)
        hashes={}
        parsed={}
        snapshots={}
        supplied={'final':final,'result':result,'review':review,'learning':learning}
        for kind,relative in paths.items():
            matching=[v for k,v in report['input_manifest'].items()
                      if k==relative or k.endswith('/'+relative)]
            path=root/relative
            raw=path.read_bytes()
            value=json.loads(raw)
            if digest(value)!=digest(supplied[kind]):raise ValueError('STALE_PARSED_BODY:'+kind)
            actual=hashlib.sha256(raw).hexdigest()
            if len(matching)!=1 or matching[0]!=actual:
                raise ValueError('AUDIT_ORIGINAL_FILE_MISMATCH:'+kind)
            snapshots[path]=raw
            parsed[kind]=value
            hashes[kind+'_file_sha256']=actual
        envelope_raw=envelope_path.read_bytes()
        parsed_envelope=json.loads(envelope_raw)
        if digest(parsed_envelope)!=digest(envelope):raise ValueError('STALE_PARSED_BODY:receipt')
        snapshots[envelope_path]=envelope_raw
        envelope_file_sha=hashlib.sha256(envelope_raw).hexdigest()
        reference_path=row.get('result_receipt_path')
        declared_envelope_sha=(report['input_manifest'].get(reference_path)
                               if isinstance(reference_path,str) else None)
        envelope_identity='UNKNOWN'
        if declared_envelope_sha is not None:
            if declared_envelope_sha!=envelope_file_sha:
                raise ValueError('AUDIT_ORIGINAL_RECEIPT_FILE_MISMATCH')
            envelope_identity='MATCH'
        final,result,review,learning=(parsed[k] for k in ('final','result','review','learning'))
        envelope=parsed_envelope
        if (row.get('result_request_sha256')!=digest(result) or
                row.get('result_receipt_sha256')!=envelope.get('receipt_sha256')):
            raise ValueError('AUDIT_ORIGINAL_RESULT_REFERENCE_MISMATCH')
        health,contract=archived_trust(final,root=root)
        proof['performed']=True
        verify_signed_final(final,health,contract)
        receipt=_receipt(envelope,health['receipt_signer'],rid,'RESULT')
        refs=result.get('frozen_prediction_ref') or {}
        if (receipt['artifact_sha256']!=digest(result) or
                refs.get('immutable_final_sha256')!=final['sha256'] or
                refs.get('final_receipt_sha256')!=final['final_receipt_sha256']):
            raise ValueError('SIGNED_RESULT_FINAL_REFERENCE_MISMATCH')
        final_time=_dt.datetime.fromisoformat(final['final_receipt']['receipt']['timestamp'].replace('Z','+00:00'))
        result_time=_dt.datetime.fromisoformat(receipt['timestamp'].replace('Z','+00:00'))
        post=_dt.datetime.fromisoformat(final['scheduled_post_at'])
        if not (final_time.tzinfo and result_time.tzinfo and post.tzinfo and final_time<post<=result_time):
            raise ValueError('SIGNED_RESULT_FINAL_CLOCK_MISMATCH')
        rebuilt=settle_final(final,result['official_result'])
        original=result['settlement']
        aliases={'actual_purchase','actual_purchase_pfs','capital_exposure_class','recommendation_pfs'}
        if (set(original)-set(rebuilt) or set(rebuilt)-set(original)-aliases or
                any(rebuilt.get(k)!=v for k,v in original.items())):
            raise ValueError('FROZEN_SETTLEMENT_REBUILD_MISMATCH')
        rebuilt_review=build_post_result_review(result,final,
            review_semantics=review.get('review_semantics','LEGACY'))
        if digest(rebuilt_review)!=digest(review):raise ValueError('RESULT_REVIEW_REBUILD_MISMATCH')
        if digest(build_learning_state(rebuilt_review,effective_time=learning['effective_time']))!=digest(learning):
            raise ValueError('RESULT_LEARNING_REBUILD_MISMATCH')
        if any(path.read_bytes()!=raw for path,raw in snapshots.items()):
            raise ValueError('ORIGINAL_BYTES_CHANGED_DURING_VERIFICATION')
        proof.update(status='VERIFIED',verified=True,**hashes,
            result_receipt_path=envelope_path.relative_to(root).as_posix(),
            result_receipt_file_sha256=envelope_file_sha,
            envelope_reference_byte_identity=envelope_identity,
            result_receipt_sha256=envelope['receipt_sha256'],signer_key_id=envelope['signer_key_id'],
            final_sha256=final['sha256'],
            final_receipt_sha256=final['final_receipt_sha256'],
            result_request_sha256=digest(result),final_signature_verified=True,
            result_signature_verified=True,settlement_old_fields_exact=True,
            review_exact_rebuild=True,learning_state_exact_rebuild=True)
    except Exception as exc:
        proof.update(status='FAILED' if proof['performed'] else 'BLOCKED',
                     first_blocker=type(exc).__name__+':'+str(exc)[:180])
    proof['sha256']=digest(proof)
    return proof


def _load_result_verification_report(root, race_date):
    path=root/'runtime/jra_race_day_status'/(race_date+'.result-verification.json')
    if not path.is_file():return None
    import hashlib
    raw=None
    try:
        raw=path.read_bytes()
        body=json.loads(raw)
        if (not isinstance(body,dict) or not isinstance(body.get('rows'),list) or
                any(not isinstance(r,dict) for r in body['rows'])):
            raise ValueError('RESULT_VERIFICATION_REPORT_ROWS_REQUIRED')
        return {'path':path.relative_to(root).as_posix(),
                'sha256':hashlib.sha256(raw).hexdigest(),'body':body}
    except (OSError,ValueError,TypeError) as exc:
        return {'path':path.relative_to(root).as_posix(),
                'sha256':hashlib.sha256(raw).hexdigest() if raw is not None else None,
                'error':type(exc).__name__+':'+str(exc)[:180]}


def _stored_result_verification_reference(root, rid, phase, envelope_path, envelope, result):
    """Use the validated execution-store checkpoint as an unsigned reference."""
    import hashlib
    from jra_presentation import digest

    files=phase['manifest']['files']
    if 'result_request.json' not in files:
        return None
    raw_request=(phase['run_dir']/'result_request.json').read_bytes()
    result_digest=digest(result)
    if (hashlib.sha256(raw_request).hexdigest()!=files['result_request.json']['sha256'] or
            digest(json.loads(raw_request))!=result_digest):
        return None
    envelope_relative=envelope_path.relative_to(root).as_posix()
    originals={p:hashlib.sha256((root/p).read_bytes()).hexdigest() for p in _result_original_paths(rid).values()}
    originals[envelope_relative]=files[envelope_path.name]['sha256']
    return {'path':(phase['run_dir']/'manifest.json').relative_to(root).as_posix(),
            'sha256':phase['latest']['manifest_sha256'],
            'body':{'input_manifest':originals,'rows':[{'race_id':rid,'result_request_sha256':result_digest,
                'result_receipt_sha256':envelope['receipt_sha256'],'result_receipt_path':envelope_relative}]}}


def _post_result_evidence(root, rid, eids, *, final=None, result=None, terminal=None, verification_report=None,
                          verify_from_store=False):
    """Describe storage separately from an explicitly referenced signature readback.

    The legacy scheduler enum is retained separately. A file's presence must
    not become a claim of verified RESULT, actual Learning use or full closure.
    """
    from post_result_learning import _sha
    from execution_store import resolve_phase

    def record(relative):
        path=root/relative
        info={'path':relative,'present':path.is_file(),'self_hash_valid':False,'race_bound':False}
        value={}
        if info['present']:
            try:
                value=json.loads(path.read_text())
                if not isinstance(value,dict):raise ValueError('RECORD_NOT_OBJECT')
                info['self_hash_valid']=bool(value.get('sha256') and
                    value['sha256']==_sha({k:v for k,v in value.items() if k!='sha256'}))
                info['race_bound']=value.get('race_id')==rid
            except (OSError,ValueError,TypeError) as exc:
                info['read_error']=type(exc).__name__
                value={}
        return value,info

    review,ri=record('runtime/reviews_auto/'+rid+'-AUTO.json')
    learning,li=record('runtime/learning_states/'+rid+'.json')
    capital=review.get('capital') if isinstance(review.get('capital'),dict) else {}
    settlement=(result or {}).get('settlement') or {}
    frozen_refs=(result or {}).get('frozen_prediction_ref') or {}
    review_bound=bool(final and result and ri['self_hash_valid'] and ri['race_bound'] and
        final.get('race_id')==rid and result.get('race_id')==rid and
        isinstance(final.get('sha256'),str) and len(final['sha256'])==64 and
        isinstance(final.get('final_receipt_sha256'),str) and len(final['final_receipt_sha256'])==64 and
        frozen_refs.get('immutable_final_sha256')==final['sha256'] and
        frozen_refs.get('final_receipt_sha256')==final['final_receipt_sha256'] and
        isinstance((result.get('official_result') or {}).get('top3'),list) and
        len(result['official_result']['top3'])==3 and
        all(k in capital for k in ('investment','return')) and
        review.get('immutable_final_artifact_sha256')==final.get('sha256') and
        review.get('final_receipt_sha256')==final.get('final_receipt_sha256') and
        review.get('official_top3')==(result.get('official_result') or {}).get('top3') and
        all(capital.get(a)==settlement.get(b)
            for a,b in (('investment','total_investment'),('return','total_payout'))) and
        (capital.get('refund') or 0)==(settlement.get('refund') or 0))
    ri['result_and_final_bound']=review_bound
    learning_bound=bool(review_bound and li['self_hash_valid'] and li['race_bound'] and
                        learning.get('source_review_sha256')==review.get('sha256'))
    li.update(review_bound=learning_bound,state_id=learning.get('state_id'),
              sha256=learning.get('sha256'),effective_time=learning.get('effective_time'),
              consumption='NOT_ESTABLISHED_BY_STORAGE')
    receipts=[]
    signature_readback=None
    for eid in eids or [rid+'-LIVE-R1']:
        try:
            phase=resolve_phase(eid,'RESULT',root=root/'runtime/executions')
            if not phase:continue
            envelope_path=phase['run_dir']/'result_receipt_envelope.json'
            if envelope_path.name not in phase['manifest']['files']:continue
            envelope=json.loads(envelope_path.read_text())
            if not isinstance(envelope,dict):raise ValueError('RECEIPT_ENVELOPE_NOT_OBJECT')
            receipt=envelope.get('receipt') or {}
            if not isinstance(receipt,dict):raise ValueError('RECEIPT_NOT_OBJECT')
            bound=bool(result and result.get('race_id')==rid and receipt.get('race_id')==rid and receipt.get('phase')=='RESULT' and
                receipt.get('status')=='PASS' and envelope.get('receipt_sha256')==_sha(receipt) and
                receipt.get('artifact_sha256')==_sha(result))
            receipts.append({'path':envelope_path.relative_to(root).as_posix(),
                'stored_manifest_verified':True,'request_payload_bound':bound,
                'receipt_sha256':envelope.get('receipt_sha256'),
                'signature_present':bool(envelope.get('signature')),
                'signature_validation':'NOT_PERFORMED_BY_STATUS_RENDERER'})
            reference=None
            if (verification_report and not verification_report.get('error') and
                    any(r.get('race_id')==rid and r.get('result_receipt_sha256')==envelope.get('receipt_sha256')
                        for r in verification_report['body']['rows'])):
                reference=verification_report
            elif verify_from_store and bound and learning_bound:
                reference=_stored_result_verification_reference(root,rid,phase,envelope_path,envelope,result)
            if reference:
                checked=_result_signature_readback(root,rid,final,result,envelope,
                    envelope_path,review,learning,reference)
                if signature_readback is None or checked['verified']:
                    signature_readback=checked
                receipts[-1]['signature_validation']=checked['status']
        except (OSError,ValueError,KeyError,TypeError) as exc:
            receipts.append({'execution_id':eid,'storage_error':type(exc).__name__+':'+str(exc)[:120],
                             'request_payload_bound':False})
    if (signature_readback is None and verification_report and
            not verification_report.get('error') and
            any(r.get('race_id')==rid for r in verification_report['body']['rows'])):
        signature_readback={'profile':'KM-JRA-RESULT-SIGNATURE-READBACK-v1',
            'performed':False,'verified':False,'status':'BLOCKED',
            'source_report_path':verification_report['path'],
            'source_report_sha256':verification_report['sha256'],
            'source_report_is_trust_root':False,
            'first_blocker':'AUDIT_RESULT_RECEIPT_MATCH_NOT_ESTABLISHED',
            'production_numeric_learning_consumption':'NOT_ESTABLISHED'}
        signature_readback['sha256']=_sha(signature_readback)
    zero_records=[]
    if terminal:
        for eid in eids:
            zero,zi=record('runtime/jra_no_bet_learning/'+eid+'.json')
            if not zi['present']:continue
            zi['decision_bound']=bool(zi['self_hash_valid'] and zi['race_bound'] and terminal.get('race_id')==rid and
                terminal.get('sha256')==_sha({k:v for k,v in terminal.items() if k!='sha256'}) and
                zero.get('decision_lineage_sha256')==terminal.get('sha256') and
                zero.get('signed_pre_race_source_receipt_sha256')==terminal.get('signed_source_receipt_sha256') and
                zero.get('status')=='ZERO_EXPOSURE_RESULT_RECORDED' and zero.get('investment')==0 and
                zero.get('payout')==0 and zero.get('pfs') is None and zero.get('production_effect')=='NONE')
            zi.update(status=zero.get('status'),pfs=zero.get('pfs'),
                      official_top3=zero.get('official_top3'),
                      official_result_acquired_at=zero.get('post_race_official_acquired_at'),
                      signature_or_oidc_validation='NOT_PERFORMED_BY_STATUS_RENDERER')
            zero_records.append(zi)
    zero_bound=any(z.get('decision_bound') for z in zero_records)
    storage=('ZERO_EXPOSURE_RESULT_LEARNING_STORED' if zero_bound else
             'RESULT_REVIEW_LEARNING_STORED' if learning_bound else
             'RESULT_REQUEST_STORED' if result is not None else 'POSTRESULT_NOT_RECORDED')
    evidence={'storage_state':storage,'result_request_present':result is not None,
        'review':ri,'learning':li,'review_learning_bound':learning_bound,
        'stored_result_receipts':receipts,'zero_exposure_records':zero_records,
        'zero_exposure_result_learning_bound':zero_bound,
        'evidence_scope':'CANONICAL_STORAGE_SELF_HASH_AND_BINDING_ONLY',
        'signature_validation_performed':False,'production_closed_loop_claim':'NOT_ESTABLISHED_BY_STORAGE_AUDIT'}
    if signature_readback is not None:
        evidence.update(signature_validation_performed=(signature_readback.get('verified') is True
                                                       and signature_readback.get('status')=='VERIFIED'),
            signature_verification_receipt=signature_readback,
            signed_result_final_verified=signature_readback['verified'])
    return evidence



def _count_verified_final_signatures(root: Path, race_ids) -> int:
    """Independent FINAL signature check with the existing verifier (read-only)."""
    try:
        from jra_production_postresult import verify_archived_final_signature
    except ImportError:
        try:
            from runtime.jra_production_postresult import verify_archived_final_signature
        except ImportError:
            return 0
    n = 0
    for rid in race_ids:
        p = root / 'runtime/final_artifacts' / f'{rid}.json'
        if not p.exists():
            continue
        try:
            verify_archived_final_signature(json.loads(p.read_text()), root=root, race_id=rid)
            n += 1
        except Exception:
            pass
    return n


def _count_shadow_learning_consumers(root: Path, race_ids) -> int:
    n = 0
    for rid in race_ids:
        p = root / 'runtime/role_rescue_shadow' / f'{rid}.json'
        try:
            if p.exists() and (json.loads(p.read_text()).get('learning_intake') or {}).get('accepted'):
                n += 1
        except Exception:
            pass
    return n

def race_status(root: Path, rid: str, sched: dict, state: dict, now: _dt.datetime, *, verification_report=None,
                verify_from_store=False) -> dict:
    row = {"race_id": rid, "post": sched.get("post"), "title": sched.get("title"),
           "venue": sched.get("venue"), "race_no": sched.get("race_no")}
    row["registered_intake"]=sched.get("registered_intake",False)
    if sched.get('scope_decision'):
        row['scope_decision']=sched['scope_decision']
        row['temporal_status']=sched.get('temporal_status')
        row['dispatch_eligibility']=sched.get('dispatch_eligibility')
    if sched.get('current_official_row_hold'):
        row['current_official_row_hold']=sched['current_official_row_hold']
    if sched.get('routing_basis')=='EXISTING_APPROVED_PLAN_FRESH_RESOLVER_REQUIRED':
        row.update(routing_basis=sched['routing_basis'],fresh_source_accepted=False,
                   plan_registration_verified=row['registered_intake'],registered_intake=False)
    if sched.get('source_fault'):
        row['official_navigation_failure']=sched['source_fault']
        row['source_failure_first_observed_at']=sched.get('first_observed_at')
    intents = sorted(glob.glob(str(root / "runtime" / "jra_formal_intents" / (rid + "-LIVE-*.json"))))
    final_p = root / "runtime" / "final_artifacts" / (rid + ".json")
    result_p = root / "runtime" / "results" / (rid + ".json")
    eids = sorted(set([Path(p).stem for p in intents] +
                       [p.stem for p in (root/'runtime/exact_gaps').glob(rid+'-LIVE-*.json')]))
    no_bet = [p for e in eids for p in glob.glob(str(root / "runtime" / "jra_no_bet_terminals" / (e + ".json")))]
    gaps = [p for e in eids for p in glob.glob(str(root / "runtime" / "exact_gaps" / (e + ".json")))]
    navigation_advisory=bool(sched.get('source_fault') and str(sched.get('status') or '').startswith(
        ('OFFICIAL_CALENDAR_UNAVAILABLE','OFFICIAL_CARD_UNAVAILABLE')))
    if sched.get('status') and (not navigation_advisory or (not final_p.exists() and not no_bet)):
        row['state']=sched['status']
        return row
    if final_p.exists():
        final = json.loads(final_p.read_text(encoding="utf-8"))
        res = None
        row["state"] = "FINAL"
        row["final_receipt_sha256"] = final.get("final_receipt_sha256")
        row["immutable_final_sha256"] = final.get("sha256")
        row["actual_numerical_calculation"]=(final.get("final_prediction_package") or {}).get("actual_numerical_calculation")
        row["krs_actual_run_count"]=((final.get("krs_run_receipt") or {}).get("receipt") or {}).get("actual_run_count")
        delivery=root/"runtime/jra_delivery"/rid/"availability_receipt.json"
        row["canonical_availability_verified_before_post"]=False
        row["user_delivery_verified"]=False
        if delivery.exists():
            proof=json.loads(delivery.read_text())
            from jra_production_postresult import _sha
            if (proof.get("sha256")!=_sha({k:v for k,v in proof.items() if k!="sha256"})
                    or proof.get("final_sha256")!=final.get("sha256")):
                raise ValueError("JRA_DELIVERY_STATUS_PROOF_INVALID")
            row["canonical_availability_verified_before_post"]=proof.get("availability_verified_before_post") is True
            row["availability_receipt"]=delivery.relative_to(root).as_posix()
            # Canonical publication never proves that a human received the tickets.
            row["user_received_at"]=None
        try:
            from jra_ticket_tree_renderer import render_ticket_tree
            tree = render_ticket_tree(final)
            row["ticket_tree"] = tree["text"]
            row["ticket_count"] = tree["ticket_count"]
            row["total_investment"] = tree["total_investment"]
        except Exception as exc:
            row["ticket_tree_error"] = type(exc).__name__ + ":" + str(exc)
        try:
            sys.path.insert(0, str(root / "runtime"))
            from jra_aki_reference import aki_reference
            ref = aki_reference(root, rid)
            if ref:
                row["aki_reference"] = ref
        except Exception as exc:
            row["aki_reference_error"] = type(exc).__name__ + ":" + str(exc)
        if result_p.exists():
            res = json.loads(result_p.read_text(encoding="utf-8"))
            st = res.get("settlement") or {}
            row["state"] = ("SETTLED_SIGNED_RESULT_LEARNED"
                            if (root / "runtime" / "learning_states" / (rid + ".json")).exists() else "SETTLED")
            row["official_top3"] = (res.get("official_result") or {}).get("top3")
            # Display exactly the RESULT-owned virtual PFS and winning tickets.
            # Do not silently recompute, drop the winning selection, or imply an actual bet.
            row["settlement"] = {k: st.get(k) for k in (
                "pfs_authority", "pfs", "total_investment", "total_payout",
                "profit_loss", "winning_tickets", "actual_purchase_status",
                "actual_pfs_status",
            )}
        if res is not None:
            row['post_result_evidence']=_post_result_evidence(root,rid,eids,final=final,result=res,
                verification_report=verification_report,verify_from_store=verify_from_store)
            row['scheduler_state_scope']='LEGACY_COMPATIBILITY_ENUM; NOT_SIGNATURE_OR_CLOSED_LOOP_PROOF'
            row['display_state']=row['post_result_evidence']['storage_state']
    elif no_bet:
        row["state"] = "EVIDENCE_NO_BET"
        row["no_bet_terminal"] = Path(no_bet[-1]).relative_to(root).as_posix()
        terminal = json.loads(Path(no_bet[-1]).read_text(encoding="utf-8"))
        if terminal.get("profile") == "KM-JRA-PRODUCTION-AKI-SELECTION-NO-BET-TERMINAL-v1-20261012":
            row["state"] = ("AKI_NO_BET" if terminal.get("lineage") == "LIVE"
                            else "AKI_NO_BET_HISTORICAL")
            row["first_blocked_stage"] = terminal.get("first_blocked_stage")
            row["decision_reason"] = terminal.get("decision_reason")
            diagnostic = ((terminal.get("failure_report") or {}).get("aki_selection_failure") or {}).get("diagnostic") or {}
            row["aki_selection_failure"] = {k: diagnostic.get(k) for k in
                                              ("code", "empty_columns", "columns", "triggers", "selection_ledger")}
            if terminal.get("decision_reason") == "AKI_SELECTED_HEAD_WITHOUT_MATERIAL_PAIR":
                # Owner 2026-12-07 decision 12: recorded as 見送り (NO_BET, zero exposure), not a stop.
                row["aki_selection_failure"]["heads_without_material_pair"] = diagnostic.get("heads_without_material_pair")
                row["decision_label_ja"] = "見送り（AKI が W に選んだ頭に組の証拠が無い・0点0円）"
            row["ticket_count"] = 0
            row["total_investment"] = 0
        if gaps:
            gap = json.loads(Path(gaps[-1]).read_text(encoding="utf-8"))
            row["full20"] = f"{gap.get('verified_full_index_count')}/{gap.get('required_index_count')}"
            row["unclosed_cells"] = _blocked_cells(gap)
        row['post_result_evidence']=_post_result_evidence(root,rid,eids,terminal=terminal)
        row['display_state']=row['state']
        if row['post_result_evidence']['zero_exposure_result_learning_bound']:
            row['display_state']+=' / ZERO_EXPOSURE_RESULT_RECORDED'
    elif gaps:
        gap = json.loads(Path(gaps[-1]).read_text(encoding="utf-8"))
        failure = gap.get('formal_execution_failure')
        if failure:
            if failure.get('failure_owner') == 'JRA_OFFICIAL_RACE_RESOLVER':
                if intents:
                    # A successful retry has crossed the Intent boundary; an
                    # older resolver failure cannot own its Formal status.
                    row.update(state='DISPATCHED_RUNNING',awaiting_stage='SIGNED_SOURCE_OR_FORMAL')
                    return row
                row.update({k: failure.get(k) for k in ('workflow_run_id','execution_id',
                    'first_failed_stage','failure_owner','exception_class','retryable','retry_deadline',
                    'last_attempt_at','terminal_state','status_updated_at')})
                deadline = failure.get('retry_deadline')
                eligible = bool(deadline and now < _dt.datetime.fromisoformat(deadline))
                terminal = ('RESOLVER_FAILED_TIME_UNRESOLVED' if deadline is None else
                            'RESOLVER_FAILED' if eligible else 'RESOLVER_DEADLINE_EXCEEDED')
                row.update(state=terminal,
                           temporal_eligibility=eligible, execution_error=failure.get('error'))
                row['terminal_state']=row['state']
                return row
            row.update(state='FORMAL_FAILED', first_blocked_stage=failure['first_failed_stage'],
                       execution_error=failure.get('error'), formal_run_id=failure['run_id'],
                       formal_run_url=failure.get('run_url'),
                       formal_conclusion=failure.get('conclusion'),
                       formal_exit_code=failure.get('exit_code'))
            return row
        row["state"] = "PRODUCTION_BLOCKED"
        error=gap.get("auto_handoff_error")
        stage=gap.get("first_blocked_stage") or (gap.get("production_blocker_classification") or {}).get("first_actual_blocked_stage")
        if error:
            stage=stage or ("PRODUCTION_AKI_COLUMN_SELECTION" if str(error).startswith("AKI_") else "PRODUCTION_AUTO_HANDOFF")
            row["execution_error"]=error
        elif gap.get("production_full_pipeline_ready") is True:
            row["state"]="DISPATCHED_RUNNING"
            row["awaiting_stage"]="EXTERNAL_FORMAL_FINAL"
        row["first_blocked_stage"] = stage
        if "STATIC_FREEZE_AFTER_PREDICTION_CUTOFF" in str(gap.get("static_owner_executable_error") or ""):
            # Display-only: the stored gap/blocker artifacts are not rewritten.
            row["blocked_cause"] = "STATIC_FREEZE_AFTER_PREDICTION_CUTOFF"
            row["blocked_cause_ja"] = "締切超過（Static確定が予測締切後になるため停止。Static Ownerの欠陥ではない）"
        row["full20"] = f"{gap.get('verified_full_index_count')}/{gap.get('required_index_count')}"
        row["unclosed_cells"] = _blocked_cells(gap)
        if (error == 'AKI_SELECTED_HEAD_WITHOUT_MATERIAL_PAIR'
                and gap.get('production_full_numerical_ready') is True):
            from jra_practical_candidate_forecast import read_saved_forecast_reference

            row['full20_diagnostic_path'] = Path(gaps[-1]).relative_to(root).as_posix()
            reference = read_saved_forecast_reference(root, rid, sched.get('post'), gap, now)
            if reference is not None:
                row['paper_reference'] = reference
    elif eids or rid in state:
        row["state"] = "DISPATCHED_RUNNING"
        row["dispatched_at"] = (state.get(rid) or {}).get("dispatched_at")
        cell=state.get(rid) or {}
        if cell.get('claimed_at') and not cell.get('dispatched_at') and not eids:
            row['state']=cell.get('dispatch_state','CLAIMED_NOT_ACKNOWLEDGED')
            row['first_failure']=cell.get('first_failure')
    else:
        post = _dt.datetime.fromisoformat(sched["post"]) if sched.get("post") else None
        close = _dt.datetime.fromisoformat(sched["dispatch_window_close"]) if sched.get("dispatch_window_close") else None
        row["state"] = ("MISSED_WINDOW" if close and now > close else "WAITING")
        row["dispatch_window_open"] = sched.get("dispatch_window_open")
    return row


def resolver_failure(root, rid):
    records = []
    for p in (root/'runtime/exact_gaps').glob(rid+'-LIVE-*.json'):
        try:
            f = json.loads(p.read_text()).get('formal_execution_failure') or {}
            if f.get('race_id') == rid and f.get('failure_owner') == 'JRA_OFFICIAL_RACE_RESOLVER':
                int(f['workflow_run_id']); int(f.get('run_attempt') or 1)
                if f.get('retry_deadline'):
                    parsed = _dt.datetime.fromisoformat(f['retry_deadline'])
                    if parsed.tzinfo is None:continue
                records.append(f)
        except (OSError,ValueError,TypeError,KeyError):
            continue
    return max(records,key=lambda x:(int(x['workflow_run_id']),int(x.get('run_attempt') or 1))) if records else None


def observed_resolver_runs(root):
    import os
    if not os.environ.get('GH_TOKEN') and not os.environ.get('GITHUB_TOKEN'):
        return []
    try:
        result = subprocess.run(['gh','run','list','--workflow','km-jra-race-intent-resolver.yml',
            '--branch','main','--limit','100','--json',
            'databaseId,displayTitle,status,conclusion,url,headSha,attempt,createdAt'],
            cwd=root,check=True,capture_output=True,text=True,timeout=15)
        return json.loads(result.stdout)
    except (OSError,subprocess.SubprocessError,ValueError):
        return []


def matched_resolver_run(rid, runs):
    # Titles from this workflow contain the exact venue, date and race number.
    # Never correlate by R number alone, substring, dispatch time or list order.
    parts=rid.split('-')
    vid,date,number=parts[2],parts[3],int(parts[4][1:])
    name=next((n for _,(v,n) in VENUES.items() if v==vid),None)
    day=_dt.datetime.strptime(date,'%Y%m%d').date().isoformat()
    titles={f'JRA intent {v} {day} R{n}' for v in (name,vid) for n in (str(number),f'{number:02d}')}
    matches=[]
    for r in runs:
        if r.get('displayTitle') in titles:
            matches.append(r)
            continue
        implicit={f'JRA intent {v} {d} R{n}' for v in (name,vid) for d in ('','today')
                  for n in (str(number),f'{number:02d}')}
        if r.get('displayTitle') in implicit and r.get('createdAt'):
            try:
                created=_dt.datetime.fromisoformat(r['createdAt'].replace('Z','+00:00'))
                if created.tzinfo is not None and created.astimezone(JST).date().isoformat()==day:
                    matches.append(r)
            except (ValueError,TypeError):
                continue
    return max(matches,key=lambda x:int(x['databaseId'])) if matches else None


def reconcile_resolver_run_status(root, row, runs, now):
    if row.get('state') not in {'DISPATCHED_RUNNING','RESOLVER_FAILED','RESOLVER_DEADLINE_EXCEEDED','RESOLVER_FAILED_TIME_UNRESOLVED'}:
        return
    if list((root/'runtime/jra_formal_intents').glob(row['race_id']+'-LIVE-*.json')):
        return  # A completed resolver does not own the downstream Formal state.
    run=matched_resolver_run(row['race_id'],runs)
    if not run:return
    row['workflow_run_id']=str(run['databaseId'])
    row['status_updated_at']=now.isoformat()
    if run.get('status') != 'completed':
        row.update(state='DISPATCHED_RUNNING',terminal_state=None)
    elif run.get('conclusion') in {'failure','timed_out','cancelled'}:
        deadline=_dt.datetime.fromisoformat(row['post'])-_dt.timedelta(minutes=15) if row.get('post') else None
        eligible=bool(deadline and now<deadline)
        row.update(state='RESOLVER_FAILED' if eligible else 'RESOLVER_DEADLINE_EXCEEDED',
                   temporal_eligibility=eligible, retry_deadline=deadline.isoformat() if deadline else None,
                   resolver_conclusion=run['conclusion'])
        row['terminal_state']=row['state']
        row.setdefault('first_failed_stage','INTENT_RESOLVER_WORKFLOW')
        row.setdefault('failure_owner','JRA_OFFICIAL_RACE_RESOLVER')
        row.setdefault('exception_class',None)  # No invented traceback from run conclusion.
        row.setdefault('retryable',False)
        row.setdefault('last_attempt_at',run.get('createdAt'))
        row.setdefault('execution_id',row['race_id']+'-LIVE-R1')
    elif run.get('conclusion') == 'success':
        # SUCCESS without a persisted intent is not a running Formal prediction.
        expired=bool(row.get('post') and now >= _dt.datetime.fromisoformat(row['post'])-_dt.timedelta(minutes=15))
        terminal='RESOLVER_DEADLINE_EXCEEDED' if expired else 'RESOLVER_COMPLETED_WITHOUT_INTENT'
        row.update(state=terminal,terminal_state=terminal,temporal_eligibility=not expired)


def _gh_retry_resolver(root, run_id):
    subprocess.run(['gh','run','rerun',str(int(run_id)),'--failed'],cwd=root,
                   check=True,capture_output=True,text=True,timeout=30)


def observed_formal_runs(root):
    """One bounded read per status refresh, including hard-killed Formal jobs."""
    import os
    if not os.environ.get('GH_TOKEN') and not os.environ.get('GITHUB_TOKEN'):
        return []
    try:
        result=subprocess.run(['gh','run','list','--workflow','km-formal-request-runner.yml',
            '--limit','100','--json','databaseId,displayTitle,status,conclusion,url,headSha'],
            cwd=root,check=True,capture_output=True,text=True,timeout=15)
        return json.loads(result.stdout)
    except (OSError,subprocess.SubprocessError,ValueError):
        return []  # Missing observation never becomes a fabricated failure.


def reconcile_formal_run_status(root, row, runs):
    if row.get('state')!='DISPATCHED_RUNNING':
        return
    matches=[]
    for run in runs:
        title=str(run.get('displayTitle') or '')
        path=title.removeprefix('JRA Formal ')
        if not path.startswith('runtime/requests/') or not path.endswith('.json'):
            continue
        target=(root/path).resolve()
        if not target.is_relative_to((root/'runtime/requests').resolve()) or not target.is_file():
            continue
        try:
            request=json.loads(target.read_text())
        except (OSError,ValueError):
            continue
        if request.get('family_id')=='JRA' and request.get('race_id')==row['race_id']:
            matches.append(run)
    if not matches:return
    latest=max(matches,key=lambda x:int(x['databaseId']))
    if latest.get('status')=='completed' and latest.get('conclusion') in ('failure','cancelled','timed_out'):
        row.update(state='FORMAL_FAILED',first_blocked_stage='EXTERNAL_FORMAL_WORKFLOW',
                   formal_run_id=str(latest['databaseId']),formal_run_url=latest.get('url'),
                   formal_conclusion=latest['conclusion'],formal_workflow_head_sha=latest.get('headSha'),
                   execution_error='CANONICAL_FORMAL_RUN_'+latest['conclusion'].upper(),
                   detailed_failure_stage_verified=False)


def observed_source_runs(root):
    """Read SOURCE completion even when it failed before checkpoint persistence."""
    import os
    if not os.environ.get('GH_TOKEN') and not os.environ.get('GITHUB_TOKEN'):
        return []
    try:
        result=subprocess.run(['gh','run','list','--workflow','km-jra-source-first-runner.yml',
            '--branch','main','--limit','100','--json',
            'databaseId,displayTitle,status,conclusion,url,headSha,attempt'],
            cwd=root,check=True,capture_output=True,text=True,timeout=15)
        return json.loads(result.stdout)
    except (OSError,subprocess.SubprocessError,ValueError):
        return []


def reconcile_source_run_status(root, row, runs, now):
    if row.get('state')!='DISPATCHED_RUNNING':
        return
    rid=row['race_id']
    # A materialized Formal request or numerical handoff is stronger than an
    # older SOURCE failure. FINAL/NO_BET were already protected by the state guard.
    if row.get('awaiting_stage')=='EXTERNAL_FORMAL_FINAL':
        return
    intents=list((root/'runtime/jra_formal_intents').glob(rid+'-LIVE-*.json'))
    if not intents:
        return
    import re
    def revision(path):
        match=re.fullmatch(re.escape(rid)+r'-LIVE-R(\d+)',path.stem)
        return int(match.group(1)) if match else -1
    execution=max(intents,key=revision).stem
    if (root/'runtime/requests'/f'{execution}-FORMAL.json').is_file():
        return
    expected='runtime/jra_source_requests/'+execution+'.json'
    target=(root/expected).resolve()
    if not target.is_relative_to((root/'runtime/jra_source_requests').resolve()):
        return
    try:
        request=json.loads(target.read_text())
    except (OSError,ValueError):
        return
    if not isinstance(request,dict) or (request.get('family_id'),request.get('race_id'),
                                        request.get('execution_id'))!=('JRA',rid,execution):
        return
    from execution_store import ExecutionStoreError, resolve_phase
    try:
        source=resolve_phase(execution,'SOURCE',root=root/'runtime/executions')
        if source is not None:
            from cryptography.exceptions import InvalidSignature
            from verify_source_envelope import verify
            name='source_receipt_envelope.json'
            if name not in source['manifest']['files']:
                raise ExecutionStoreError('SOURCE_CHECKPOINT_SIGNED_ENVELOPE_MISSING')
            try:
                verified=verify(source['run_dir']/name)
            except (InvalidSignature,ValueError) as exc:
                raise ExecutionStoreError('SOURCE_CHECKPOINT_RECEIPT_INVALID') from exc
            if (verified['valid'],verified['status'],verified['family'],verified['race_id'],
                    str(verified['github_run_id']))!=(True,'PASS','JRA',rid,source['latest']['run_id']):
                raise ExecutionStoreError('SOURCE_CHECKPOINT_RECEIPT_CONTEXT_MISMATCH')
    except (OSError,ExecutionStoreError) as exc:
        row.update(state='HOLD_CHECKPOINT_INTEGRITY',first_blocked_stage='SOURCE_CHECKPOINT_READBACK',
                   execution_id=execution,execution_error=str(exc),recommendation_pfs=None)
        return
    if source is not None:
        # Durable SOURCE supersedes a failed/stale child run. The elapsed
        # dispatch deadline proves the handoff is unclosed, not why it stopped.
        try:
            deadline=_dt.datetime.fromisoformat(request['external_dispatch_deadline_at'])
            cutoff=_dt.datetime.fromisoformat(request['prediction_cutoff'])
            post=_dt.datetime.fromisoformat(row['post'])
            expired=cutoff <= deadline < post and now >= deadline
        except (KeyError,TypeError,ValueError):
            expired=False
        if expired:
            row.update(state='FORMAL_FAILED',first_blocked_stage='SINGLE_ENTRY_SOURCE_TO_FORMAL_HANDOFF',
                execution_id=execution,execution_error='FORMAL_DISPATCH_DEADLINE_EXCEEDED_WITH_SOURCE_CHECKPOINT',
                source_run_id=source['latest']['run_id'],source_manifest_sha256=source['latest']['manifest_sha256'],
                source_receipt_sha256=verified['receipt_sha256'],source_checkpoint_envelope_signature_verified=True,
                prediction_cutoff=request['prediction_cutoff'],external_dispatch_deadline_at=deadline.isoformat(),
                detailed_failure_stage_verified=False,temporal_eligibility=False,
                recovery_status='CUTOFF_EXCEEDED_NO_LATE_FINAL',recommendation_pfs=None)
        return
    matches=[]
    for run in runs:
        if run.get('headBranch','main')!='main':
            continue
        path=str(run.get('displayTitle') or '').removeprefix('JRA SOURCE ')
        if path==expected:
            matches.append(run)
    if not matches:
        return
    latest=max(matches,key=lambda run:(int(run['databaseId']),int(run.get('attempt') or 1)))
    if latest.get('status')!='completed' or latest.get('conclusion') not in {'failure','cancelled','timed_out'}:
        return
    cutoff=request.get('prediction_cutoff')
    try:
        parsed=_dt.datetime.fromisoformat(cutoff.replace('Z','+00:00'))
        eligible=now < parsed if parsed.tzinfo is not None else None
    except (ValueError,TypeError,AttributeError):
        eligible=None
    row.update(state='SOURCE_FAILED',first_blocked_stage='EXTERNAL_SOURCE_WORKFLOW',
        source_run_id=str(latest['databaseId']),source_run_url=latest.get('url'),
        source_conclusion=latest['conclusion'],source_workflow_head_sha=latest.get('headSha'),
        execution_id=execution,execution_error='CANONICAL_SOURCE_RUN_'+latest['conclusion'].upper(),
        detailed_failure_stage_verified=False,prediction_cutoff=cutoff,temporal_eligibility=eligible,
        recovery_status=('AWAITING_AUTHORIZED_REPAIR' if eligible else
                         'CUTOFF_EXCEEDED_NO_LATE_FINAL' if eligible is False else 'TIME_UNRESOLVED'),
        recommendation_pfs=None)


def _display_deadline_passed(row, now):
    """Display layer only (Owner 2026-11-21 10:19 task): a race still DISPATCHED_RUNNING after its post
    time can no longer produce a pre-race FINAL, so it is shown as passed. `state` is untouched because
    the scheduler, the dispatcher and post-result recovery read it."""
    if row.get('state')!='DISPATCHED_RUNNING' or not row.get('post'):
        return
    try:
        post=_dt.datetime.fromisoformat(str(row['post']).replace('Z','+00:00'))
    except ValueError:
        return
    if post.tzinfo and now>=post:
        row['display_state']='POST_PASSED_NO_PRE_RACE_FINAL'
        row['display_note']='発走時刻を過ぎても署名済みFINALなし（予想は配信されていない）'


def write_status(root: Path, race_date: str, now: _dt.datetime, schedule: dict, state: dict, *, formal_runs=None, resolver_runs=None, source_runs=None) -> dict:
    verification_report=_load_result_verification_report(root,race_date)
    rows=[]
    for rid,s in schedule.items():
        try:rows.append(race_status(root,rid,s,state,now,verification_report=verification_report,verify_from_store=True))
        except (OSError,ValueError,KeyError,TypeError,ImportError) as exc:
            rows.append({'race_id':rid,'post':s.get('post'),'state':'HOLD_CHECKPOINT_INTEGRITY',
                         'first_blocked_stage':'CHECKPOINT_READBACK','execution_error':str(exc)[:300]})
    runs=(observed_formal_runs(root) if any(r.get('state')=='DISPATCHED_RUNNING' for r in rows) else []) if formal_runs is None else formal_runs
    resolver_runs = observed_resolver_runs(root) if resolver_runs is None else resolver_runs
    source_runs = (observed_source_runs(root) if any(r.get('state')=='DISPATCHED_RUNNING' for r in rows) else []) if source_runs is None else source_runs
    for row in rows:
        reconcile_resolver_run_status(root,row,resolver_runs,now)
        reconcile_formal_run_status(root,row,runs)
        reconcile_source_run_status(root,row,source_runs,now)
        _display_deadline_passed(row,now)
    rows.sort(key=lambda r: (r.get("post") or "", r["race_id"]))
    idx = {"profile": PROFILE, "race_date": race_date, "generated_at":now.isoformat(), "races": rows,
           "how_to_read": "Each race is run automatically 55-30 min before its official post. FINAL = signed pre-race "
                          "Production FINAL with the 買い目 tree; EVIDENCE_NO_BET = verified zero-exposure terminal "
                          "because some runner x index cells could not be closed from official evidence; "
                          "AKI_NO_BET = actual Full20 closed, registered AKI positive-evidence selection cannot close; "
                          "MISSED_WINDOW = never predicted (no late or backdated FINAL). "
                          "state retains scheduler compatibility; display_state and post_result_evidence "
                          "separate stored bodies/bindings from signature verification and full closure."}
    observed=[r.get('post_result_evidence') or {} for r in rows]
    idx['post_result_metrics']={'race_denominator':len(rows),
        'result_requests_present':sum(p.get('result_request_present') is True for p in observed),
        'review_learning_bound':sum(p.get('review_learning_bound') is True for p in observed),
        'zero_exposure_result_learning_bound':sum(p.get('zero_exposure_result_learning_bound') is True for p in observed),
        'stored_result_receipts_payload_bound':sum(any(x.get('request_payload_bound') for x in p.get('stored_result_receipts',[])) for p in observed),
        'signature_validation_performed':any(p.get('signature_validation_performed') for p in observed),
        'signed_result_final_verified':sum(p.get('signed_result_final_verified') is True for p in observed),
        'signature_verification_failed':sum((p.get('signature_verification_receipt') or {}).get('status')=='FAILED' for p in observed),
        'signature_verification_blocked':sum((p.get('signature_verification_receipt') or {}).get('status')=='BLOCKED' for p in observed),
        'production_closed_loop_claim':'NOT_ESTABLISHED_BY_STORAGE_AUDIT'}
    if verification_report:
        idx['post_result_metrics']['verification_report']={k:v for k,v in verification_report.items() if k!='body'}
    plan_path=root/'runtime/jra_race_day_plan'/f'{race_date}.json'
    plan=json.loads(plan_path.read_text()) if plan_path.exists() else {}
    cohort=(plan.get('cohort') or {})
    if cohort:
        indexed={r['race_id']:r for r in rows}
        # Missing races remain in the denominator; never count only successes.
        cohort_rows=[indexed.get(rid,{}) for rid in cohort['race_ids']]
        idx['cohort_metrics']={'denominator':cohort['race_count'],'cohort_sha256':cohort['sha256'],
            'registered_intakes':sum(r.get('registered_intake') is True for r in cohort_rows),
            'dispatch_acknowledged':sum(bool((state.get(rid) or {}).get('dispatched_at')) for rid in cohort['race_ids']),
            'final_artifacts_present':sum(bool(r.get('immutable_final_sha256')) for r in cohort_rows),
            'canonical_available_before_post':sum(r.get('canonical_availability_verified_before_post') is True for r in cohort_rows),
            'user_delivery_verified':sum(r.get('user_delivery_verified') is True for r in cohort_rows),
            'full20_calculated_cells':sum((r.get('actual_numerical_calculation') or {}).get('calculated_count',0) for r in cohort_rows),
            'external_krs_recorded':sum((r.get('krs_actual_run_count') or 0)>=5000 for r in cohort_rows),
            'learning_records_present':sum((root/'runtime/learning_states'/(rid+'.json')).exists() for rid in cohort['race_ids']),
            'final_signature_verified':_count_verified_final_signatures(root,cohort['race_ids']),
            'learning_shadow_consumed':_count_shadow_learning_consumers(root,cohort['race_ids']),
            'learning_production_consumed':0,
            'learning_production_note':'Learning is consumed by the role-rescue Shadow only; Production use needs Owner approval and forward OOS.',
            'user_ack':'ACK_UNVERIFIED',
            'actual_purchase_status':'UNVERIFIED','prediction_quality':'FORWARD_OOS_PENDING'}
    d = root / "runtime" / "jra_race_day_status"
    d.mkdir(parents=True, exist_ok=True)
    idx=_write_status_json(d/f'{race_date}.json',idx)
    md = [f"# JRA {race_date} 全レース状況", ""]
    for r in rows:
        head = f"## {r.get('venue') or ''}{r.get('race_no') or ''}R {r.get('title') or ''} ({(r.get('post') or '')[11:16]}) — {r.get('display_state') or r.get('state')}"
        md.append(head)
        if r.get('official_navigation_failure'):
            fault=r['official_navigation_failure']
            md.append(f"公式取得未成立: {fault.get('stage')} HTTP {fault.get('http_status')} / {fault.get('url')}。非開催の証明ではありません。")
        if r.get('post_result_evidence'):
            md.append('結果後の保存内容・SHA結合を表示。署名検証、Learning実消費、Production閉路完成は別証拠。')
            signature=(r['post_result_evidence'].get('signature_verification_receipt') or {})
            if signature:
                md.append(f"RESULT/FINAL原本署名検収 {signature.get('status')} / 検収Receipt {signature.get('sha256')}。Review/Stateは再現照合、Learning数値実消費は未検証。")
                if signature.get('first_blocker'):md.append('署名検収の停止理由: '+signature['first_blocker'])
        if r.get('formal_run_id'):
            md.append(f"Formal Run {r['formal_run_id']} / {r.get('formal_conclusion')} / "
                      f"最初の停止工程 {r.get('first_blocked_stage')} / {r.get('blocked_cause_ja') or r.get('execution_error')}")
        if r.get('source_run_id'):
            md.append(f"SOURCE Run {r['source_run_id']} / {r.get('source_conclusion')} / "
                      f"{r.get('recovery_status')}。正式予測未成立・推薦PFS算定対象外。")
        if r.get("ticket_tree"):
            md += ["```", r["ticket_tree"], "```"]
        if (r.get("aki_reference") or {}).get("tree"):
            md += ["```", r["aki_reference"]["tree"], "```"]
        if r.get("unclosed_cells"):
            md.append(f"Full20 {r.get('full20')} 未成立: " + "、".join(r["unclosed_cells"]))
        if r.get('full20_diagnostic_path'):
            path = Path(r['full20_diagnostic_path']).relative_to('runtime')
            md.append(f"[全馬Full20 {r['full20']} 計算原本](../{path})。"
                      f"停止工程 {r['first_blocked_stage']} / {r['execution_error']}。")
        if r.get('paper_reference'):
            ref = r['paper_reference']
            path = Path(ref['path']).relative_to('runtime')
            md.append(f"[PAPER参考](../{path})（{ref['temporal_class']}）。正式FINAL・本人到達の証拠なし。")
        if r.get("aki_selection_failure"):
            md.append(f"Full20 {r.get('full20')} 計算済み。AKI選定停止: {r.get('decision_reason')}。"
                      + "空列: " + "、".join(r["aki_selection_failure"].get("empty_columns") or [])
                      + "。投資0円・買い目なし。正式FINALとは別の見送り決定。")
        if r.get("settlement"):
            md.append(f"結果 {r.get('official_top3')} 精算 {r['settlement']}")
        md.append("")
    (d / f"{race_date}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return idx


def _gh_dispatch(venue, race_no, race_date, run_count):
    result=subprocess.run(["gh", "workflow", "run", "km-jra-race-intent-resolver.yml", "--ref", "main",
                    "-f", f"venue={venue}", "-f", f"race_no={race_no}", "-f", f"race_date={race_date}",
                    "-f", f"run_count={run_count}"], check=True, timeout=30,capture_output=True,text=True)
    return {'transport':'GITHUB_CLI_WORKFLOW_DISPATCH','returncode':result.returncode,
            'observed_at':_dt.datetime.now(_dt.timezone.utc).isoformat(),
            'response':result.stdout.strip()[:500],'http_status':None}


def _post_result_closed_loop(root: Path, race_date: str) -> None:
    """Settle due Production FINALs (official result) and hand each RESULT
    request to the canonical Result Runner exactly once, only after the request
    is published on main. Scheduled cron alone proved unreliable, so the day
    loop drives it; idempotent per race (state: <date>.state.json)."""
    run = lambda *a: subprocess.run(list(a), cwd=root, text=True, capture_output=True, timeout=30)
    r = subprocess.run([sys.executable, "runtime/jra_production_postresult.py", "--days", "1"],
                       cwd=root, text=True, capture_output=True, timeout=180)
    print(r.stdout.strip()[-2000:], flush=True)
    d8 = _dt.date.fromisoformat(race_date).strftime("%Y%m%d")
    new = [x for x in run("git", "ls-files", "--others", "--exclude-standard",
                          "runtime/results").stdout.split() if x.startswith("runtime/results/KM-JRA-")]
    if new:
        run("git", "add", *new)
        run("git", "commit", "-m", "result: JRA Production official result request [skip ci]")
    pushed = False
    for i in range(5):
        if _rebase_generated(root, race_date) and \
                run("git", "push", "origin", "HEAD:main").returncode == 0:
            pushed = True
            break
        run("git", "rebase", "--abort")
        time.sleep(3 * (i + 1))
    if not pushed:
        return  # retried next tick; never dispatch an unpublished request
    state_path = root / "runtime" / "jra_race_day_plan" / f"{race_date}.state.json"
    state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {}
    done = set(state.get("_result_runner_dispatched") or [])
    published = sorted(Path(p).relative_to(root).as_posix() for p in
                       glob.glob(str(root / "runtime" / "results" / f"KM-JRA-*-{d8}-R*.json")))
    for path in published:
        rid = Path(path).stem
        if path in done or (root / "runtime" / "learning_states" / f"{rid}.json").exists():
            done.add(path)  # Result Runner already completed (learning state persisted)
            continue
        if run("gh", "workflow", "run", "km-formal-result-runner.yml", "--ref", "main",
               "-f", f"request_path={path}").returncode == 0:
            done.add(path)
    state["_result_runner_dispatched"] = sorted(done)
    state_path.write_text(json.dumps(state, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")


def request_postresult_worker(root, race_date, now, *, publish, send=None):
    """Hand FINAL and zero-exposure decisions to their existing result workers."""
    path=root/'runtime/jra_race_day_plan'/f'{race_date}.state.json'
    state=json.loads(path.read_text()) if path.exists() else {}
    d8=_dt.date.fromisoformat(race_date).strftime('%Y%m%d')
    due_final=False
    for final_path in (root/'runtime/final_artifacts').glob(f'KM-JRA-*-{d8}-R*.json'):
        if _has_result_worker_outputs(root,final_path.stem):continue
        eligible_after=_result_eligible_after(final_path)
        if eligible_after is not None and eligible_after<now:
            due_final=True
            break
    due_no_bet=False
    for terminal_path in (root/'runtime/jra_no_bet_terminals').glob(f'KM-JRA-*-{d8}-R*.json'):
        if (root/'runtime/jra_no_bet_learning'/terminal_path.name).exists():continue
        if not (root/'runtime/jra_formal_intents'/terminal_path.name).exists():continue
        try:
            terminal=json.loads(terminal_path.read_text())
            intent=json.loads((root/'runtime/jra_formal_intents'/terminal_path.name).read_text())
            if not isinstance(terminal,dict) or not isinstance(intent,dict):continue
            post=_dt.datetime.fromisoformat(terminal.get('scheduled_post_at') or intent['scheduled_post_at'])
            # The dedicated worker verifies terminal and official OIDC captures.
            # Match its existing acquisition window; never make a result early.
            due_no_bet |= (terminal.get('decision')=='NO_BET' and
                           terminal.get('total_investment')==0 and
                           post+_dt.timedelta(minutes=10)<=now<=post+_dt.timedelta(days=7))
        except (OSError,ValueError,KeyError,TypeError):
            continue
    outcomes=[]
    for key, eligible, workflow in (
        ('_postresult_worker',due_final,'km-jra-production-postresult.yml'),
        ('_no_bet_postresult_worker',due_no_bet,'km-jra-no-bet-postresult-learning.yml'),
    ):
        if not eligible:continue
        previous=state.get(key) or {}
        if previous.get('requested_at') and (now-_dt.datetime.fromisoformat(previous['requested_at'])).total_seconds()<1800:
            outcomes.append('RECENT_RESULT_WORKER_REQUEST');continue
        state[key]={'requested_at':now.isoformat(),'state':'CLAIMED_NOT_ACKNOWLEDGED'}
        path.write_text(json.dumps(state,ensure_ascii=False,sort_keys=True,indent=1)+'\n')
        publish()
        try:
            if send is None or key!='_postresult_worker':
                subprocess.run(['gh','workflow','run',workflow,'--ref','main'],
                               check=True,cwd=root,capture_output=True,text=True,timeout=30)
            else:send()
            result='ACKNOWLEDGED'
        except (subprocess.SubprocessError,OSError):
            result='UNKNOWN_NO_IMMEDIATE_RETRY'
        state=json.loads(path.read_text());state[key]['state']=result
        path.write_text(json.dumps(state,ensure_ascii=False,sort_keys=True,indent=1)+'\n')
        outcomes.append(result)
    return next((x for x in outcomes if x!='RECENT_RESULT_WORKER_REQUEST'),
                outcomes[0] if outcomes else 'NO_DUE_FINAL')


def merge_dispatch_state(remote: dict, local: dict) -> dict:
    """Monotonic union: never lose an acknowledged dispatch or result handoff."""
    out = dict(remote)
    for key, value in local.items():
        if key == "_result_runner_dispatched":
            out[key] = sorted(set(remote.get(key) or []) | set(value or []))
        elif key in ('_postresult_worker','_no_bet_postresult_worker') and key in out:
            out[key]=max([out[key],value],key=lambda x:x.get('requested_at',''))
        elif key not in out:
            out[key] = value
        elif isinstance(value, dict) and isinstance(out[key], dict):
            a, b = out[key], value
            merged={**a,**b}
            for stamp in ('claimed_at','dispatched_at'):
                observed=[x[stamp] for x in (a,b) if x.get(stamp)]
                if observed:merged[stamp]=min(observed)
            if a.get('first_failure'):merged['first_failure']=a['first_failure']
            if a.get('resolver_recovery_claim'):
                merged['resolver_recovery_claim']=a['resolver_recovery_claim']
            if (a.get('claimed_at') and not a.get('dispatched_at') and
                    a.get('dispatch_state')!='CLAIM_PUBLISH_FAILED_NO_SEND'):
                # A previously published claim owns the send, including legacy
                # claims without a token; a stale worker cannot acquire it.
                merged['dispatch_claim_token']=a.get('dispatch_claim_token')
            if merged.get('dispatched_at'):
                merged['dispatch_state']='DISPATCH_ACKNOWLEDGED'
                acknowledged=next((x for x in (a,b) if x.get('dispatched_at')),merged)
                if acknowledged.get('acknowledgement'):merged['acknowledgement']=acknowledged['acknowledgement']
            else:
                # A stale worker claim cannot undo a verified deadline closure.
                # An actual dispatch acknowledgement above still has precedence.
                expired=[x for x in (a,b) if x.get('dispatch_state')=='MISSED_WINDOW'
                         and x.get('temporal_eligible') is False]
                if expired:
                    closure=max(expired,key=lambda x:x.get('reconciled_at',''))
                    merged.update({k:v for k,v in closure.items() if k not in ('claimed_at','dispatched_at')})
            out[key]=merged
    return out


def _rebase_generated(root: Path, race_date: str) -> bool:
    """Resolve ONLY derived race-day files; other conflicts remain failures."""
    def run(*args):
        return subprocess.run(list(args),cwd=root,text=True,capture_output=True,timeout=30)
    r=run("git","pull","--rebase","--autostash","origin","main")
    if r.returncode == 0:
        return True
    conflicts=run("git","diff","--name-only","--diff-filter=U").stdout.splitlines()
    state_path=f"runtime/jra_race_day_plan/{race_date}.state.json"
    schedule_path=f"runtime/jra_race_day_plan/{race_date}.schedule.json"
    index_paths={f"runtime/jra_race_day_status/{race_date}.json",f"runtime/jra_race_day_status/{race_date}.md"}
    daily_path=f"runtime/jra_official_daily/{race_date}.json"
    allowed={state_path,schedule_path,daily_path}|index_paths
    if not conflicts or not set(conflicts)<=allowed:
        return False
    for path in conflicts:
        if path==daily_path:  # record-only file written by this worker alone: keep ours
            (root/path).write_text(run('git','show',f':3:{path}').stdout)
            continue
        if path in index_paths:
            # Retain only the old observation clock as a comparison anchor;
            # write_status below still rebuilds every field from merged truth.
            (root/path).write_text(run('git','show',f':2:{path}').stdout)
            continue
        remote=json.loads(run("git","show",f":2:{path}").stdout)
        local=json.loads(run("git","show",f":3:{path}").stdout)
        if path==state_path:
            value=merge_dispatch_state(remote,local)
        else:
            value={**remote,**local}
            for key in set(remote)&set(local):
                if (remote[key].get('status')==local[key].get('status') and
                        remote[key].get('source_fault') and local[key].get('source_fault') and
                        _failure_identity(remote[key]['source_fault'])==_failure_identity(local[key]['source_fault'])):
                    value[key]=remote[key]
        (root/path).write_text(json.dumps(value,ensure_ascii=False,indent=1,sort_keys=True)+"\n")
    state=json.loads((root/state_path).read_text())
    schedule=json.loads((root/schedule_path).read_text())
    write_status(root,race_date,_dt.datetime.now(JST),schedule,state)
    run("git","add",*sorted(p for p in allowed if (root/p).exists()))
    r=run("git","-c","core.editor=true","rebase","--continue")
    return r.returncode==0


def _rev2_shadow_check(root: Path, race_date: str, now=None) -> list:
    """Refresh the official notices once when a FINAL race enters its T-12 window, then record Rev2."""
    import sys as _sys
    _sys.path.insert(0, str(root / 'runtime/analysis'))
    import jra_rev2_shadow as R2
    import jra_official_daily
    fixed, now = now, now or _dt.datetime.now(JST)
    due = []
    for rid, post in R2.schedule(race_date).items():
        try:
            p = _dt.datetime.fromisoformat(post.replace('Z', '+00:00'))
        except ValueError:
            continue
        if (p - _dt.timedelta(minutes=R2.WINDOW_MIN) <= now < p and (root/'runtime/final_artifacts'/f'{rid}.json').exists()
                and not (root/'runtime/jra_rev2_shadow'/race_date/f'{rid}.json').exists()):
            due.append(rid)
    obs = []
    try:  # v2 full re-observation (odds・人気・馬体重・取消), written once per race inside the window
        obs = R2.observe(race_date, now)
    except Exception as exc:  # noqa: BLE001 - record only
        print(json.dumps({"stage": "REV2_OBSERVE", "error": str(exc)[:300]}), flush=True)
    if not due:
        return obs
    jra_official_daily.record(root, race_date, force=True)
    # Read the clock again: the observations above were just fetched, so the loop-start time would put the
    # notices in the future (51 of the 95 records of 11/28-12/06, up to 6 s) and could pass a race already off.
    return R2.check(race_date, fixed or _dt.datetime.now(JST)) + obs


def _multi_primary_freeze(root: Path, race_date: str, now=None) -> list:
    """複系主戦 same-budget shadow (Owner 2026-11-28 19:1x「まず同予算で並走」), frozen before post, record only."""
    import sys as _sys
    _sys.path.insert(0, str(root / 'runtime/analysis'))
    import jra_multi_primary_shadow as MP
    return MP.freeze(race_date, now)


def _stat_model_freeze(root: Path, race_date: str, now=None) -> list:
    """Independent statistical model shadow (Owner 2026-12-04 00:0x「中央・地方とも今から」), before post, record only."""
    import sys as _sys
    _sys.path.insert(0, str(root / 'runtime/analysis'))
    import jra_stat_model_shadow as SM
    return SM.freeze(race_date, now, root)


_RESEARCH_DISPATCHED = {"at": None, "races": frozenset()}


def _research_freeze_dispatch(root: Path, race_date: str, now=None, run=None) -> list:
    """Dispatch the research freeze (km-jra-index-research.yml, freeze_only) when a signed FINAL is waiting
    for its pre-post Challenger freeze. Found 2026-11-28: the workflow_run trigger added in #466 never fires
    for FORMAL runs started with GITHUB_TOKEN, and the 15-min cron ran once, so no Challenger was frozen.
    Research only; at most one dispatch per 8 minutes and only for a new set of waiting races."""
    now = now or _dt.datetime.now(_dt.timezone.utc)
    waiting = []
    for p in sorted((root / 'runtime/final_artifacts').glob(f"KM-JRA-*-{race_date.replace('-', '')}-R*.json")):
        rid = p.stem
        if (root / 'runtime/jra_role_candidate_forward' / rid / 'pre_result.json').exists():
            continue
        try:
            post = _dt.datetime.fromisoformat(json.loads(p.read_text()).get('scheduled_post_at'))
        except Exception:  # noqa: BLE001
            continue
        if now + _dt.timedelta(minutes=4) < post:
            waiting.append(rid)
    key = frozenset(waiting)
    last = _RESEARCH_DISPATCHED["at"]
    if not waiting or (key <= _RESEARCH_DISPATCHED["races"] and last and now - last < _dt.timedelta(minutes=20)) \
            or (last and now - last < _dt.timedelta(minutes=8)):
        return []
    (run or subprocess.run)(["gh", "workflow", "run", "km-jra-index-research.yml", "--ref", "main",
                             "-f", "freeze_only=true"], check=True, timeout=30, capture_output=True, text=True)
    _RESEARCH_DISPATCHED.update(at=now, races=key)
    print(json.dumps({"stage": "RESEARCH_FREEZE_DISPATCH", "races": sorted(waiting)}), flush=True)
    return sorted(waiting)


_EOD_DISPATCHED: set = set()
_TERMINAL = ('SETTLED', 'NO_BET', 'AKI_NO_BET', 'SCOPE_HOLD', 'SOURCE_FAILED', 'CUTOFF', 'NO_OFFICIAL', 'CANCEL')
# 2026-12-06 P0: two PRODUCTION_BLOCKED and two RESOLVER_DEADLINE_EXCEEDED races were never counted as terminal,
# so the end-of-day dispatch (複系主戦 settlement, Rev2, closed loop) did not fire. A race that never produced a
# FINAL can no longer change once its post time has passed; only then is it treated as terminal.
_DEAD_AFTER_POST = ('PRODUCTION_BLOCKED', 'RESOLVER_DEADLINE_EXCEEDED', 'RESOLVER_FAILED', 'RESOLVER_COMPLETED_WITHOUT_INTENT',
                    'FORMAL_FAILED', 'MISSED_WINDOW')


def _race_terminal(r: dict, now) -> bool:
    state = str(r.get('state') or '')
    if any(t in state for t in _TERMINAL):
        return True
    if any(state.startswith(t) for t in _DEAD_AFTER_POST) and r.get('post'):
        try:
            return now >= _dt.datetime.fromisoformat(r['post'])
        except (TypeError, ValueError):
            return False
    return False


def _end_of_day_research_dispatch(root: Path, race_date: str, now=None, run=None) -> list:
    """Owner 2026-11-28 17:56: everything that only ran on GitHub cron must run reliably. When every race of
    the card is terminal and the last post is 40+ minutes ago, dispatch once per day: the full research run
    (index research, KCP, governance, delivery ledger, Rev2 audit) and the Source Candidate closed loop."""
    if race_date in _EOD_DISPATCHED:
        return []
    now = now or _dt.datetime.now(_dt.timezone.utc)
    p = root / 'runtime/jra_race_day_status' / f'{race_date}.json'
    if not p.exists():
        return []
    st = json.loads(p.read_text())
    races = st.get('races') or []
    races = races if isinstance(races, list) else list(races.values())
    if not races or any(not _race_terminal(r, now) for r in races):
        return []
    posts = [_dt.datetime.fromisoformat(r['post']) for r in races if r.get('post')]
    if not posts or now < max(posts) + _dt.timedelta(minutes=40):
        return []
    done = []
    for wf in ('km-jra-index-research.yml', 'km-jra-candidate-auto-postresult-closedloop.yml',
               'km-jra-multi-primary.yml', 'km-jra-rev2-recompute.yml'):
        try:
            (run or subprocess.run)(['gh', 'workflow', 'run', wf, '--ref', 'main'], check=True, timeout=30,
                                    capture_output=True, text=True)
            done.append(wf)
        except Exception as exc:  # noqa: BLE001
            print(json.dumps({'stage': 'END_OF_DAY_RESEARCH_DISPATCH', 'workflow': wf, 'error': str(exc)[:200]}), flush=True)
    if done:
        _EOD_DISPATCHED.add(race_date)
    print(json.dumps({'stage': 'END_OF_DAY_RESEARCH_DISPATCH', 'dispatched': done}), flush=True)
    return done


def _eod_wait_seconds(root: Path, race_date: str, now=None, max_wait=3000):
    """2026-11-30 P0: the loop ended (NO_PENDING_WORK) at 16:21 JST, before last post + 40 min (16:40), so the
    end-of-day research / 複系主戦 settlement was never dispatched. When every race is terminal and the dispatch
    is still due within max_wait seconds, return how long the loop should wait before its last dispatch."""
    if race_date in _EOD_DISPATCHED:
        return None
    now = now or _dt.datetime.now(_dt.timezone.utc)
    p = root / 'runtime/jra_race_day_status' / f'{race_date}.json'
    if not p.exists():
        return None
    races = json.loads(p.read_text()).get('races') or []
    races = races if isinstance(races, list) else list(races.values())
    if not races or any(not _race_terminal(r, now) for r in races):
        return None
    posts = [_dt.datetime.fromisoformat(r['post']) for r in races if r.get('post')]
    if not posts:
        return None
    wait = (max(posts) + _dt.timedelta(minutes=41) - now).total_seconds()
    return max(0.0, wait) if wait <= max_wait else None


def _commit(root: Path, race_date: str) -> None:
    paths = [f"runtime/jra_race_day_plan/{race_date}.state.json", f"runtime/jra_race_day_plan/{race_date}.schedule.json",
             f"runtime/jra_race_day_status/{race_date}.json", f"runtime/jra_race_day_status/{race_date}.md"]
    if (root/'runtime/jra_official_daily'/f'{race_date}.json').exists():
        paths.append(f"runtime/jra_official_daily/{race_date}.json")
    if (root/'runtime/jra_rev2_shadow'/race_date).is_dir():
        paths.append(f"runtime/jra_rev2_shadow/{race_date}")
    if (root/'runtime/jra_multi_primary'/race_date).is_dir():
        paths.append(f"runtime/jra_multi_primary/{race_date}")
    if (root/'runtime/jra_stat_model_shadow'/race_date).is_dir():
        paths.append(f"runtime/jra_stat_model_shadow/{race_date}")
    plan_path=root/'runtime/jra_race_day_plan'/f'{race_date}.json'
    if plan_path.exists():
        plan=json.loads(plan_path.read_text())
        if plan.get('automatic_generation'):
            paths.append(plan_path.relative_to(root).as_posix())
            paths.extend(f"runtime/jra_race_registrations/{race_date}/{rid}.json"
                         for rid in plan['cohort']['race_ids'])
    run = lambda *a: subprocess.run(list(a), cwd=root, text=True, capture_output=True, timeout=30)
    if run('git','add',*paths).returncode!=0:
        raise RuntimeError('AUTOPILOT_STATE_GIT_ADD_FAILED_NO_SEND')
    difference=run('git','diff','--cached','--quiet')
    if difference.returncode not in (0,1):
        raise RuntimeError('AUTOPILOT_STATE_GIT_DIFF_FAILED_NO_SEND')
    if difference.returncode==1:
        if run("git", "commit", "-m", f"autopilot: race-day state and status {race_date} [skip ci]").returncode!=0:
            raise RuntimeError('AUTOPILOT_STATE_GIT_COMMIT_FAILED_NO_SEND')
    else:
        ahead=run('git','rev-list','origin/main..HEAD')
        if ahead.returncode!=0:
            raise RuntimeError('AUTOPILOT_STATE_GIT_AHEAD_FAILED_NO_SEND')
        if not ahead.stdout.strip():return
    for i in range(5):
        if _rebase_generated(root, race_date) and \
                run("git", "push", "origin", "HEAD:main").returncode == 0:
            return
        run("git", "rebase", "--abort")
        time.sleep(3 * (i + 1))
    raise RuntimeError("AUTOPILOT_STATE_PUBLISH_RETRIES_EXHAUSTED")


def loop_finished(now, until, started, maximum_seconds):
    hh,mm=map(int,until.split(":"))
    return (now>=now.replace(hour=hh,minute=mm,second=0,microsecond=0)
            or time.monotonic()-started>=maximum_seconds)


def _refresh_worker_cache(cache, cache_at, now):
    # A denial is latched only for this worker. Existing scheduled runs start
    # with a new cache and may observe authorized access recovery naturally.
    denied=lambda value:isinstance(value,Exception) and getattr(value,'code',None)==403
    expired=cache_at is None or (now-cache_at).total_seconds()>1800
    if expired:
        held={k:v for k,v in (cache.get('days') or {}).items() if denied(v)}
        fresh={'days':held}
        if denied(cache.get('meetings')):fresh['meetings']=cache['meetings']
        return fresh,now
    for venue,value in list((cache.get('days') or {}).items()):
        if isinstance(value,Exception) and not denied(value):cache['days'].pop(venue)
    if isinstance(cache.get('meetings'),Exception) and not denied(cache['meetings']):
        cache.pop('meetings')
    return cache,cache_at


def _worker_output(continuation, reason):
    import os
    target=os.environ.get('GITHUB_OUTPUT')
    if target:
        with open(target,'a',encoding='utf-8') as output:
            output.write('continue_worker='+str(bool(continuation)).lower()+'\n')
    print('AUTOPILOT_WORKER_CONTROL='+json.dumps({'continue_worker':bool(continuation),
        'reason':reason},ensure_ascii=False),flush=True)


def ensure_day_plan(root, race_date, now, *, default_all, cache,
                    meetings=resolve_meetings, resolve=resolve_day):
    """Existing worker creates its missing dated Plan before new intake.

    An existing Plan is never regenerated. Partial/failed official discovery
    cannot authorize intake; existing SOURCE/Formal/RESULT workers are untouched.
    Plan/registration files join the existing atomic Git claim publication.
    """
    plan_path=root/'runtime/jra_race_day_plan'/f'{race_date}.json'
    if plan_path.exists() or not default_all:
        return True
    started=time.monotonic()
    days=cache.setdefault('days',{})
    try:
        if 'meetings' not in cache:
            try:cache['meetings']=meetings(race_date)
            except Exception as exc:cache['meetings']=exc
        venues=cache['meetings']
        if isinstance(venues,Exception):raise venues
        if not isinstance(venues,(list,tuple)) or len(set(venues))!=len(venues):
            raise ValueError('JRA_OFFICIAL_CALENDAR_RESPONSE_INVALID')
        if not venues:return True  # Existing no-meetings path remains unchanged.
        discovery={'status':'DISCOVERED','race_date':race_date,'venues':[]}
        for venue in venues:
            if venue not in days:
                try:days[venue]=resolve(race_date,venue)
                except Exception as exc:days[venue]=exc
            day=days[venue]
            if isinstance(day,Exception):raise day
            key,rows=day
            if (not rows or len(rows)>12 or
                    any(type(row.get('race_no')) is not int for row in rows) or
                    [row.get('race_no') for row in rows]!=list(range(1,len(rows)+1))):
                raise ValueError('OFFICIAL_RACE_SEQUENCE_NOT_PROVEN')
            discovery['venues'].append({'venue':venue,'venue_id':VENUES[venue_code(venue)][0],
                                        'meeting_key':key,'races':rows})
        observed=now+_dt.timedelta(seconds=time.monotonic()-started)
        from family_authority_guard import resolve_current_authority
        from jra_race_day_registration import build_registrations,persist_registrations,sha
        _,authority=resolve_current_authority(root=root,now=observed)
        import os
        provenance={'producer':'EXISTING_JRA_RACE_DAY_AUTOPILOT',
            'observed_at':observed.isoformat(),'source_discovery_sha256':sha(discovery),
            'source_discovery':discovery,
            'authority_manifest':authority['manifest_id'],'authority_sha256':sha(authority),
            'workflow_run_id':os.environ.get('GITHUB_RUN_ID'),
            'workflow_ref':os.environ.get('GITHUB_WORKFLOW_REF'),
            'event_name':os.environ.get('GITHUB_EVENT_NAME'),'actor':os.environ.get('GITHUB_ACTOR'),
            'checkout_sha':os.environ.get('GITHUB_SHA'),
            'day_level_unattended_acceptance':'NOT_ESTABLISHED_BY_PLAN_CREATION_ALONE'}
        plan,records=build_registrations(discovery,authority,observed_at=observed.isoformat(),
                                         automatic_generation=provenance)
        persist_registrations(root,plan,records)
        schedule_path=plan_path.with_name(f'{race_date}.schedule.json')
        if schedule_path.exists():
            schedule=json.loads(schedule_path.read_text())
            key=race_date+':ALL'
            if (schedule.get(key) or {}).get('status')=='OFFICIAL_DAY_PLAN_UNAVAILABLE':
                schedule.pop(key)
                schedule_path.write_text(json.dumps(schedule,ensure_ascii=False,sort_keys=True,indent=1)+'\n')
        return True
    except Exception as exc:
        # Use the existing fault/status lifecycle; no fallback all-races intake.
        directory=root/'runtime/jra_race_day_plan';directory.mkdir(parents=True,exist_ok=True)
        schedule_path=directory/f'{race_date}.schedule.json';state_path=directory/f'{race_date}.state.json'
        schedule=json.loads(schedule_path.read_text()) if schedule_path.exists() else {}
        stage='OFFICIAL_CALENDAR' if isinstance(cache.get('meetings'),Exception) else 'OFFICIAL_DAY_PLAN'
        fault=official_navigation_failure(exc,race_date=race_date,stage=stage)
        key=race_date+':ALL'
        schedule[key]=_failure_record(schedule.get(key) or {},'OFFICIAL_DAY_PLAN_UNAVAILABLE',fault,now)
        schedule_path.write_text(json.dumps(schedule,ensure_ascii=False,sort_keys=True,indent=1)+'\n')
        if not state_path.exists():state_path.write_text('{}\n')
        state=json.loads(state_path.read_text())
        write_status(root,race_date,now,schedule,state)
        return False


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-root", default="../..")
    ap.add_argument("--date", default=_dt.datetime.now(JST).date().isoformat())
    ap.add_argument("--all-races-default", action="store_true",
                    help="plan every official race when no plan file exists for the date")
    ap.add_argument("--loop-until", help="HH:MM JST; tick every --interval seconds until then, committing state")
    ap.add_argument("--interval", type=int, default=120)
    ap.add_argument("--max-loop-seconds", type=int, default=1800)
    ap.add_argument("--publish-only", action="store_true")
    a = ap.parse_args(argv)
    root = Path(a.repo_root).resolve()
    if a.publish_only:
        if not (root/'runtime/jra_race_day_plan'/f'{a.date}.schedule.json').exists():
            print('NO_SAVED_DAY_SCHEDULE',flush=True)
            return 0
        if not _rebase_generated(root,a.date):
            raise RuntimeError('AUTOPILOT_STATUS_REFRESH_PULL_FAILED')
        schedule=json.loads((root/'runtime/jra_race_day_plan'/f'{a.date}.schedule.json').read_text())
        state_path=root/'runtime/jra_race_day_plan'/f'{a.date}.state.json'
        state=json.loads(state_path.read_text()) if state_path.exists() else {}
        write_status(root,a.date,_dt.datetime.now(JST),schedule,state)
        _commit(root,a.date)
        return 0
    started=time.monotonic()
    cache: dict = {}
    cache_at = None
    continuation=False
    stop_reason='TICK_COMPLETE'
    while True:
        now = _dt.datetime.now(JST)
        if a.loop_until:
            try:
                if not _rebase_generated(root,a.date):
                    subprocess.run(["git","rebase","--abort"],cwd=root,capture_output=True,timeout=30)
                    print("AUTOPILOT_PULL_RETRY_NEXT_TICK",flush=True)
            except (subprocess.SubprocessError,OSError,ValueError) as exc:
                print("AUTOPILOT_PULL_ERROR:"+str(exc)[:200],flush=True)
        cache,cache_at=_refresh_worker_cache(cache,cache_at,now)
        no_meetings=False
        calendar_denied=False
        plan_calendar_denied=False
        try:
            now=_dt.datetime.now(JST)  # Rebase time precedes official discovery, not its observation.
            ready=ensure_day_plan(root,a.date,now,default_all=a.all_races_default,cache=cache,
                                  meetings=resolve_meetings,resolve=resolve_day)
            now=_dt.datetime.now(JST)  # Bootstrap discovery can consume the remaining dispatch window.
            res = tick(root, a.date, now, default_all=a.all_races_default and ready, cache=cache,
                       publish=lambda:_commit(root,a.date),meetings=resolve_meetings,resolve=resolve_day)
            # With no plan, failed bootstrap makes tick return []. Preserve the
            # current calendar denial only for reporting an otherwise idle exit.
            failure=cache.get('meetings')
            plan_calendar_denied=(not ready and not res and isinstance(failure,Exception)
                and isinstance(getattr(failure,'code',None),int) and failure.code==403)
            print(json.dumps({"profile": PROFILE, "date": a.date, "at": now.isoformat(), "races": res}, ensure_ascii=False), flush=True)
            no_meetings=[r.get('status') for r in res]==['NO_OFFICIAL_MEETINGS']
            calendar_denied=any(r.get('race_id')==a.date+':ALL' and
                (r.get('source_fault') or {}).get('access_denied') is True for r in res)
        except Exception as exc:  # keep the day running; the index shows the last good state
            print(json.dumps({"profile": PROFILE, "error": type(exc).__name__ + ":" + str(exc)}, ensure_ascii=False), flush=True)
        if a.loop_until:
            try:
                request_postresult_worker(root,a.date,_dt.datetime.now(JST),
                                         publish=lambda:_commit(root,a.date))
            except (subprocess.SubprocessError, OSError, RuntimeError, ValueError, KeyError, TypeError) as exc:
                print(json.dumps({"stage":"POSTRESULT","error":str(exc)[:300]}),flush=True)
        if (a.loop_until and not no_meetings and os.environ.get('KM_JRA_OFFICIAL_DAILY')=='1'
                and (root/'runtime/jra_race_day_plan'/f'{a.date}.schedule.json').exists()):
            try:  # JRA official 馬場情報・開催お知らせ, record only (Owner 2026-11-21 10:59); every 20 min
                import jra_official_daily
                jra_official_daily.record(root,a.date)
            except Exception as exc:  # noqa: BLE001 — never affects dispatch
                print(json.dumps({"stage":"OFFICIAL_DAILY","error":str(exc)[:300]}),flush=True)
            try:  # T-10 re-check, Revision 2 RECORD ONLY (Owner 2026-11-21 10:19); never affects dispatch
                _rev2_shadow_check(root,a.date)
            except Exception as exc:  # noqa: BLE001
                print(json.dumps({"stage":"REV2_SHADOW","error":str(exc)[:300]}),flush=True)
            try:  # 複系主戦 same-budget shadow, frozen before post (Owner 2026-11-28); never affects dispatch
                _multi_primary_freeze(root,a.date)
            except Exception as exc:  # noqa: BLE001
                print(json.dumps({"stage":"MULTI_PRIMARY_FREEZE","error":str(exc)[:300]}),flush=True)
            try:  # independent statistical model shadow, frozen before post (Owner 2026-12-04); never affects dispatch
                _stat_model_freeze(root,a.date)
            except Exception as exc:  # noqa: BLE001
                print(json.dumps({"stage":"STAT_MODEL_FREEZE","error":str(exc)[:300]}),flush=True)
            try:  # research Challenger freeze before post (2026-11-28 P0); never affects dispatch
                _research_freeze_dispatch(root,a.date)
            except Exception as exc:  # noqa: BLE001
                print(json.dumps({"stage":"RESEARCH_FREEZE_DISPATCH","error":str(exc)[:300]}),flush=True)
            try:  # end-of-day research once all races are terminal (cron proved unreliable); research only
                _end_of_day_research_dispatch(root,a.date)
            except Exception as exc:  # noqa: BLE001
                print(json.dumps({"stage":"END_OF_DAY_RESEARCH_DISPATCH","error":str(exc)[:300]}),flush=True)
        if (root/'runtime/jra_race_day_plan'/f'{a.date}.schedule.json').exists():
            try:
                _commit(root,a.date)
            except (subprocess.SubprocessError,OSError,RuntimeError) as exc:
                print(json.dumps({'stage':'PUBLISH','error':str(exc)[:300]}),flush=True)
        pending=_pending_work(root,a.date,_dt.datetime.now(JST))
        if no_meetings or (calendar_denied and not pending):
            stop_reason='NO_OFFICIAL_MEETINGS' if no_meetings else 'CALENDAR_ACCESS_DENIED_NO_CHAIN'
            break
        if not pending:
            budget=a.max_loop_seconds+600-(time.monotonic()-started)  # stay inside the 45-min job timeout
            wait=(_eod_wait_seconds(root,a.date,max_wait=budget)
                  if a.loop_until and not no_meetings and budget>0 else None)
            if wait is not None:  # all races terminal: stay for the end-of-day dispatch (2026-11-30 P0)
                time.sleep(wait)
                try:
                    _end_of_day_research_dispatch(root,a.date)
                except Exception as exc:  # noqa: BLE001
                    print(json.dumps({"stage":"END_OF_DAY_RESEARCH_DISPATCH","error":str(exc)[:300]}),flush=True)
            stop_reason=('CALENDAR_ACCESS_DENIED_NO_CHAIN' if plan_calendar_denied
                         else 'NO_PENDING_WORK_NO_CHAIN')
            break
        if not a.loop_until:
            break
        hh, mm = map(int, a.loop_until.split(":"))
        finished_at=_dt.datetime.now(JST)
        if loop_finished(finished_at,a.loop_until,started,a.max_loop_seconds):
            # A stale schedule file alone is not authority to chain a worker.
            continuation=(finished_at.date().isoformat()==a.date
                and finished_at<finished_at.replace(hour=hh,minute=mm,second=0,microsecond=0)
                and _pending_work(root,a.date,finished_at))
            stop_reason='BOUNDED_WORKER_COMPLETE' if continuation else 'NO_HEALTHY_PLAN_NO_CHAIN'
            break
        time.sleep(max(30, a.interval))
    _worker_output(continuation,stop_reason)
    return 0


if __name__=='__main__':
    raise SystemExit(main())
