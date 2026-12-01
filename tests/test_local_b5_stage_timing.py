import json
from datetime import datetime, timedelta, timezone

from runtime.local_autopilot import stage_timing as st

JST = timezone(timedelta(hours=9))


def test_record_stages_and_margin():
    saved = datetime(2026, 12, 1, 15, 0, 0, tzinfo=JST)
    o = st.record(0.0, 1.5, 2.0, 5.0, 5.25, saved.isoformat(), saved + timedelta(minutes=3),
                  (saved - timedelta(seconds=10)).isoformat())
    assert o['fetch_s'] == 1.5 and o['compute_s'] == 0.5 and o['shadow_s'] == 3.0 and o['render_write_s'] == 0.25
    assert o['total_s'] == 5.25 and o['margin_to_cutoff_s'] == 180.0 and o['source_age_at_save_s'] == 10.0
    assert o['slowest_stage'] == 'shadow_s' and o['evidence_only'] is True


def test_summary_counts_after_and_near_cutoff(tmp_path):
    def ed(m, sh):
        return {'edition': 'P1', 'stage_timing': {'status': 'OK', 'fetch_s': 1, 'compute_s': 1, 'shadow_s': sh,
                                                    'render_write_s': .1, 'total_s': 2 + sh, 'margin_to_cutoff_s': m,
                                                    'slowest_stage': 'shadow_s' if sh > 1 else 'fetch_s'}}
    q = {'races': {'A_01': {'editions': [ed(600, 3), ed(-20, 4)]}, 'A_02': {'editions': [ed(60, .5), {'edition': 'X'}]}}}
    o = st.summarize(q)
    assert o['editions'] == 3 and o['after_cutoff'] == 1 and o['near_cutoff'] == 1
    assert o['close_calls'][0]['race'] == 'A_01' and o['close_calls'][0]['margin_s'] == -20
    assert o['slowest_stage_counts'] == {'shadow_s': 2, 'fetch_s': 1}
    (tmp_path / 'queue.json').write_text(json.dumps(q))
    w = st.write_daily(tmp_path)
    assert json.loads((tmp_path / 'review' / 'stage_timing.json').read_text()) == w


def test_no_data():
    assert st.summarize({})['status'] == 'NO_DATA'


def test_run_predict_records_stage_timing_without_touching_ticket():
    src = open('runtime/local_autopilot/run.py').read()
    i = src.index("'stage_timing': stages")
    # recorded on the edition after the ticket sha was computed; ticket inputs are untouched
    assert src.index('ticket_sha') < i
    assert 'stage_timing.write_daily(out)' in src
