from __future__ import annotations

from typing import Any
from urllib.parse import quote

from omnider.http import HttpClient


class Messages:
    """Messages resource — @see omniderrest/routes/messageRoutes.js"""

    def __init__(self, http: HttpClient) -> None:
        self._http = http

    def status(self, message_id: str) -> dict[str, Any]:
        """GET /messages/:id/status"""
        return self._http.get(f"/messages/{quote(message_id, safe='')}/status")
