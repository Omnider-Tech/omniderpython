from __future__ import annotations

from typing import Any
from urllib.parse import quote

import httpx

from omnider.errors import OmniderApiError, OmniderError


def _build_query(query: dict[str, Any] | None) -> str:
    if not query:
        return ""
    parts: list[str] = []
    for key, value in query.items():
        if value is None:
            continue
        if isinstance(value, (list, tuple)):
            for item in value:
                if item is None:
                    continue
                parts.append(f"{quote(str(key), safe='')}={quote(str(item), safe='')}")
            continue
        if isinstance(value, bool):
            value = "1" if value else "0"
        parts.append(f"{quote(str(key), safe='')}={quote(str(value), safe='')}")
    return "&".join(parts)


def _message_from_body(body: dict[str, Any] | str | None, status: int) -> str:
    if isinstance(body, dict):
        err = body.get("error")
        if isinstance(err, str) and err:
            return err
        msg = body.get("message")
        if isinstance(msg, str) and msg:
            return msg
    if isinstance(body, str) and body:
        return body
    return f"Omnider API request failed with status {status}"


class HttpClient:
    def __init__(
        self,
        *,
        base_uri: str,
        api_key: str,
        timeout: float = 30.0,
        client: httpx.Client | None = None,
    ) -> None:
        self.base_uri = base_uri.rstrip("/")
        self.api_key = api_key
        self._owns_client = client is None
        self._client = client or httpx.Client(
            base_url=self.base_uri + "/",
            timeout=timeout,
            headers={"Accept": "application/json"},
        )

    def close(self) -> None:
        if self._owns_client:
            self._client.close()

    def request(
        self,
        method: str,
        path: str,
        *,
        query: dict[str, Any] | None = None,
        body: dict[str, Any] | None = None,
        public: bool = False,
    ) -> dict[str, Any]:
        uri = path.lstrip("/")
        qs = _build_query(query)
        if qs:
            uri = f"{uri}&{qs}" if "?" in uri else f"{uri}?{qs}"

        headers: dict[str, str] = {}
        if not public and self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
            headers["X-API-Token"] = self.api_key
        content = None
        if body is not None:
            headers["Content-Type"] = "application/json"
            content = body

        try:
            response = self._client.request(method, uri, json=content, headers=headers)
        except httpx.TimeoutException as exc:
            raise OmniderError(f"Omnider API request timed out") from exc
        except httpx.HTTPError as exc:
            raise OmniderError(str(exc)) from exc

        parsed: dict[str, Any] | str | None = None
        text = response.text
        if text:
            try:
                decoded = response.json()
                parsed = decoded if isinstance(decoded, dict) else text
            except ValueError:
                parsed = text

        if response.is_error:
            raise OmniderApiError(
                _message_from_body(parsed, response.status_code),
                response.status_code,
                parsed,
            )

        if parsed is None:
            return {}
        if isinstance(parsed, str):
            return {"raw": parsed}
        return parsed

    def get(self, path: str, query: dict[str, Any] | None = None) -> dict[str, Any]:
        return self.request("GET", path, query=query)

    def post(self, path: str, body: dict[str, Any] | None = None) -> dict[str, Any]:
        return self.request("POST", path, body=body)

    def post_public(self, path: str, body: dict[str, Any] | None = None) -> dict[str, Any]:
        """POST without Authorization / X-API-Token (OAuth token endpoint)."""
        return self.request("POST", path, body=body, public=True)

    def put(self, path: str, body: dict[str, Any] | None = None) -> dict[str, Any]:
        return self.request("PUT", path, body=body)

    def patch(self, path: str, body: dict[str, Any] | None = None) -> dict[str, Any]:
        return self.request("PATCH", path, body=body)

    def delete(self, path: str, query: dict[str, Any] | None = None) -> dict[str, Any]:
        return self.request("DELETE", path, query=query)
