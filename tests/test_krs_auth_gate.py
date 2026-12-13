import asyncio, json, sys, time, types
from pathlib import Path

import jwt
from cryptography.hazmat.primitives.asymmetric import rsa

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime" / "krs_auth_gate"))


async def _inner(scope, receive, send):
    msg = await receive()
    await send({"type": "http.response.start", "status": 200, "headers": []})
    await send({"type": "http.response.body", "body": b"OK:" + msg.get("body", b"")})

sys.modules["app"] = types.SimpleNamespace(app=types.SimpleNamespace(routes=[]))
import km_krs_auth_gate as G  # noqa: E402

KEY = rsa.generate_private_key(public_exponent=65537, key_size=2048)


class FakeJWKS:
    def get_signing_key_from_jwt(self, token):
        return types.SimpleNamespace(key=KEY.public_key())


def tok(wf="b03la013-max/keibametrics-private-evidence/.github/workflows/jravan_signed.yml@refs/heads/main",
        aud=G.AUDIENCE, iss=G.ISSUER, key=KEY, exp=600, **extra):
    now = int(time.time())
    repo = wf.split("/.github")[0]
    c = {"iss": iss, "aud": aud, "iat": now, "exp": now + exp, "job_workflow_ref": wf, "workflow_ref": wf,
         "repository": repo, "repository_id": G.REPOSITORY_IDS.get(repo, "1"), "repository_owner_id": G.OWNER_ID,
         "ref": "refs/heads/main", "event_name": "workflow_dispatch", "run_id": "1"}
    c.update(extra)
    return jwt.encode(c, key, algorithm="RS256")


def call(body, auth=None):
    G._jwks = FakeJWKS()
    gate = G.Gate(_inner)
    sent, out = [False], []

    async def receive():
        sent[0] = True
        return {"type": "http.request", "body": body, "more_body": False}

    async def send(m):
        out.append(m)
    hdr = [(b"authorization", ("Bearer " + auth).encode())] if auth else []
    asyncio.run(gate({"type": "http", "path": "/krs/execute", "headers": hdr}, receive, send))
    return out[0]["status"], out[1]["body"]


JRA = json.dumps({"race": {"race_id": "KM-JRA-HSN-20261213-R05"}}).encode()
NAR = json.dumps({"race": {"race_id": "KM-NAR-URW-20261213-R05"}}).encode()


def test_non_jra_passthrough_without_token():
    assert call(NAR) == (200, b"OK:" + NAR)


def test_jra_without_token_denied():
    s, b = call(JRA)
    assert s == 401 and b"KM_KRS_AUTH_MISSING" in b


def test_jra_with_allowed_workflow_passes_body_unchanged():
    assert call(JRA, tok()) == (200, b"OK:" + JRA)


def test_jra_wrong_workflow_denied():
    s, b = call(JRA, tok(wf="b03la013-max/keibametrics-runtime/.github/workflows/other.yml@refs/heads/main"))
    assert s == 401 and b"WORKFLOW_NOT_ALLOWED" in b


def test_jra_non_main_ref_denied():
    s, _ = call(JRA, tok(wf="b03la013-max/keibametrics-private-evidence/.github/workflows/jravan_signed.yml@refs/heads/x"))
    assert s == 401


def test_jra_wrong_audience_issuer_key_expired_denied():
    other = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    for t in (tok(aud="x"), tok(iss="https://evil"), tok(key=other), tok(exp=-120)):
        assert call(JRA, t)[0] == 401


def test_nested_receipt_race_id_protected():
    body = json.dumps({"receipt": {"receipt": {"race_id": "KM-JRA-NKY-20261213-R06"}}}).encode()
    assert call(body)[0] == 401


def test_claims_must_match_numeric_ids_ref_and_event():
    for bad in ({"repository_id": "999"}, {"repository_owner_id": "999"}, {"ref": "refs/heads/x"},
                {"event_name": "pull_request"}, {"repository": "evil/keibametrics-private-evidence"},
                {"workflow_ref": "b03la013-max/keibametrics-private-evidence/.github/workflows/other.yml@refs/heads/main"}):
        s, b = call(JRA, tok(**bad))
        assert s == 401 and b"KM_KRS_AUTH_CLAIMS_MISMATCH" in b
