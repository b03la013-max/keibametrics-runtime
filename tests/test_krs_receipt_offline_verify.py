"""KRS 受領のオフライン検証：保存済みの証人つき鍵でだけ合格。改ざん・未知の鍵・別フェーズ・別アルゴリズムは不合格。"""
import base64, copy, glob, json, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'runtime'))
import krs_receipt_offline_verify as V  # noqa: E402

ENVS = sorted(glob.glob(str(ROOT / 'runtime/jra_static_owner_forward_oos/KM-JRA-*-20261012-R*/production_result_receipt.json')))


@pytest.mark.parametrize('path', ENVS)
def test_real_result_receipts_verify(path):
    env = json.loads(Path(path).read_text())['signed_result_envelope']
    assert V.verify_envelope(env, ROOT, phase='RESULT') is True


def _env():
    return json.loads(Path(ENVS[0]).read_text())['signed_result_envelope']


def test_tampered_receipt_rejected():
    e = _env(); e['receipt']['race_id'] = 'KM-JRA-TKY-20990101-R01'
    with pytest.raises(V.OfflineReceiptVerifyError, match='HASH_MISMATCH'):
        V.verify_envelope(e, ROOT)


def test_rehashed_tamper_rejected_by_signature():
    import hashlib
    e = _env(); e['receipt']['status'] = 'PASS '
    e['receipt_sha256'] = hashlib.sha256(V._canonical(e['receipt'])).hexdigest()
    with pytest.raises(V.OfflineReceiptVerifyError, match='SIGNATURE_INVALID'):
        V.verify_envelope(e, ROOT)


def test_unknown_signer_alg_phase_rejected():
    for k, v, m in (('signer_key_id', 'OTHER', 'SIGNER_UNKNOWN'), ('signature_alg', 'HS256', 'ALG_INVALID')):
        e = _env(); e[k] = v
        with pytest.raises(V.OfflineReceiptVerifyError, match=m):
            V.verify_envelope(e, ROOT)
    with pytest.raises(V.OfflineReceiptVerifyError, match='PHASE_MISMATCH'):
        V.verify_envelope(_env(), ROOT, phase='FINAL')


def test_archive_pinned(tmp_path):
    (tmp_path / 'evidence/jra_bvi_phase3_20261017').mkdir(parents=True)
    raw = json.loads((ROOT / V.ARCHIVE).read_text())
    (tmp_path / V.ARCHIVE).write_text(json.dumps(raw))   # 内容が同じでもバイト列が違えば不合格
    with pytest.raises(V.OfflineReceiptVerifyError, match='ARCHIVED_TRUST_INVALID'):
        V.verify_envelope(_env(), tmp_path)


def test_bvi_settle_entry_replaces_only_verify(monkeypatch):
    sys.path.insert(0, str(ROOT / 'scripts'))
    import jra_bvi_settle_offline_verify as W
    import jra_bvi_pipeline_forward_shadow as F
    assert F.call is W.offline_call
    assert W.offline_call('/verify', _env())['valid'] is True
    bad = _env(); bad['signature'] = base64.b64encode(b'x' * 64).decode()
    assert W.offline_call('/verify', bad)['valid'] is False
    with pytest.raises(RuntimeError, match='UNEXPECTED_KRS_CALL'):
        W.offline_call('/final', {})


def test_bound_code_unchanged():
    import hashlib
    pub = json.loads((ROOT / 'runtime/jra_static_owner_forward_oos/models/bvi_env_20261024_5e7f3b31cebd.json').read_text())
    assert all(hashlib.sha256((ROOT / n).read_bytes()).hexdigest() == d for n, d in pub['code_file_sha256'].items())
