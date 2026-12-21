"""_attested(): Sigstore の一時的な失敗だけを再試行し、失敗を固定キャッシュしない（fail-closed は維持）。"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "runtime"))
import jra_pedigree_corpus as C  # noqa: E402

TRANSIENT = "\nError: failed to choose verifier based on provided bundle issuer: public good verifier\n"
WRONG = '\nError: verifying with issuer "sigstore.dev"\n'
OK = json.dumps([{"verificationResult": {"verifiedTimestamps": [{"timestamp": "2026-10-01T00:00:00Z"}]}}])


def _setup(monkeypatch, tmp_path, outcomes):
    f = tmp_path / "a.json"
    f.write_text("{}")
    calls = []

    def fake_run(cmd, *a, **k):
        calls.append(cmd)
        o = outcomes[min(len(calls) - 1, len(outcomes) - 1)]
        if o == "TIMEOUT":
            raise subprocess.TimeoutExpired(cmd, 20)
        rc, err = o
        return subprocess.CompletedProcess(cmd, rc, stdout=OK if rc == 0 else "", stderr=err)

    monkeypatch.setenv("GH_TOKEN", "x")
    monkeypatch.setattr(C.subprocess, "run", fake_run)
    monkeypatch.setattr(C, "_attest_sleep", lambda s: None)
    monkeypatch.setattr(C, "_oidc_witnessed", lambda *a, **k: None)
    C._ATTEST_CACHE.clear()
    return f, calls


def test_transient_then_success_is_accepted(monkeypatch, tmp_path):
    f, calls = _setup(monkeypatch, tmp_path, [(1, TRANSIENT), (0, "")])
    assert C._attested(f, signer="s.yml") is True
    assert len(calls) == 2


def test_wrong_signer_is_not_retried_and_cached(monkeypatch, tmp_path):
    f, calls = _setup(monkeypatch, tmp_path, [(1, WRONG), (0, "")])
    assert C._attested(f, signer="s.yml") is False
    assert len(calls) == 1
    assert C._attested(f, signer="s.yml") is False  # 確定の失敗はキャッシュ
    assert len(calls) == 1


def test_persistent_transient_fails_closed_and_is_not_cached(monkeypatch, tmp_path):
    f, calls = _setup(monkeypatch, tmp_path, [(1, TRANSIENT)])
    assert C._attested(f, signer="s.yml") is False
    assert len(calls) == C._ATTEST_TRANSIENT_RETRIES + 1
    assert not C._ATTEST_CACHE
    calls_before = len(calls)
    assert C._attested(f, signer="s.yml") is False  # 次の呼び出しで再検証する
    assert len(calls) > calls_before


def test_timeout_retried_then_success(monkeypatch, tmp_path):
    f, calls = _setup(monkeypatch, tmp_path, ["TIMEOUT", (0, "")])
    assert C._attested(f, signer="s.yml") is True


def test_not_after_still_enforced(monkeypatch, tmp_path):
    from datetime import datetime, timezone
    f, calls = _setup(monkeypatch, tmp_path, [(1, TRANSIENT), (0, "")])
    assert C._attested(f, signer="s.yml", not_after=datetime(2026, 9, 1, tzinfo=timezone.utc)) is False


# --- Astra 独立監査（PR #748 コメント 7807254682）の境界 ---

def test_definite_takes_priority_over_transient_wording(monkeypatch, tmp_path):
    f, calls = _setup(monkeypatch, tmp_path, [(1, WRONG + TRANSIENT), (0, "")])
    assert C._attested(f, signer="s.yml") is False
    assert len(calls) == 1  # 確定不正を含めば再試行しない
    assert C._attested(f, signer="s.yml") is False
    assert len(calls) == 1  # 確定不正はキャッシュ


def test_context_deadline_exceeded_is_transient(monkeypatch, tmp_path):
    f, calls = _setup(monkeypatch, tmp_path, [(1, "\nError: context deadline exceeded\n"), (0, "")])
    assert C._attested(f, signer="s.yml") is True
    assert len(calls) == 2


def test_unknown_failure_rejected_not_retried_not_cached(monkeypatch, tmp_path):
    f, calls = _setup(monkeypatch, tmp_path, [(1, "\nError: something new\n"), (0, "")])
    assert C._attested(f, signer="s.yml") is False
    assert len(calls) == 1
    assert not C._ATTEST_CACHE  # 確定不正と区別（固定しない）
    assert C._attested(f, signer="s.yml") is True  # 再呼び出しで再検証


def test_unexpected_response_shape_rejected_without_crash(monkeypatch, tmp_path):
    f = tmp_path / "a.json"
    f.write_text("{}")
    monkeypatch.setenv("GH_TOKEN", "x")
    monkeypatch.setattr(C, "_attest_sleep", lambda s: None)
    monkeypatch.setattr(C, "_oidc_witnessed", lambda *a, **k: None)
    for bad in ('["x"]', '{"a":1}', '[{"verificationResult":"x"}]',
                '[{"verificationResult":{"verifiedTimestamps":"x"}}]',
                '[{"verificationResult":{"verifiedTimestamps":["x"]}}]'):
        C._ATTEST_CACHE.clear()
        monkeypatch.setattr(C.subprocess, "run",
                            lambda cmd, *a, _b=bad, **k: subprocess.CompletedProcess(cmd, 0, stdout=_b, stderr=""))
        assert C._attested(f, signer="s.yml") is False
        assert not C._ATTEST_CACHE


def test_failure_kind_classification():
    assert C._attest_failure_kind(WRONG) == "DEFINITE"
    assert C._attest_failure_kind(WRONG + TRANSIENT) == "DEFINITE"
    assert C._attest_failure_kind(TRANSIENT) == "TRANSIENT"
    assert C._attest_failure_kind("") == "UNKNOWN"
    assert C._attest_failure_kind(None) == "UNKNOWN"


# --- Astra 追試（PR #748 コメント 7808632349）の境界 ---

def test_mixed_error_lines_are_unknown_not_retried(monkeypatch, tmp_path):
    for mixed in ("\nError: signer workflow does not match\nError: timeout\n",
                  "\nError: certificate has expired\nError: 503 Service Unavailable\n",
                  "\nError: unsupported issuer\n" + TRANSIENT):
        f, calls = _setup(monkeypatch, tmp_path, [(1, mixed), (0, "")])
        assert C._attest_failure_kind(mixed) == "UNKNOWN"
        assert C._attested(f, signer="s.yml") is False
        assert len(calls) == 1  # 再試行しない
        assert not C._ATTEST_CACHE  # 未確定に戻す（固定しない）


def test_pure_transient_multi_line_still_retried():
    assert C._attest_failure_kind("\nError: timeout\nError: context deadline exceeded\n") == "TRANSIENT"


def test_false_or_empty_dict_response_rejected_not_cached(monkeypatch, tmp_path):
    f = tmp_path / "a.json"
    f.write_text("{}")
    monkeypatch.setenv("GH_TOKEN", "x")
    monkeypatch.setattr(C, "_attest_sleep", lambda s: None)
    monkeypatch.setattr(C, "_oidc_witnessed", lambda *a, **k: None)
    for bad in ('[{"verificationResult": false}]',
                '[{"verificationResult": {"verifiedTimestamps": {}}}]',
                '[{"verificationResult": {}}]', '[{}]'):
        C._ATTEST_CACHE.clear()
        monkeypatch.setattr(C.subprocess, "run",
                            lambda cmd, *a, _b=bad, **k: subprocess.CompletedProcess(cmd, 0, stdout=_b, stderr=""))
        assert C._attested(f, signer="s.yml") is False, bad
        assert not C._ATTEST_CACHE, bad


# --- Astra 追試 2（PR #748 コメント 7809241377）：行内の競合 ---

def test_within_line_conflicts_are_unknown(monkeypatch, tmp_path):
    for line in ("wrong signer: timeout",
                 "x509: certificate has expired or is not yet valid: 503 Service Unavailable",
                 "failed to choose verifier based on provided bundle issuer: unsupported issuer"):
        for err in (line, "Error: " + line, "\nError: " + line + "\n"):
            assert C._attest_failure_kind(err) == "UNKNOWN", err
            f, calls = _setup(monkeypatch, tmp_path, [(1, err), (0, "")])
            assert C._attested(f, signer="s.yml") is False
            assert len(calls) == 1
            assert not C._ATTEST_CACHE


def test_observed_transient_line_still_transient():
    observed = ("\nError: failed to choose verifier based on provided bundle issuer: "
                "public good verifier is not available (initialization may have failed)\n")
    assert C._attest_failure_kind(observed) == "TRANSIENT"
    assert C._attest_failure_kind("Error: context deadline exceeded") == "TRANSIENT"
