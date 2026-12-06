import datetime as dt
import json
import shutil
import sys
import tempfile
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "runtime" / "jra_source_runtime"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "runtime"))
from jra_race_day_autopilot import tick, due
from jra_race_day_resolver import JST

RACES = [{"race_no": i, "post_time": f"{9 + i // 2:02d}:{(i % 2) * 30:02d}", "title": f"R{i}"} for i in range(1, 13)]


class TestAutopilot(unittest.TestCase):
    def test_actual_expired_tky5_claim_merge_cannot_resurrect_unacknowledged_state(self):
        from jra_race_day_autopilot import merge_dispatch_state
        rid='KM-JRA-TKY-20261017-R05'
        old={'claimed_at':'2026-10-17T11:30:38.722273+09:00',
             'dispatch_state':'CLAIMED_NOT_ACKNOWLEDGED','post':'2026-10-17T12:25:00+09:00'}
        closed={**old,'dispatch_state':'MISSED_WINDOW','temporal_eligible':False,
                'retry_eligible':False,'reconciled_at':'2026-10-17T03:29:22.690Z',
                'first_failure':'STATUS_CHECKPOINT_READBACK_BEFORE_INTENT_DISPATCH'}
        for remote,local in [(closed,old),(old,closed)]:
            result=merge_dispatch_state({rid:remote},{rid:local})[rid]
            self.assertEqual(result['dispatch_state'],'MISSED_WINDOW')
            self.assertIs(result['retry_eligible'],False)
            self.assertEqual(result['claimed_at'],old['claimed_at'])
        ack={**old,'dispatched_at':'2026-10-17T11:31:00+09:00','acknowledgement':{'run_id':'actual'}}
        result=merge_dispatch_state({rid:closed},{rid:ack})[rid]
        self.assertEqual(result['dispatch_state'],'DISPATCH_ACKNOWLEDGED')
        self.assertEqual(result['acknowledgement'],ack['acknowledgement'])

    def test_actual_delivered_final_status_in_clean_production_import_environment(self):
        import os
        import subprocess
        root = Path(__file__).resolve().parents[1]
        code = '''
import datetime,json,pathlib,sys
root=pathlib.Path(sys.argv[1])
sys.path.insert(0,str(root/'runtime/jra_source_runtime'))
assert 'jra_production_postresult' not in sys.modules
import jra_race_day_autopilot as a
schedule=json.loads((root/'runtime/jra_race_day_plan/2026-10-17.schedule.json').read_text())
for rid in ['KM-JRA-TKY-20261017-R04','KM-JRA-NGT-20261017-R05','KM-JRA-KYO-20261017-R05']:
    observed_at=datetime.datetime(2026,10,18,0,0,tzinfo=a.JST)
    row=a.race_status(root,rid,schedule[rid],{},observed_at)
    # The same immutable FINAL may already have advanced through result/learning.
    assert row['state'] in {'FINAL','SETTLED','SETTLED_SIGNED_RESULT_LEARNED'}, row
    final=json.loads((root/'runtime/final_artifacts'/(rid+'.json')).read_text())
    assert row['immutable_final_sha256']==final['sha256'], row
    assert row['canonical_availability_verified_before_post'] is True, row
print('ACTUAL_DELIVERED_FINALS_STATUS_PASS')
'''
        env = {k:v for k,v in os.environ.items() if k not in {'PYTHONPATH','GH_TOKEN','GITHUB_TOKEN'}}
        result = subprocess.run([sys.executable,'-I','-c',code,str(root)],cwd=self.tmp,
                                env=env,capture_output=True,text=True,timeout=30)
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)
        self.assertIn('ACTUAL_DELIVERED_FINALS_STATUS_PASS',result.stdout)

    def test_existing_intent_is_not_hidden_by_older_unacknowledged_claim(self):
        from jra_race_day_autopilot import race_status
        rid='KM-JRA-TKY-20261017-R06'
        (self.tmp/'runtime/jra_formal_intents'/(rid+'-LIVE-R1.json')).write_text(json.dumps({'race_id':rid}))
        row=race_status(self.tmp,rid,{'post':'2026-10-17T12:55:00+09:00'},
                        {rid:{'claimed_at':'2026-10-17T12:00:00+09:00','dispatch_state':'CLAIMED_NOT_ACKNOWLEDGED'}},
                        dt.datetime(2026,10,17,12,20,tzinfo=JST))
        self.assertEqual(row['state'],'DISPATCHED_RUNNING')

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / "runtime/jra_race_day_plan").mkdir(parents=True)
        (self.tmp / "runtime/jra_formal_intents").mkdir(parents=True)
        (self.tmp / "runtime/jra_race_day_plan/2026-10-11.json").write_text(json.dumps(
            {"entries": [{"venue": "東京", "races": [11, 12]}, {"venue": "京都", "races": [11]}]}))
        self.sent = []

    def run_at(self, hh, mm, resolve=None):
        now = dt.datetime(2026, 10, 11, hh, mm, tzinfo=JST)
        return tick(self.tmp, "2026-10-11", now,
                    resolve=resolve or (lambda d, v: ("0504202611", RACES)),
                    dispatch=lambda *a: self.sent.append(a))

    def test_window_and_exactly_once(self):
        self.assertEqual(due(dt.datetime(2026, 1, 1, 15, 0, tzinfo=JST), dt.datetime(2026, 1, 1, 13, 0, tzinfo=JST)), "WAIT")
        # R11 post 14:30 -> window 13:25..13:55
        out = self.run_at(13, 45)
        self.assertEqual([o["status"] for o in out if o["race_id"].endswith("R11")], ["DISPATCH", "DISPATCH"])
        self.assertEqual(len(self.sent), 2)
        again = self.run_at(13, 50)
        self.assertTrue(all(o["status"] != "DISPATCH" for o in again if o["race_id"].endswith("R11")))
        self.assertEqual(len(self.sent), 2)
        sched = json.loads((self.tmp / "runtime/jra_race_day_plan/2026-10-11.schedule.json").read_text())
        self.assertEqual(sched["KM-JRA-TKY-20261011-R11"]["post"], "2026-10-11T14:30:00+09:00")

    def test_dispatch_window_endpoints_across_utc_date_boundary(self):
        post = dt.datetime.fromisoformat("2026-11-07T09:45:00+09:00")
        start = dt.datetime.fromisoformat("2026-11-06T23:50:00+00:00")
        close = dt.datetime.fromisoformat("2026-11-07T00:15:00+00:00")
        tick = dt.timedelta(microseconds=1)
        for observed_at, expected in (
            (start - tick, "WAIT"),
            (start, "DISPATCH"),
            (close - tick, "DISPATCH"),
            (close, "DISPATCH"),
            (close + tick, "MISSED_WINDOW"),
        ):
            with self.subTest(observed_at=observed_at):
                self.assertEqual(due(post, observed_at), expected)

    def test_missed_window_never_dispatches_late(self):
        out = self.run_at(14, 40)
        self.assertTrue(all(o["status"] in ("MISSED_WINDOW", "WAIT") for o in out))
        self.assertEqual(self.sent, [])

    def test_unavailable_card_is_reported(self):
        def boom(d, v):
            raise ValueError("JRA_RESOLVER_MEETING_NOT_UNIQUE:")
        out = self.run_at(13, 30, resolve=boom)
        self.assertTrue(all(o["status"].startswith("OFFICIAL_CARD_UNAVAILABLE") for o in out))
        self.assertEqual(self.sent, [])


