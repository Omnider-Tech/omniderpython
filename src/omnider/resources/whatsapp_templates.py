from __future__ import annotations

from typing import Any
from urllib.parse import quote

from omnider.http import HttpClient


class WhatsappTemplates:
    """WhatsApp templates resource — GET /whatsapp-templates."""

    def __init__(self, http: HttpClient) -> None:
        self._http = http

    def list(self, **params: Any) -> dict[str, Any]:
        """GET /whatsapp-templates"""
        query = {
            key: params[key]
            for key in (
                "channel_id",
                "page",
                "search",
                "language",
                "meta_status",
                "local_status",
            )
            if key in params and params[key] is not None
        }
        return self._http.get("/whatsapp-templates", query)

    def retrieve(self, template_id: str) -> dict[str, Any]:
        """GET /whatsapp-templates/:id"""
        return self._http.get(f"/whatsapp-templates/{quote(template_id, safe='')}")