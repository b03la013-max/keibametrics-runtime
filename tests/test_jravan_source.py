"""JRA-VAN 経路の SOURCE（jravan_source）の検証。データは架空（実在の JV-Data を含めない）。"""
import base64, hashlib, sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "runtime" / "jra_source_runtime"))
import jravan_source as J  # noqa: E402


def rec(kind, length, fields):
    b = bytearray(b" " * length)
    b[0:2] = kind.encode()
    for pos, val in fields.items():
        v = val.encode("cp932") if isinstance(val, str) else val
        b[pos - 1:pos - 1 + len(v)] = v
    return bytes(b)


KEY = {12: "2099", 16: "0101", 20: "06", 22: "01", 24: "01", 26: "11"}  # 2099-01-01 中山 11R（架空）


def ra(key=KEY, post="1530", kubun="2"):
    return rec("RA", 1272, {3: kubun, **key, 33: "テストステークス", 632: "999", 698: "1200", 706: "10", 874: post, 884: "03",
                            888: "1", 889: "1", 890: "1"})


def se(no, hid, key=KEY, kubun="2", finish="00", jockey="01001", trainer="01101"):
    return rec("SE", 555, {3: kubun, **key, 28: "1", 29: f"{no:02d}", 31: hid, 41: f"テストウマ{no}", 79: "1", 83: "04",
                           86: trainer, 91: "調教師", 289: "570", 297: jockey, 307: "騎手", 325: "480", 328: "+", 329: "004",
                           332: "0", 335: finish})


def ent(raws):
    return [{"b64": base64.b64encode(r).decode(), "sha256": hashlib.sha256(r).hexdigest()} for r in raws]


def bundle(**over):
    recs = {"RA": ent([ra()]), "SE": ent([se(1, "2095100001"), se(2, "2095100002"), se(3, "2095100003")])}
    past_key = {**KEY, 16: "1201", 12: "2098", 26: "05"}
    recs["PAST_RA"] = ent([ra(key=past_key, kubun="7")])
    recs["PAST_SE"] = ent([se(1, "2095100001", key=past_key, kubun="7", finish="02")])
    recs.update(over)
    return {"race_id": "KM-JRA-NKY-20990101-R11", "collected_at": "2099-01-01T14:50:00+09:00", "records": recs}


def test_build_from_raw_records_and_reparse():
    art = J.build_artifact(bundle(), "2099-01-01T15:00:00+09:00")
    assert art["race_id"] == "KM-JRA-NKY-20990101-R11"
    assert art["jra_race_context"]["race_class"] == "オープン" and art["jra_race_context"]["surface"] == "芝"
    r1 = art["jra_official_race_card_detail"]["runners"][0]
    assert r1["recent_runs"][0]["finish"] == 2 and r1["recent_runs"][0]["date"] == "2098-12-01"
    assert all(s["cutoff_relation"] == "PRE_CUTOFF" for s in art["sources"])
    ok, errs = J.verify_artifact_raw(art)
    assert ok, errs


def test_rejects_collection_after_cutoff():
    with pytest.raises(J.JravanSourceError, match="AFTER_CUTOFF"):
        J.build_artifact(bundle(), "2099-01-01T14:40:00+09:00")


def test_rejects_other_race_runner():
    other = {**KEY, 26: "10"}
    b = bundle(SE=ent([se(1, "2095100001"), se(2, "2095100002", key=other)]))
    with pytest.raises(J.JravanSourceError, match="RUNNER_RACE_MISMATCH"):
        J.build_artifact(b, "2099-01-01T15:00:00+09:00")


def test_rejects_result_in_card():
    b = bundle(SE=ent([se(1, "2095100001", kubun="7", finish="01"), se(2, "2095100002")]))
    with pytest.raises(J.JravanSourceError, match="FUTURE_RESULT"):
        J.build_artifact(b, "2099-01-01T15:00:00+09:00")


def test_rejects_past_run_on_or_after_target_day():
    b = bundle(PAST_SE=ent([se(1, "2095100001", key={**KEY, 26: "05"}, kubun="7", finish="01")]))
    with pytest.raises(J.JravanSourceError, match="PAST_RUN_NOT_BEFORE_TARGET"):
        J.build_artifact(b, "2099-01-01T15:00:00+09:00")


