from __future__ import annotations

from typing import Any
from urllib.parse import quote

from omnider.http import HttpClient


class Contacts:
    """Contacts resource — mirrors omniderrest `/contacts` routes."""

    def __init__(self, http: HttpClient) -> None:
        self._http = http

    def list(self, **params: Any) -> dict[str, Any]:
        """GET /contacts"""
        query = {
            key: params[key]
            for key in ("page", "search", "channel_id", "platform")
            if key in params and params[key] is not None
        }
        return self._http.get("/contacts", query)

    def find(self, **params: Any) -> dict[str, Any]:
        """GET /contacts/find"""
        query = {
            key: params[key]
            for key in ("phone", "whatsapp", "email")
            if key in params and params[key] is not None
        }
        return self._http.get("/contacts/find", query)

    def retrieve(self, contact_id: str) -> dict[str, Any]:
        """GET /contacts/:id"""
        return self._http.get(f"/contacts/{quote(contact_id, safe='')}")

    def create(self, body: dict[str, Any]) -> dict[str, Any]:
        """POST /contacts"""
        return self._http.post("/contacts", body)

    def capture(self, body: dict[str, Any]) -> dict[str, Any]:
        """POST /contacts/capture"""
        return self._http.post("/contacts/capture", body)

    def update(self, contact_id: str, body: dict[str, Any]) -> dict[str, Any]:
        """PUT /contacts/:id"""
        return self._http.put(f"/contacts/{quote(contact_id, safe='')}", body)

    def upsert(self, body: dict[str, Any]) -> dict[str, Any]:
        """PUT /contacts/update"""
        return self._http.put("/contacts/update", body)
