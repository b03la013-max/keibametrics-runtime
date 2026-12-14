"""KRS が署名した受領（RESULT など）を、保存済みの証人つき署名鍵でオフライン検証する。

背景（2026-12-14、ChatGPT 日中指令 P0-04）：KRS 入口ゲート（#687・#689、12/13 導入）は race_id KM-JRA-* を含む要求に
GitHub OIDC（許可 Workflow 2 つだけ）を必須とする。結果後 closed-loop（km-jra-candidate-auto-postresult-closedloop.yml）の
BVI 精算は、精算済みの記録を毎回 KRS /verify へ「認証なし」で再検証していたため HTTP 401 になっていた（ゲートは正しく拒否している）。
修復方針：ゲートの許可範囲は広げない（認証の緩和をしない）。署名の検証も緩めない：
  - 信頼の根は既存の証人つき保存（evidence/jra_bvi_phase3_20261017/runtime_health.json、ファイルの sha256 を固定。
    jra_presentation.archived_trust と同じ根）。派生物の横に置かれた任意の公開鍵は使わない。
  - signer_key_id が保存済みの鍵 ID と一致・Ed25519・receipt_sha256 が正準 JSON の sha256 と一致・署名が正準バイト列で検証できる、
    のすべてを満たさなければ不合格。未知の鍵（鍵の更新後）は不合格（別に証人つき保存を追加するまで通さない）。
"""
import base64, hashlib, json
from pathlib import Path

ARCHIVE = 'evidence/jra_bvi_phase3_20261017/runtime_health.json'
ARCHIVE_SHA256 = 'e39b362fdf7def09e3cfdfb2a1a00e36e1feea2c4c29af75756973b5d3c35628'


class OfflineReceiptVerifyError(ValueError):
    pass


def _canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()


def archived_signer(root):
    raw = (Path(root) / ARCHIVE).read_bytes()
    if hashlib.sha256(raw).hexdigest() != ARCHIVE_SHA256:
        raise OfflineReceiptVerifyError('KRS_ARCHIVED_TRUST_INVALID')
    body = json.loads(raw)['krs']['body']
    signer = body.get('receipt_signer') or {}
    if body.get('status') != 'READY' or signer.get('ready') is not True or not signer.get('key_id') or not signer.get('public_key_b64'):
        raise OfflineReceiptVerifyError('KRS_ARCHIVED_SIGNER_NOT_READY')
    return signer


def verify_envelope(envelope, root, *, phase=None):
    """合格なら True。どれか 1 つでも外れたら OfflineReceiptVerifyError。"""
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
    from cryptography.exceptions import InvalidSignature
    signer = archived_signer(root)
    if not isinstance(envelope, dict) or not isinstance(envelope.get('receipt'), dict):
        raise OfflineReceiptVerifyError('KRS_RECEIPT_ENVELOPE_INVALID')
    receipt = envelope['receipt']
    if envelope.get('signer_key_id') != signer['key_id']:
        raise OfflineReceiptVerifyError('KRS_RECEIPT_SIGNER_UNKNOWN')
    if envelope.get('signature_alg') != 'Ed25519':
        raise OfflineReceiptVerifyError('KRS_RECEIPT_ALG_INVALID')
    if envelope.get('receipt_sha256') != hashlib.sha256(_canonical(receipt)).hexdigest():
        raise OfflineReceiptVerifyError('KRS_RECEIPT_HASH_MISMATCH')
    if phase is not None and receipt.get('phase') != phase:
        raise OfflineReceiptVerifyError('KRS_RECEIPT_PHASE_MISMATCH')
    try:
        Ed25519PublicKey.from_public_bytes(base64.b64decode(signer['public_key_b64'], validate=True)).verify(
            base64.b64decode(envelope.get('signature') or '', validate=True), _canonical(receipt))
    except (InvalidSignature, ValueError) as exc:
        raise OfflineReceiptVerifyError('KRS_RECEIPT_SIGNATURE_INVALID') from exc
    return True