if __name__ == "__main__":
    unittest.main()


class TestResolverClientRate(unittest.TestCase):
    def test_resolver_uses_a_permitted_polite_rate(self):
        import jra_pedigree_harvest as h
        import jra_race_day_resolver as r
        seen = []
        class Stop(Exception):
            pass
        class Fake(h._Client):
            def __init__(self, delay=1.0):
                super().__init__(delay=delay)  # raises if too fast
                seen.append(delay)
            def get(self, *a, **k):
                raise Stop()
        orig = h._Client
        h._Client = Fake
        try:
            with self.assertRaises(Stop):
                r.resolve_day("2026-10-11", "東京")
        finally:
            h._Client = orig
        self.assertTrue(seen and seen[0] >= 0.7)


class TestAllRacesAndStatus(unittest.TestCase):
    def test_actual_aki_stops_surface_full20_and_bound_nonformal_reference(self):
        from jra_race_day_autopilot import race_status, write_status

        root = Path(__file__).resolve().parents[1]
        observed = dt.datetime(2026, 11, 8, 2, 10, tzinfo=JST)
        for rid, post, cell_count in (
            ('KM-JRA-KYO-20261107-R01', '2026-11-07T10:05:00+09:00', 180),
            ('KM-JRA-TKY-20261107-R07', '2026-11-07T13:15:00+09:00', 360),
        ):
            with self.subTest(race_id=rid), tempfile.TemporaryDirectory() as directory:
                tmp = Path(directory)
                schedule = {'post': post}
                gap = Path('runtime/exact_gaps') / (rid + '-LIVE-R1.json')
                target = Path('runtime/source_candidate_oos') / rid
                reference = target / 'candidate_forecast_brief.json'
                (tmp / gap.parent).mkdir(parents=True)
                shutil.copyfile(root / gap, tmp / gap)
                shutil.copytree(root / target, tmp / target)
                brief = json.loads((tmp / reference).read_text())
                preview_at = dt.datetime.fromisoformat(brief['display_time'])
                live = race_status(tmp, rid, schedule, {}, preview_at)
                self.assertEqual(live['paper_reference']['temporal_class'], 'PRE_START_PREVIEW')
                early = race_status(tmp, rid, schedule, {}, preview_at - dt.timedelta(microseconds=1))
                self.assertNotIn('paper_reference', early)
                result = write_status(tmp, '2026-11-07', observed, {rid: schedule}, {},
                                      formal_runs=[], resolver_runs=[], source_runs=[])
                row = result['races'][0]
                self.assertEqual(row['state'], 'PRODUCTION_BLOCKED')
                self.assertEqual(row['execution_error'], 'AKI_SELECTED_HEAD_WITHOUT_MATERIAL_PAIR')
                self.assertEqual(row['full20'], f'{cell_count}/{cell_count}')
                self.assertEqual(row['paper_reference']['temporal_class'], 'HISTORICAL_REPRINT_ONLY')
                self.assertIs(row['paper_reference']['user_delivery_verified'], False)
                self.assertNotIn('ticket_count', row)
                self.assertIn(f'(../source_candidate_oos/{rid}/candidate_forecast_brief.json)',
                              (tmp / 'runtime/jra_race_day_status/2026-11-07.md').read_text())
                gap_body = json.loads((tmp / gap).read_text())
                gap_body['prepared_numerical_request']['runners'].pop()
                (tmp / gap).write_text(json.dumps(gap_body))
                self.assertNotIn('paper_reference', race_status(tmp, rid, schedule, {}, observed))

    def test_all_races_plan_and_status_index(self):
        tmp = Path(tempfile.mkdtemp())
        (tmp / "runtime/jra_formal_intents").mkdir(parents=True)
        (tmp / "runtime/jra_race_day_plan").mkdir(parents=True)
        (tmp / "runtime/jra_race_day_plan/2026-10-11.json").write_text(json.dumps({"all_races": True}))
        sent = []
        now = dt.datetime(2026, 10, 11, 13, 45, tzinfo=JST)
        out = tick(tmp, "2026-10-11", now, meetings=lambda d: ["東京", "京都"],
                   resolve=lambda d, v: ("x", RACES), dispatch=lambda *a: sent.append(a))
        self.assertEqual(len(out), 24)
        self.assertEqual(sorted(a[:2] for a in sent), [("京都", 11), ("東京", 11)])
        idx = json.loads((tmp / "runtime/jra_race_day_status/2026-10-11.json").read_text())
        states = {r["race_id"]: r["state"] for r in idx["races"]}
        self.assertEqual(states["KM-JRA-TKY-20261011-R11"], "DISPATCHED_RUNNING")
        self.assertEqual(states["KM-JRA-TKY-20261011-R01"], "MISSED_WINDOW")
        self.assertEqual(states["KM-JRA-TKY-20261011-R12"], "WAITING")
        self.assertTrue((tmp / "runtime/jra_race_day_status/2026-10-11.md").exists())

    def test_no_plan_and_no_default_does_nothing(self):
        tmp = Path(tempfile.mkdtemp())
        now = dt.datetime(2026, 10, 11, 13, 30, tzinfo=JST)
        self.assertEqual(tick(tmp, "2026-10-11", now, meetings=lambda d: ["東京"],
                              resolve=lambda d, v: ("x", RACES), dispatch=lambda *a: None), [])

    def test_non_race_day_stops_without_writing(self):
        tmp = Path(tempfile.mkdtemp())
        now = dt.datetime(2026, 10, 13, 8, 30, tzinfo=JST)
        sent = []
        for cache in (None, {}):
            out = tick(tmp, "2026-10-13", now, meetings=lambda d: [], resolve=lambda d, v: ("x", RACES),
                       dispatch=lambda *a: sent.append(a), default_all=True, cache=cache)
            self.assertEqual(out, [{"race_id": "2026-10-13", "status": "NO_OFFICIAL_MEETINGS"}])
        self.assertEqual(sent, [])
        self.assertFalse((tmp / "runtime/jra_race_day_status").exists())
        self.assertFalse((tmp / "runtime/jra_race_day_plan/2026-10-13.state.json").exists())

    def test_calendar_failure_is_reported_not_raised(self):
        tmp = Path(tempfile.mkdtemp())
        def boom(d):
            raise ValueError("JRA_RESOLVER_ENTRY_TOKEN_NOT_FOUND")
        now = dt.datetime(2026, 10, 11, 13, 30, tzinfo=JST)
        out = tick(tmp, "2026-10-11", now, meetings=boom, resolve=lambda d, v: ("x", RACES),
                   dispatch=lambda *a: None, default_all=True)
        self.assertTrue(out[0]["status"].startswith("OFFICIAL_CALENDAR_UNAVAILABLE"))


