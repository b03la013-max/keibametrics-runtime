"""12/03 反省（司令部19 RED-5/P0）：G017 の生成根拠 19件 82,680円と日次集計 20件 86,950円の差。
候補生成が前回の実行の daily_summary.json（36R 中 35R、complete_day false）を読んでいた。"""
import json

from runtime.local_autopilot import auto_candidates as ac, run


def _write(tmp, day, races, complete, count):
    d = tmp / day / 'review'
    d.mkdir(parents=True, exist_ok=True)
    (d / 'daily_summary.json').write_text(json.dumps({
        'races': races, 'complete_day': complete,
        'improvement_priority': [{'id': 'P1:HIT_BUT_LOSS', 'tier': 'P1', 'count': count, 'impact_yen': 1000 * count}]}))


def test_origin_records_summary_source(tmp_path):
    _write(tmp_path, '2026-12-03', 36, True, 20)
    res = ac.daily(tmp_path, '2026-12-03')
    c = ac.load(tmp_path)['candidates'][res['new'][0]]
    src = c['origin']['source']['daily_summary.json']
    assert src['races'] == 36 and src['complete_day'] is True and len(src['sha256']) == 64
    assert c['origin']['count'] == 20
    assert c['origin']['source']['formal_eval.json'] is None


def test_refresh_runs_before_decide(tmp_path, monkeypatch):
    order = []
    from runtime.local_autopilot import auto_promote, auto_candidates, review, formal_eval
    monkeypatch.setattr(auto_promote, 'load_state', lambda root: {})
    monkeypatch.setattr(review, 'write_daily', lambda out, q: order.append('summary'))
    monkeypatch.setattr(formal_eval, 'write_daily', lambda out: order.append('formal_eval'))

    def decide(root, day):
        order.append('decide')
        return {'day': day}
    monkeypatch.setattr(auto_promote, 'decide', decide)
    monkeypatch.setattr(auto_promote, 'md', lambda rec: '')
    monkeypatch.setattr(auto_candidates, 'daily', lambda root, day, rec: order.append('generate') or {'new': [], 'retired': []})
    monkeypatch.setattr(auto_candidates, 'md', lambda root, gen: '')
    out = tmp_path / '2026-12-03'
    out.mkdir()
    q = {'races': {'A_01': {'status': 'POSTRESULT_DIAGNOSTIC', 'settlement': {}, 'review': {'sha256': 'x'}}}}
    try:
        run.auto_promotion_daily(q, out)
    except Exception:
        pass
    assert order[:4] == ['summary', 'formal_eval', 'decide', 'generate']


def test_refresh_failure_does_not_block(tmp_path, monkeypatch):
    from runtime.local_autopilot import review, formal_eval

    def boom(*a):
        raise RuntimeError('x')
    monkeypatch.setattr(review, 'write_daily', boom)
    monkeypatch.setattr(formal_eval, 'write_daily', boom)
    run.refresh_day_inputs(tmp_path, {'races': {}})   # logs and returns
