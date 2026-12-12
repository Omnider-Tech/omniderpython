from __future__ import annotations

from typing import Any

from omnider.http import HttpClient


class Agents:
    """Agents resource — GET /agents."""

    def __init__(self, http: HttpClient) -> None:
        self._http = http

    def list(self, **params: Any) -> dict[str, Any]:
        """GET /agents"""
        query = {
            key: params[key]
            for key in ("page", "department_id")
            if key in params and params[key] is not None
        }
        return self._http.get("/agents", query)