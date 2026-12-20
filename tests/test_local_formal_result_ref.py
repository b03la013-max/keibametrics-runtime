"""n381: the stored RESULT names the revision that was settled (Revision 2 lives in formal/rev2/)."""
import json

import pytest

from runtime.local_autopilot import run, settle


@pytest.mark.parametrize('rev,want', [(None, 'formal/SAG_02.summary.json'), ('rev2', 'formal/rev2/SAG_02.summary.json')])
def test_prediction_ref_names_the_settled_revision(tmp_path, monkeypatch, rev, want):
    r = {'formal': {'status': 'SIGNED_FINAL', 'final_receipt_sha256': 'f' * 64}, 'formal_effective': rev}
    d = run.formal_dir(tmp_path, r, 'SAG_02')
    d.mkdir(parents=True)
    (d / 'SAG_02.summary.json').write_text(json.dumps({'ranking': ['1'], 'tickets': [], 'signed_final_tickets': [],
                                                       'total_investment': 0, 'signed_final_total_investment': 0}))
    (d / 'SAG_02.final_receipt.json').write_text('{}')
    refs = []

    def fake(res, pred, ref, at=None):
        refs.append(ref)
        if len(refs) == 2:
            raise RuntimeError('stop before the network')
        return {'invest': 0}

    monkeypatch.setattr(settle, 'parse_result', lambda html: {'order': [1, 2, 3]})
    monkeypatch.setattr(settle, 'settle_parsed', fake)
    try:
        run.settle_formal(r, 'SAG_02', tmp_path, '<html>')
    except RuntimeError:
        pass
    assert refs == [want, want + '#signed_final']
