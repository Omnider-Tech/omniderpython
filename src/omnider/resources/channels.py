from __future__ import annotations

from typing import Any
from urllib.parse import quote

from omnider.http import HttpClient


class Channels:
    """Channels resource — GET /channels."""

    def __init__(self, http: HttpClient) -> None:
        self._http = http

    def list(self, **params: Any) -> dict[str, Any]:
        """GET /channels"""
        query: dict[str, Any] = {}
        for key in ("page", "platform"):
            if key in params and params[key] is not None:
                query[key] = params[key]
        if "is_active" in params and params["is_active"] is not None:
            active = params["is_active"]
            if isinstance(active, bool):
                query["is_active"] = "true" if active else "false"
            else:
                query["is_active"] = active
        return self._http.get("/channels", query)

    def connection(self, channel_id: str) -> dict[str, Any]:
        """GET /channels/:id/connection"""
        return self._http.get(f"/channels/{quote(channel_id, safe='')}/connection")
