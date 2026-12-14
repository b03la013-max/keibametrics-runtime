"""BVI 精算（scripts/jra_bvi_pipeline_forward_shadow.py settle）を、RESULT 受領の再検証だけオフラインに替えて実行する。

なぜ：KRS 入口ゲート（#687・#689、2026-12-13 導入）は race_id KM-JRA-* を含む要求に GitHub OIDC（許可 Workflow 2 つ）を必須とする。
BVI 精算は精算済みの記録も毎回 KRS /verify へ認証なしで再検証していたため、12/13 以降 HTTP 401（BVI_ENV レーン 7 レース、
km-jra-candidate-auto-postresult-closedloop の常時失敗。RT #713 で訂正記録）。ゲートは正しく拒否している。
修復（緩和しない）：
  - ゲートの許可 Workflow は広げない。OIDC を回避しない。
  - 署名の検査は KRS /verify と同じ内容をオフラインで行う：保存済みの証人つき署名鍵（sha256 固定、runtime/krs_receipt_offline_verify.py）・
    鍵 ID 一致・Ed25519・正準ハッシュ・署名・phase=RESULT。1 つでも外れれば {'valid': False}（＝従来どおり BINDING_INVALID で保留）。
  - 凍結コード（BVI-ENV モデルの code_file_sha256 に結ばれた 5 ファイル）は 1 バイトも変えない（policy_fingerprint・事前登録を保つ）。
    この入口から本体の call だけを差し替える。/verify 以外の KRS 呼び出しは無い（あれば止める）。
  - 時間的適格性（BVI_FORWARD_NOT_PRE_CUTOFF_COMMITTED 等）の判定は本体のまま。過去の不適格記録を適格にしない。
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'runtime'), str(ROOT / 'runtime/jra_source_runtime'), str(ROOT / 'scripts')]
import jra_bvi_pipeline_forward_shadow as F  # noqa: E402
from krs_receipt_offline_verify import verify_envelope, OfflineReceiptVerifyError  # noqa: E402


def offline_call(path, payload, timeout=None):
    if path != '/verify':
        raise RuntimeError('BVI_SETTLE_UNEXPECTED_KRS_CALL:' + str(path))
    try:
        return {'valid': verify_envelope(payload, ROOT, phase='RESULT'), 'verifier': 'OFFLINE_ARCHIVED_WITNESSED_SIGNER'}
    except OfflineReceiptVerifyError as exc:
        return {'valid': False, 'error': str(exc), 'verifier': 'OFFLINE_ARCHIVED_WITNESSED_SIGNER'}


F.call = offline_call
if __name__ == '__main__':
    # 本体の settle 分岐と同じ（freeze はこの入口では扱わない）
    import argparse, json
    ap = argparse.ArgumentParser(); ap.add_argument('action', choices=['settle']); ap.add_argument('--environment', action='store_true')
    a = ap.parse_args()
    print(json.dumps(F.settle(include_environment=a.environment), ensure_ascii=False))
