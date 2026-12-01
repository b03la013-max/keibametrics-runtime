from runtime.local_autopilot import run


def test_daily_waits_for_last_review(tmp_path, monkeypatch):
    called = []
    from runtime.local_autopilot import auto_promote
    monkeypatch.setattr(auto_promote, 'load_state', lambda root: called.append(1) or {'last_decision': {'day': 'D'}})
    out = tmp_path / 'D'
    out.mkdir()
    q = {'races': {'A_01': {'status': 'POSTRESULT_DIAGNOSTIC', 'settlement': {}, 'review': {'sha256': 'x'}},
                   'A_02': {'status': 'POSTRESULT_DIAGNOSTIC', 'settlement': {}}}}
    assert run.auto_promotion_daily(q, out) is None
    assert called == []                       # last race not reviewed yet -> daily does not start
    q['races']['A_02']['review_attempts'] = 2  # review exhausted -> daily may proceed
    assert run.auto_promotion_daily(q, out) is None
    assert called == [1]
    q['races']['A_02'].pop('review_attempts')
    q['races']['A_02']['review'] = {'sha256': 'y'}
    run.auto_promotion_daily(q, out)
    assert called == [1, 1]