def test_formal_failure_checkpoint_replaces_running_without_touching_signed_source(tmp_path):
    from jra_single_entry_outcome import record_formal_failure
    from jra_race_day_autopilot import race_status
    rid='KM-JRA-TKY-20261017-R03';eid=rid+'-LIVE-R1'
    intents=tmp_path/'runtime/jra_formal_intents';intents.mkdir(parents=True)
    (intents/(eid+'.json')).write_text('{}')
    req={'family_id':'JRA','race_id':rid,'execution_id':eid,'runners':[{}]*12}
    failure={'run_id':'38990090543','first_failed_stage':'BVI_STATIC_CONSUMPTION_BINDING',
             'error':'BVI_STATIC_PROOF_BINDING_INVALID','exit_code':1,'conclusion':'failure'}
    path=record_formal_failure(tmp_path,req,failure)
    before=path.read_bytes();record_formal_failure(tmp_path,req,failure)
    assert path.read_bytes()==before
    row=race_status(tmp_path,rid,{'post':'2026-10-17T11:05:00+09:00'},
                    {rid:{'dispatched_at':'2026-10-17T10:10:00+09:00'}},dt.datetime(2026,10,17,11,4,tzinfo=JST))
    assert row['state']=='FORMAL_FAILED' and row['formal_exit_code']==1
    assert row['first_blocked_stage']=='BVI_STATIC_CONSUMPTION_BINDING'
    assert not (tmp_path/'runtime/final_artifacts').exists()


