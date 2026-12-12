from __future__ import annotations

from typing import Any
from urllib.parse import quote

from omnider.http import HttpClient


class Conversations:
    """Conversations resource — @see omniderrest/routes/conversationRoutes.js"""

    def __init__(self, http: HttpClient) -> None:
        self._http = http

    def list(
        self,
        *,
        page: int | None = None,
        channel_id: str | None = None,
        contact_id: str | None = None,
        platform: str | None = None,
        status: str | None = None,
        unread: bool | str | None = None,
        search: str | None = None,
    ) -> dict[str, Any]:
        """GET /conversations"""
        query: dict[str, Any] = {}
        for key, value in {
            "page": page,
            "channel_id": channel_id,
            "contact_id": contact_id,
            "platform": platform,
            "status": status,
            "search": search,
        }.items():
            if value is not None:
                query[key] = value
        if unread is not None:
            query["unread"] = (
                ("true" if unread else "false") if isinstance(unread, bool) else unread
            )
        return self._http.get("/conversations", query)

    def find(
        self,
        *,
        contact_id: str | None = None,
        phone: str | None = None,
        channel_id: str | None = None,
    ) -> dict[str, Any]:
        """GET /conversations/find"""
        query: dict[str, Any] = {}
        if contact_id is not None:
            query["contact_id"] = contact_id
        if phone is not None:
            query["phone"] = phone
        if channel_id is not None:
            query["channel_id"] = channel_id
        return self._http.get("/conversations/find", query)

    def messages(self, conversation_id: str, *, page: int | None = None) -> dict[str, Any]:
        """GET /conversations/:id/messages"""
        query: dict[str, Any] = {}
        if page is not None:
            query["page"] = page
        return self._http.get(
            f"/conversations/{quote(conversation_id, safe='')}/messages",
            query,
        )

    def send(self, body: dict[str, Any]) -> dict[str, Any]:
        """POST /conversations/send"""
        return self._http.post("/conversations/send", body)

    def assign(self, conversation_id: str, body: dict[str, Any]) -> dict[str, Any]:
        """PATCH /conversations/:id/assign"""
        return self._http.patch(
            f"/conversations/{quote(conversation_id, safe='')}/assign",
            body,
        )

    def close(self, conversation_id: str) -> dict[str, Any]:
        """PATCH /conversations/:id/close"""
        return self._http.patch(f"/conversations/{quote(conversation_id, safe='')}/close")

    def reopen(self, conversation_id: str) -> dict[str, Any]:
        """PATCH /conversations/:id/reopen"""
        return self._http.patch(f"/conversations/{quote(conversation_id, safe='')}/reopen")

    def add_label(self, conversation_id: str, label_id: str) -> dict[str, Any]:
        """PUT /conversations/:id/labels/:labelId"""
        return self._http.put(
            f"/conversations/{quote(conversation_id, safe='')}/labels/{quote(label_id, safe='')}"
        )

    def remove_label(self, conversation_id: str, label_id: str) -> dict[str, Any]:
        """DELETE /conversations/:id/labels/:labelId"""
        return self._http.delete(
            f"/conversations/{quote(conversation_id, safe='')}/labels/{quote(label_id, safe='')}"
        )
