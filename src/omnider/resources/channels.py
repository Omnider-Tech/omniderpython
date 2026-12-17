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

    def ai(self, channel_id: str) -> dict[str, Any]:
        """GET /channels/:id/ai"""
        return self._http.get(self._ai_path(channel_id))

    def update_ai(self, channel_id: str, body: dict[str, Any]) -> dict[str, Any]:
        """PATCH /channels/:id/ai — all sections or any subset."""
        return self._http.patch(self._ai_path(channel_id), body)

    def persona(self, channel_id: str) -> dict[str, Any]:
        """GET /channels/:id/ai/persona"""
        return self._http.get(self._persona_path(channel_id))

    def update_persona(self, channel_id: str, body: dict[str, Any]) -> dict[str, Any]:
        """PATCH /channels/:id/ai/persona — persona fields, unwrapped."""
        return self._http.patch(self._persona_path(channel_id), body)

    def auto_label(self, channel_id: str) -> dict[str, Any]:
        """GET /channels/:id/ai/auto-label"""
        return self._http.get(self._auto_label_path(channel_id))

    def update_auto_label(self, channel_id: str, body: dict[str, Any]) -> dict[str, Any]:
        """PATCH /channels/:id/ai/auto-label — enabled and on_transfer, unwrapped."""
        return self._http.patch(self._auto_label_path(channel_id), body)

    def session_reminder(self, channel_id: str) -> dict[str, Any]:
        """GET /channels/:id/ai/session-reminder"""
        return self._http.get(self._session_reminder_path(channel_id))

    def update_session_reminder(self, channel_id: str, body: dict[str, Any]) -> dict[str, Any]:
        """PATCH /channels/:id/ai/session-reminder — gap and reminder fields, unwrapped."""
        return self._http.patch(self._session_reminder_path(channel_id), body)

    def _ai_path(self, channel_id: str) -> str:
        return f"/channels/{quote(channel_id, safe='')}/ai"

    def _persona_path(self, channel_id: str) -> str:
        return f"{self._ai_path(channel_id)}/persona"

    def _auto_label_path(self, channel_id: str) -> str:
        return f"{self._ai_path(channel_id)}/auto-label"

    def _session_reminder_path(self, channel_id: str) -> str:
        return f"{self._ai_path(channel_id)}/session-reminder"