def test_early_formal_traceback_is_retained_before_krs(tmp_path):
    import sys
    from jra_single_entry_outcome import FormalFailureCheckpoint
    old=sys.excepthook
    tracker=FormalFailureCheckpoint('request.json',tmp_path)
    tracker.previous_hook=lambda *args:None
    try:
        tracker.mark('BVI_STATIC_CONSUMPTION_BINDING')
        try:raise ValueError('BVI_STATIC_PROOF_BINDING_INVALID')
        except ValueError:tracker.capture(*sys.exc_info())
    finally:sys.excepthook=old
    record=json.loads((tmp_path/'formal_failure.json').read_text())
    assert record['exit_code']==1 and 'Traceback' in record['traceback']
    assert record['first_failed_stage']=='BVI_STATIC_CONSUMPTION_BINDING'


def test_completed_canonical_formal_failure_is_visible_even_without_any_artifact(tmp_path):
    from jra_race_day_autopilot import write_status
    rid='KM-JRA-TKY-20261017-R03';eid=rid+'-LIVE-R1'
    intents=tmp_path/'runtime/jra_formal_intents';intents.mkdir(parents=True)
    (intents/(eid+'.json')).write_text('{}')
    requests=tmp_path/'runtime/requests';requests.mkdir()
    p=requests/(eid+'-FORMAL.json');p.write_text(json.dumps({'family_id':'JRA','race_id':rid}))
    run={'databaseId':38990090543,'displayTitle':'JRA Formal '+p.relative_to(tmp_path).as_posix(),
         'status':'completed','conclusion':'failure','headSha':'be5b8d59e03ac62717af4e5cccd0690f9cb2997f'}
    schedule={rid:{'post':'2026-10-17T11:05:00+09:00'}}
    row=write_status(tmp_path,'2026-10-17',dt.datetime(2026,10,17,11,4,tzinfo=JST),schedule,{},formal_runs=[run])['races'][0]
    assert row['state']=='FORMAL_FAILED' and row['formal_run_id']=='38990090543'
    assert not row['detailed_failure_stage_verified']
    newer={**run,'databaseId':38990090544,'status':'in_progress','conclusion':None}
    row=write_status(tmp_path,'2026-10-17',dt.datetime(2026,10,17,11,4,tzinfo=JST),schedule,{},formal_runs=[run,newer])['races'][0]
    assert row['state']=='DISPATCHED_RUNNING'