def test_rejects_tampered_record():
    b = bundle()
    b["records"]["SE"][0]["sha256"] = "0" * 64
    with pytest.raises(J.JravanSourceError, match="HASH_INVALID"):
        J.build_artifact(b, "2099-01-01T15:00:00+09:00")


def test_race_identity_must_match():
    b = bundle()
    b["race_id"] = "KM-JRA-NKY-20990101-R10"
    with pytest.raises(J.JravanSourceError, match="RACE_IDENTITY"):
        J.build_artifact(b, "2099-01-01T15:00:00+09:00")


def test_app_signs_pass_and_verifies(monkeypatch):
    pytest.importorskip("fastapi")
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    from cryptography.hazmat.primitives import serialization
    raw = Ed25519PrivateKey.generate().private_bytes(serialization.Encoding.Raw, serialization.PrivateFormat.Raw,
                                                    serialization.NoEncryption())
    import app as A
    monkeypatch.setattr(A, "PRIVATE_B64", base64.b64encode(raw).decode())
    b = bundle()
    b["records"]["UM"] = []
    env = A.source_acquire_jravan({"family_id": "JRA", "race_id": b["race_id"], "prediction_cutoff": "2099-01-01T15:00:00+09:00",
                                   "jravan_bundle": b})
    assert A.verify_envelope(env)
    # 人物マスタが無いので formal_ready は False（署名つきの FAIL）
    assert env["receipt"]["status"] == "FAIL"
    assert "jravan_source_sha256" in env["receipt"]["runtime_hashes"]


def _signed_env(monkeypatch, trust, provider_override=None):
    pytest.importorskip("fastapi")
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    from cryptography.hazmat.primitives import serialization
    raw = Ed25519PrivateKey.generate().private_bytes(serialization.Encoding.Raw, serialization.PrivateFormat.Raw,
                                                    serialization.NoEncryption())
    import app as A
    monkeypatch.setattr(A, "PRIVATE_B64", base64.b64encode(raw).decode())
    b = bundle()
    art = J.build_artifact(b, "2099-01-01T15:00:00+09:00")
    if provider_override is not None:
        art["provider"] = provider_override
    env = A.signed_receipt(art["race_id"], "PASS", art)
    env["receipt_public_key_b64"] = A._public_b64()
    env["signer_trust_class"] = trust
    return env


def test_envelope_trust_class_is_bound_to_provider(monkeypatch):
    from verify_source_envelope import verify_payload
    env = _signed_env(monkeypatch, "PRIVATE_GHA_EPHEMERAL_ED25519_PLUS_GITHUB_OIDC_WITNESS_JRAVAN")
    assert verify_payload(env)["valid"] is True
    # JRA-VAN の信頼区分を公式経路の成果物に付けても通らない
    bad = _signed_env(monkeypatch, "PRIVATE_GHA_EPHEMERAL_ED25519_PLUS_GITHUB_OIDC_WITNESS_JRAVAN", provider_override="OFFICIAL")
    with pytest.raises(ValueError, match="TRUST_CLASS_INVALID"):
        verify_payload(bad)
    # JRA-VAN の成果物に公式経路の信頼区分を付けても通らない
    bad2 = _signed_env(monkeypatch, "GITHUB_ACTIONS_EPHEMERAL_ED25519_PLUS_GITHUB_OIDC_ATTESTATION")
    with pytest.raises(ValueError, match="TRUST_CLASS_INVALID"):
        verify_payload(bad2)


def test_jravan_attestation_requires_private_repo_witness(monkeypatch, tmp_path):
    import json
    import verify_source_attestation as V
    env = _signed_env(monkeypatch, "PRIVATE_GHA_EPHEMERAL_ED25519_PLUS_GITHUB_OIDC_WITNESS_JRAVAN")
    env.update(github_repository="b03la013-max/keibametrics-private-evidence", github_sha="a" * 40, github_run_id="123")
    p = tmp_path / "source_receipt_envelope.json"
    p.write_text(json.dumps(env, ensure_ascii=False))
    with pytest.raises(RuntimeError, match="OIDC_WITNESS_REQUIRED"):
        V.verify(p)
    env["github_repository"] = "someone/else"
    p.write_text(json.dumps(env, ensure_ascii=False))
    with pytest.raises(RuntimeError, match="CONTEXT_INVALID"):
        V.verify(p)
