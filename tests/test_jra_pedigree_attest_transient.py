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