def test_expired_source_to_formal_handoff_is_a_technical_failure(tmp_path):
    from base64 import b64encode
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    from execution_store import persist_phase
    from jra_race_day_autopilot import write_status
    from verify_source_envelope import _jdump, sha_obj

    rid='KM-JRA-FKS-20261108-R08'
    eid=rid+'-LIVE-R1'
    runtime=tmp_path/'runtime'
    request={'family_id':'JRA','race_id':rid,'execution_id':eid,
             'prediction_cutoff':'2026-11-08T13:35:00+09:00',
             'external_dispatch_deadline_at':'2026-11-08T13:38:00+09:00'}
    for subdir in ('jra_formal_intents','jra_source_requests'):
        (runtime/subdir).mkdir(parents=True)
        (runtime/subdir/(eid+'.json')).write_text(json.dumps(request))
    artifact=tmp_path/'source'
    artifact.mkdir()
    source={'race_id':rid}
    receipt={'race_id':rid,'family':'JRA','status':'PASS','artifact_sha256':sha_obj(source)}
    key=Ed25519PrivateKey.generate()
    envelope={'receipt':receipt,'receipt_sha256':sha_obj(receipt),'artifact':source,
              'receipt_public_key_b64':b64encode(key.public_key().public_bytes_raw()).decode(),
              'signature':b64encode(key.sign(_jdump(receipt))).decode(),'github_run_id':'42444437712',
              'signer_trust_class':'GITHUB_ACTIONS_EPHEMERAL_ED25519_PLUS_GITHUB_OIDC_ATTESTATION'}
    (artifact/'source_receipt_envelope.json').write_text(json.dumps(envelope))
    persisted=persist_phase(eid,'SOURCE','42444437712',artifact,root=runtime/'executions')
    run={'databaseId':42444437711,'displayTitle':'JRA SOURCE runtime/jra_source_requests/'+eid+'.json',
         'status':'completed','conclusion':'failure'}
    schedule={rid:{'post':'2026-11-08T13:40:00+09:00'}}

    def status(minute):
        return write_status(tmp_path,'2026-11-08',dt.datetime(2026,11,8,13,minute,tzinfo=JST),
                            schedule,{},formal_runs=[],resolver_runs=[],source_runs=[run])['races'][0]

    assert status(37)['state']=='DISPATCHED_RUNNING'
    row=status(38)
    assert row['state']=='FORMAL_FAILED'
    assert row['first_blocked_stage']=='SINGLE_ENTRY_SOURCE_TO_FORMAL_HANDOFF'
    assert row['source_run_id']=='42444437712'
    assert row['source_manifest_sha256']==persisted['latest']['manifest_sha256']
    assert row['source_checkpoint_envelope_signature_verified'] is True
    assert row['detailed_failure_stage_verified'] is False
    assert row['temporal_eligibility'] is False
    assert row['recommendation_pfs'] is None

    (runtime/'requests').mkdir()
    (runtime/'requests'/(eid+'-FORMAL.json')).write_text(json.dumps(request))
    assert status(41)['state']=='DISPATCHED_RUNNING'


