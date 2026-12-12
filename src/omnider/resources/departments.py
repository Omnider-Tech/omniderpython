from __future__ import annotations

from typing import Any

from omnider.http import HttpClient


class Departments:
    """Departments resource — GET /departments."""

    def __init__(self, http: HttpClient) -> None:
        self._http = http

    def list(self, **params: Any) -> dict[str, Any]:
        """GET /departments"""
        query: dict[str, Any] = {}
        if "page" in params and params["page"] is not None:
            query["page"] = params["page"]
        return self._http.get("/departments", query)