"""KRS サーバーの入口ゲート（中央版 JRA だけを GitHub OIDC で守る）。

既存の KRS アプリ（/opt/km/app.py、エンジン、署名鍵、パラメータ）は一切変えずに包むだけ。
- 本文のどこかに race_id "KM-JRA-..." を含む要求 → GitHub Actions の OIDC トークン必須。
  発行者・署名（GitHub の公開鍵）・audience・許可された Workflow（main）を検証し、外れたら拒否。
- それ以外（地方版・ばんえい版など）→ 今まで通りそのまま通す（挙動を変えない）。
共有シークレットは持たない。
"""
import json
import logging
import os
import time

import jwt
from jwt import PyJWKClient

import app as _km_app  # /opt/km/app.py（既存アプリ・未改変）

ISSUER = "https://token.actions.githubusercontent.com"
JWKS_URL = ISSUER + "/.well-known/jwks"
AUDIENCE = "km-krs-jra"
ALLOWED_WORKFLOWS = frozenset({
    "b03la013-max/keibametrics-runtime/.github/workflows/km-formal-request-runner.yml@refs/heads/main",
    "b03la013-max/keibametrics-private-evidence/.github/workflows/jravan_signed.yml@refs/heads/main",
})
# 名前の付け替え（リポジトリ削除→同名作成）に備え、数値 ID でも照合する。
OWNER_ID = "284565719"
REPOSITORY_IDS = {"b03la013-max/keibametrics-runtime": "1373764421",
                  "b03la013-max/keibametrics-private-evidence": "1457469162"}
ALLOWED_EVENTS = frozenset({"workflow_dispatch", "push", "schedule", "workflow_run"})
PROTECTED_PREFIX = "KM-JRA-"
MAX_BODY = 64 * 1024 * 1024

log = logging.getLogger("km_krs_auth_gate")
logging.basicConfig(level=logging.INFO)
_jwks = PyJWKClient(JWKS_URL, cache_keys=True, lifespan=3600)


def _has_protected_race(obj, depth=0):
    if depth > 12:
        return False
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == "race_id" and isinstance(v, str) and v.startswith(PROTECTED_PREFIX):
                return True
            if isinstance(v, (dict, list)) and _has_protected_race(v, depth + 1):
                return True
    elif isinstance(obj, list):
        return any(_has_protected_race(v, depth + 1) for v in obj if isinstance(v, (dict, list)))
    return False


def is_protected(body: bytes) -> bool:
    if b"KM-JRA-" not in body:
        return False
    try:
        return _has_protected_race(json.loads(body))
    except ValueError:
        return True  # JRA を含むのに JSON として読めない要求は守る側に倒す


def verify_token(auth_header: str, *, jwks_client=None, now=None) -> dict:
    if not auth_header or not auth_header.startswith("Bearer "):
        raise PermissionError("KM_KRS_AUTH_MISSING")
    token = auth_header[7:].strip()
    key = (jwks_client or _jwks).get_signing_key_from_jwt(token).key
    try:
        claims = jwt.decode(token, key, algorithms=["RS256"], audience=AUDIENCE, issuer=ISSUER,
                            options={"require": ["exp", "iat", "iss", "aud", "job_workflow_ref", "repository"]},
                            leeway=30)
    except jwt.PyJWTError as e:
        raise PermissionError("KM_KRS_AUTH_INVALID:" + type(e).__name__)
    wf = claims.get("job_workflow_ref")
    if wf not in ALLOWED_WORKFLOWS:
        raise PermissionError("KM_KRS_AUTH_WORKFLOW_NOT_ALLOWED")
    repo = wf.split("/.github/", 1)[0]
    if (claims.get("repository") != repo
            or str(claims.get("repository_id")) != REPOSITORY_IDS.get(repo)
            or str(claims.get("repository_owner_id")) != OWNER_ID
            or claims.get("ref") != "refs/heads/main"
            or claims.get("workflow_ref") != wf
            or claims.get("event_name") not in ALLOWED_EVENTS):
        raise PermissionError("KM_KRS_AUTH_CLAIMS_MISMATCH")
    return claims


async def _send_json(send, status, payload):
    body = json.dumps(payload).encode()
    await send({"type": "http.response.start", "status": status,
                "headers": [(b"content-type", b"application/json"), (b"content-length", str(len(body)).encode())]})
    await send({"type": "http.response.body", "body": body})


class Gate:
    def __init__(self, inner):
        self.inner = inner

    async def __call__(self, scope, receive, send):
        if scope.get("type") != "http":
            return await self.inner(scope, receive, send)
        chunks, size, more = [], 0, True
        while more:
            msg = await receive()
            if msg["type"] == "http.disconnect":
                return
            chunk = msg.get("body", b"")
            size += len(chunk)
            if size > MAX_BODY:
                return await _send_json(send, 413, {"error": "KM_KRS_BODY_TOO_LARGE"})
            chunks.append(chunk)
            more = msg.get("more_body", False)
        body = b"".join(chunks)
        path = scope.get("path")
        if is_protected(body):
            headers = {k.decode().lower(): v.decode() for k, v in scope.get("headers", [])}
            try:
                c = verify_token(headers.get("authorization", ""))
                log.info("KM_KRS_AUTH PASS path=%s wf=%s run=%s", path, c.get("job_workflow_ref"), c.get("run_id"))
            except Exception as e:  # noqa: BLE001
                reason = str(e) if isinstance(e, PermissionError) else "KM_KRS_AUTH_ERROR:" + type(e).__name__
                log.warning("KM_KRS_AUTH DENY path=%s reason=%s", path, reason)
                return await _send_json(send, 401, {"error": reason})
        sent = False

        async def replay():
            nonlocal sent
            if not sent:
                sent = True
                return {"type": "http.request", "body": body, "more_body": False}
            return await receive()
        return await self.inner(scope, replay, send)


app = Gate(_km_app.app)
try:
    _routes = sorted({f"{','.join(sorted(getattr(r, 'methods', None) or []))} {getattr(r, 'path', '?')}" for r in _km_app.app.routes})
    log.info("KM_KRS_AUTH_GATE ACTIVE protected_prefix=%s routes=%s", PROTECTED_PREFIX, json.dumps(_routes))
except Exception:  # noqa: BLE001
    log.info("KM_KRS_AUTH_GATE ACTIVE (route list unavailable)")