def test_display_marks_dispatched_running_after_post_without_touching_state():
    import datetime as dt
    import jra_race_day_autopilot as A
    jst = dt.timezone(dt.timedelta(hours=9))
    row = {"race_id": "KM-JRA-TKY-20261128-R01", "post": "2026-11-28T10:05:00+09:00", "state": "DISPATCHED_RUNNING"}
    A._display_deadline_passed(row, dt.datetime(2026, 11, 28, 10, 0, tzinfo=jst))
    assert "display_state" not in row
    A._display_deadline_passed(row, dt.datetime(2026, 11, 28, 10, 6, tzinfo=jst))
    assert row["state"] == "DISPATCHED_RUNNING" and row["display_state"] == "POST_PASSED_NO_PRE_RACE_FINAL"
    done = {"race_id": "x", "post": "2026-11-28T10:05:00+09:00", "state": "FINAL"}
    A._display_deadline_passed(done, dt.datetime(2026, 11, 28, 11, 0, tzinfo=jst))
    assert "display_state" not in done


def test_research_freeze_dispatch_only_for_waiting_finals_and_throttled(tmp_path):
    import datetime as dt
    import json as _json
    import jra_race_day_autopilot as A
    A._RESEARCH_DISPATCHED.update(at=None, races=frozenset())
    fa = tmp_path / "runtime/final_artifacts"; fa.mkdir(parents=True)
    for r, post in (("R01", "2026-11-29T10:05:00+09:00"), ("R02", "2026-11-29T10:35:00+09:00")):
        (fa / f"KM-JRA-TKY-20261129-{r}.json").write_text(_json.dumps({"scheduled_post_at": post}))
    (tmp_path / "runtime/jra_role_candidate_forward/KM-JRA-TKY-20261129-R02").mkdir(parents=True)
    (tmp_path / "runtime/jra_role_candidate_forward/KM-JRA-TKY-20261129-R02/pre_result.json").write_text("{}")
    calls = []
    run = lambda cmd, **k: calls.append(cmd)
    jst = dt.timezone(dt.timedelta(hours=9))
    t0 = dt.datetime(2026, 11, 29, 9, 30, tzinfo=jst)
    assert A._research_freeze_dispatch(tmp_path, "2026-11-29", t0, run) == ["KM-JRA-TKY-20261129-R01"]
    assert "freeze_only=true" in calls[0]
    assert A._research_freeze_dispatch(tmp_path, "2026-11-29", t0 + dt.timedelta(minutes=5), run) == []
    assert A._research_freeze_dispatch(tmp_path, "2026-11-29", t0 + dt.timedelta(minutes=12), run) == []  # same set, < 20 min
    late = dt.datetime(2026, 11, 29, 10, 2, tzinfo=jst)  # post in 3 min: too late, no dispatch
    A._RESEARCH_DISPATCHED.update(at=None, races=frozenset())
    assert A._research_freeze_dispatch(tmp_path, "2026-11-29", late, run) == []
    assert len(calls) == 1


def test_end_of_day_research_dispatches_once_after_all_terminal(tmp_path):
    import datetime as dt
    import json as _json
    import jra_race_day_autopilot as A
    A._EOD_DISPATCHED.clear()
    d = tmp_path / "runtime/jra_race_day_status"; d.mkdir(parents=True)
    rows = [{"race_id": "a", "post": "2026-11-29T15:40:00+09:00", "state": "SETTLED_SIGNED_RESULT_LEARNED"},
            {"race_id": "b", "post": "2026-11-29T16:25:00+09:00", "state": "FINAL"}]
    (d / "2026-11-29.json").write_text(_json.dumps({"races": rows}))
    calls = []
    run = lambda cmd, **k: calls.append(cmd[3])
    jst = dt.timezone(dt.timedelta(hours=9))
    late = dt.datetime(2026, 11, 29, 17, 30, tzinfo=jst)
    assert A._end_of_day_research_dispatch(tmp_path, "2026-11-29", late, run) == []  # one race not terminal
    rows[1]["state"] = "AKI_NO_BET"
    (d / "2026-11-29.json").write_text(_json.dumps({"races": rows}))
    assert A._end_of_day_research_dispatch(tmp_path, "2026-11-29", dt.datetime(2026, 11, 29, 16, 50, tzinfo=jst), run) == []
    assert A._end_of_day_research_dispatch(tmp_path, "2026-11-29", late, run) == calls == [
        "km-jra-index-research.yml", "km-jra-candidate-auto-postresult-closedloop.yml", "km-jra-multi-primary.yml", "km-jra-rev2-recompute.yml"]
    assert A._end_of_day_research_dispatch(tmp_path, "2026-11-29", late, run) == []  # once per day


