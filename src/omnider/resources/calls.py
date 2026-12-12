from __future__ import annotations

from typing import Any
from urllib.parse import quote

from omnider.http import HttpClient


class Calls:
    """Calls resource — @see omniderrest/routes/callRoutes.js"""

    def __init__(self, http: HttpClient) -> None:
        self._http = http

    def list(
        self,
        *,
        page: int | None = None,
        limit: int | None = None,
        channel_id: str | None = None,
        direction: str | None = None,
        status: str | None = None,
        from_: str | None = None,
        to: str | None = None,
    ) -> dict[str, Any]:
        """GET /calls"""
        query: dict[str, Any] = {}
        if page is not None:
            query["page"] = page
        if limit is not None:
            query["limit"] = limit
        if channel_id is not None:
            query["channel_id"] = channel_id
        if direction is not None:
            query["direction"] = direction
        if status is not None:
            query["status"] = status
        if from_ is not None:
            query["from"] = from_
        if to is not None:
            query["to"] = to
        return self._http.get("/calls", query)

    def retrieve(self, call_id: str) -> dict[str, Any]:
        """GET /calls/:id"""
        return self._http.get(f"/calls/{quote(call_id, safe='')}")

    def dial(self, body: dict[str, Any]) -> dict[str, Any]:
        """POST /calls/dial"""
        return self._http.post("/calls/dial", body)
