from __future__ import annotations

import json
from urllib.parse import parse_qs, urlparse

import httpx
import pytest

from omnider import OmniderClient, OmniderError

RFC7636_VERIFIER = "dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk"
RFC7636_CHALLENGE = "E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM"


def test_create_authorization_url_pkce_rfc7636() -> None:
    client = OmniderClient("", base_uri="https://rest.example.test")
    result = client.oauth.create_authorization_url(
        client_id="omnider-mcp",
        redirect_uri="https://app.example.com/oauth/callback",
        scope=["contacts:list", "messages:send"],
        state="demo-state",
        code_verifier=RFC7636_VERIFIER,
    )
    assert result["code_verifier"] == RFC7636_VERIFIER
    assert result["code_challenge"] == RFC7636_CHALLENGE
    assert result["state"] == "demo-state"

    parsed = urlparse(result["url"])
    assert parsed.scheme == "https"
    assert parsed.netloc == "rest.example.test"
    assert parsed.path == "/oauth/authorize"
    qs = parse_qs(parsed.query)
    assert qs["response_type"] == ["code"]
    assert qs["client_id"] == ["omnider-mcp"]
    assert qs["redirect_uri"] == ["https://app.example.com/oauth/callback"]
    assert qs["scope"] == ["contacts:list messages:send"]
    assert qs["state"] == ["demo-state"]
    assert qs["code_challenge"] == [RFC7636_CHALLENGE]
    assert qs["code_challenge_method"] == ["S256"]
    client.close()


def test_create_authorization_url_requires_client_id() -> None:
    client = OmniderClient("", base_uri="https://rest.example.test")
    with pytest.raises(OmniderError):
        client.oauth.create_authorization_url(
            client_id="",
            redirect_uri="https://app.example.com/cb",
        )
    client.close()


def test_exchange_code_posts_without_auth_headers() -> None:
    captured: dict[str, object] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        captured["method"] = request.method
        captured["path"] = request.url.path
        captured["authorization"] = request.headers.get("Authorization")
        captured["api_token"] = request.headers.get("X-API-Token")
        captured["body"] = json.loads(request.content.decode())
        return httpx.Response(
            200,
            json={
                "access_token": "access-1",
                "token_type": "Bearer",
                "expires_in": 3600,
                "refresh_token": "refresh-1",
                "scope": "contacts:list",
            },
        )

    transport_client = httpx.Client(
        base_url="https://rest.example.test/",
        transport=httpx.MockTransport(handler),
        headers={"Accept": "application/json"},
    )
    client = OmniderClient(
        "",
        base_uri="https://rest.example.test",
        http_client=transport_client,
    )
    res = client.oauth.exchange_code(
        code="auth-code",
        redirect_uri="https://app.example.com/oauth/callback",
        client_id="omnider-mcp",
        code_verifier=RFC7636_VERIFIER,
    )
    assert res["access_token"] == "access-1"
    assert captured["method"] == "POST"
    assert captured["path"] == "/oauth/token"
    assert captured["authorization"] is None
    assert captured["api_token"] is None
    assert captured["body"] == {
        "grant_type": "authorization_code",
        "code": "auth-code",
        "redirect_uri": "https://app.example.com/oauth/callback",
        "client_id": "omnider-mcp",
        "code_verifier": RFC7636_VERIFIER,
    }
    client.close()


def test_refresh_posts_refresh_grant() -> None:
    captured: dict[str, object] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        captured["body"] = json.loads(request.content.decode())
        return httpx.Response(
            200,
            json={
                "access_token": "access-2",
                "token_type": "Bearer",
                "expires_in": 3600,
                "refresh_token": "refresh-2",
            },
        )

    transport_client = httpx.Client(
        base_url="https://rest.example.test/",
        transport=httpx.MockTransport(handler),
    )
    client = OmniderClient(
        "",
        base_uri="https://rest.example.test",
        http_client=transport_client,
    )
    res = client.oauth.refresh(refresh_token="refresh-1", client_id="omnider-mcp")
    assert res["access_token"] == "access-2"
    assert captured["body"] == {
        "grant_type": "refresh_token",
        "refresh_token": "refresh-1",
        "client_id": "omnider-mcp",
    }
    client.close()