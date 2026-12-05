from runtime.local_autopilot import review


def test_verified_flag_without_result_refs_is_flagged():
    # ChatGPT 12/05 全24R RED-1: verified=true and RESULT SHA null must not coexist (17R read an undelivered Rev2).
    refs = {'result_receipt_verified': True, 'result_receipt_sha256': None, 'signed_final_settlement': None,
            'final_receipt_sha256': 'abc'}
    assert review.result_ref_gaps(refs) == ['result_receipt_sha256', 'signed_final_settlement']


def test_consistent_or_unverified_refs_are_not_flagged():
    ok = {'result_receipt_verified': True, 'result_receipt_sha256': 'r', 'signed_final_settlement': {'payout': 0},
          'final_receipt_sha256': 'f'}
    assert review.result_ref_gaps(ok) == []
    assert review.result_ref_gaps({'result_receipt_verified': False}) == []   # handled by RESULT_RECEIPT_UNVERIFIED
    assert review.result_ref_gaps(None) == []


def test_build_raises_the_p0_proposal():
    import inspect
    src = inspect.getsource(review.build)
    assert "P0:RESULT_REF_INCONSISTENT" in src and 'result_ref_gaps(formal' in src
