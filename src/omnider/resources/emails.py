from __future__ import annotations

from typing import Any
from urllib.parse import quote

from omnider.http import HttpClient


class Emails:
    """Emails resource — @see omniderrest/routes/emailRoutes.js"""

    def __init__(self, http: HttpClient) -> None:
        self._http = http

    def list(
        self,
        *,
        page: int | None = None,
        channel_id: str | None = None,
        contact_id: str | None = None,
        status: str | None = None,
        unread: bool | str | None = None,
        search: str | None = None,
        platform: str | None = None,
    ) -> dict[str, Any]:
        """GET /emails"""
        query: dict[str, Any] = {}
        for key, value in {
            "page": page,
            "channel_id": channel_id,
            "contact_id": contact_id,
            "status": status,
            "search": search,
            "platform": platform,
        }.items():
            if value is not None:
                query[key] = value
        if unread is not None:
            query["unread"] = (
                ("true" if unread else "false") if isinstance(unread, bool) else unread
            )
        return self._http.get("/emails", query)

    def find(
        self,
        *,
        contact_id: str | None = None,
        email: str | None = None,
        channel_id: str | None = None,
    ) -> dict[str, Any]:
        """GET /emails/find"""
        query: dict[str, Any] = {}
        if contact_id is not None:
            query["contact_id"] = contact_id
        if email is not None:
            query["email"] = email
        if channel_id is not None:
            query["channel_id"] = channel_id
        return self._http.get("/emails/find", query)

    def messages(self, conversation_id: str, *, page: int | None = None) -> dict[str, Any]:
        """GET /emails/:id/messages"""
        query: dict[str, Any] = {}
        if page is not None:
            query["page"] = page
        return self._http.get(
            f"/emails/{quote(conversation_id, safe='')}/messages",
            query,
        )

    def send(self, body: dict[str, Any]) -> dict[str, Any]:
        """POST /emails/send"""
        return self._http.post("/emails/send", body)

    def reply(self, conversation_id: str, body: dict[str, Any]) -> dict[str, Any]:
        """POST /emails/:conversationId/reply"""
        return self._http.post(
            f"/emails/{quote(conversation_id, safe='')}/reply",
            body,
        )

    def status(self, message_id: str) -> dict[str, Any]:
        """GET /emails/:id/status"""
        return self._http.get(f"/emails/{quote(message_id, safe='')}/status")
