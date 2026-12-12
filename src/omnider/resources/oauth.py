from __future__ import annotations

import base64
import hashlib
import secrets
from typing import Any
from urllib.parse import quote

from omnider.errors import OmniderError
from omnider.http import HttpClient

_VERIFIER_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-._~"
def _random_url_safe(length: int) -> str:
    return "".join(secrets.choice(_VERIFIER_ALPHABET) for _ in range(length))


def _code_challenge_s256(verifier: str) -> str:
    digest = hashlib.sha256(verifier.encode("ascii")).digest()
    return base64.urlsafe_b64encode(digest).decode("ascii").rstrip("=")


def _assert_valid_code_verifier(verifier: str) -> None:
    if (
        len(verifier) < 43
        or len(verifier) > 128
        or not all(c in _VERIFIER_ALPHABET for c in verifier)
    ):
        raise OmniderError(
            "code_verifier must be 43–128 characters from [A-Za-z0-9-._~].",
        )


def _normalize_scope(scope: str | list[str]) -> str:
    if isinstance(scope, list):
        parts = [str(item).strip() for item in scope if str(item).strip()]
        return " ".join(parts)
    return str(scope).strip()


def _build_query(query: dict[str, str]) -> str:
    parts = [f"{quote(key, safe='')}={quote(value, safe='')}" for key, value in query.items()]
    return "&".join(parts)


class OAuth:
    """OAuth 2.1 Authorization Code + PKCE (S256)."""

    def __init__(self, http: HttpClient) -> None:
        self._http = http

    def create_authorization_url(
        self,
        *,
        client_id: str,
        redirect_uri: str,
        scope: str | list[str] | None = None,
        state: str | None = None,
        code_verifier: str | None = None,
    ) -> dict[str, str]:
        """Build GET /oauth/authorize URL and PKCE material."""
        client_id = client_id.strip()
        redirect_uri = redirect_uri.strip()
        if not client_id:
            raise OmniderError("client_id is required.")
        if not redirect_uri:
            raise OmniderError("redirect_uri is required.")

        state_out = state.strip() if state and state.strip() else _random_url_safe(32)
        verifier = code_verifier.strip() if code_verifier and code_verifier.strip() else _random_url_safe(64)
        _assert_valid_code_verifier(verifier)
        challenge = _code_challenge_s256(verifier)

        query: dict[str, str] = {
            "response_type": "code",
            "client_id": client_id,
            "redirect_uri": redirect_uri,
            "state": state_out,
            "code_challenge": challenge,
            "code_challenge_method": "S256",
        }
        if scope is not None and scope != "":
            query["scope"] = _normalize_scope(scope)

        url = f"{self._http.base_uri}/oauth/authorize?{_build_query(query)}"
        return {
            "url": url,
            "state": state_out,
            "code_verifier": verifier,
            "code_challenge": challenge,
        }

    def exchange_code(
        self,
        *,
        code: str,
        redirect_uri: str,
        client_id: str,
        code_verifier: str,
    ) -> dict[str, Any]:
        """POST /oauth/token (grant_type=authorization_code)."""
        code = code.strip()
        redirect_uri = redirect_uri.strip()
        client_id = client_id.strip()
        if not code or not redirect_uri or not client_id or not code_verifier:
            raise OmniderError(
                "code, redirect_uri, client_id, and code_verifier are required.",
            )
        return self._http.post_public(
            "/oauth/token",
            {
                "grant_type": "authorization_code",
                "code": code,
                "redirect_uri": redirect_uri,
                "client_id": client_id,
                "code_verifier": code_verifier,
            },
        )

    def refresh(self, *, refresh_token: str, client_id: str) -> dict[str, Any]:
        """POST /oauth/token (grant_type=refresh_token)."""
        refresh_token = refresh_token.strip()
        client_id = client_id.strip()
        if not refresh_token or not client_id:
            raise OmniderError("refresh_token and client_id are required.")
        return self._http.post_public(
            "/oauth/token",
            {
                "grant_type": "refresh_token",
                "refresh_token": refresh_token,
                "client_id": client_id,
            },
        )