def test_loop_waits_for_end_of_day_dispatch_when_all_terminal(tmp_path):
    """2026-11-30 P0: the loop stopped at 16:21 (all terminal) before last post + 40 min, so nothing dispatched."""
    import datetime as dt
    import json as _json
    import jra_race_day_autopilot as A
    A._EOD_DISPATCHED.clear()
    d = tmp_path / "runtime/jra_race_day_status"; d.mkdir(parents=True)
    rows = [{"race_id": "a", "post": "2026-11-30T16:00:00+09:00", "state": "SETTLED_SIGNED_RESULT_LEARNED"},
            {"race_id": "b", "post": "2026-11-30T11:25:00+09:00", "state": "SCOPE_HOLD"}]
    (d / "2026-11-30.json").write_text(_json.dumps({"races": rows}))
    jst = dt.timezone(dt.timedelta(hours=9))
    w = A._eod_wait_seconds(tmp_path, "2026-11-30", dt.datetime(2026, 11, 30, 16, 21, tzinfo=jst))
    assert w is not None and 19 * 60 <= w <= 21 * 60
    assert A._eod_wait_seconds(tmp_path, "2026-11-30", dt.datetime(2026, 11, 30, 17, 0, tzinfo=jst)) == 0.0
    assert A._eod_wait_seconds(tmp_path, "2026-11-30", dt.datetime(2026, 11, 30, 14, 0, tzinfo=jst)) is None  # too far
    rows[0]["state"] = "FINAL"
    (d / "2026-11-30.json").write_text(_json.dumps({"races": rows}))
    assert A._eod_wait_seconds(tmp_path, "2026-11-30", dt.datetime(2026, 11, 30, 16, 21, tzinfo=jst)) is None
    A._EOD_DISPATCHED.add("2026-11-30")
    assert A._eod_wait_seconds(tmp_path, "2026-11-30", dt.datetime(2026, 11, 30, 17, 0, tzinfo=jst)) is None
    A._EOD_DISPATCHED.clear()


def test_end_of_day_dispatch_counts_blocked_races_after_post(tmp_path):
    """2026-12-06 P0: PRODUCTION_BLOCKED / RESOLVER_DEADLINE_EXCEEDED races kept the day non-terminal forever,
    so the 複系主戦 settlement and the other end-of-day workflows were never dispatched."""
    import datetime as dt
    import json as _json
    import jra_race_day_autopilot as A
    A._EOD_DISPATCHED.clear()
    d = tmp_path / "runtime/jra_race_day_status"; d.mkdir(parents=True)
    rows = [{"race_id": "a", "post": "2026-12-06T16:25:00+09:00", "state": "SETTLED_SIGNED_RESULT_LEARNED"},
            {"race_id": "b", "post": "2026-12-06T10:05:00+09:00", "state": "RESOLVER_DEADLINE_EXCEEDED"},
            {"race_id": "c", "post": "2026-12-06T13:40:00+09:00", "state": "PRODUCTION_BLOCKED"}]
    (d / "2026-12-06.json").write_text(_json.dumps({"races": rows}))
    jst = dt.timezone(dt.timedelta(hours=9))
    # before the blocked race's post it may still recover: not terminal
    assert not A._race_terminal(rows[2], dt.datetime(2026, 12, 6, 13, 0, tzinfo=jst))
    assert A._race_terminal(rows[2], dt.datetime(2026, 12, 6, 13, 41, tzinfo=jst))
    assert not A._race_terminal({"state": "FINAL", "post": "2026-12-06T10:00:00+09:00"},
                                dt.datetime(2026, 12, 6, 18, 0, tzinfo=jst))
    calls = []
    run = lambda cmd, **k: calls.append(cmd[3])
    assert A._end_of_day_research_dispatch(tmp_path, "2026-12-06", dt.datetime(2026, 12, 6, 17, 6, tzinfo=jst), run) == [
        "km-jra-index-research.yml", "km-jra-candidate-auto-postresult-closedloop.yml", "km-jra-multi-primary.yml", "km-jra-rev2-recompute.yml"]
    A._EOD_DISPATCHED.clear()
    w = A._eod_wait_seconds(tmp_path, "2026-12-06", dt.datetime(2026, 12, 6, 16, 30, tzinfo=jst))
    assert w is not None and 35 * 60 <= w <= 37 * 60
    A._EOD_DISPATCHED.clear()
