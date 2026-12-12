from __future__ import annotations

from typing import Any
from urllib.parse import quote

from omnider.http import HttpClient


class Appointments:
    """Appointments resource — @see omniderrest/routes/appointmentRoutes.js"""

    def __init__(self, http: HttpClient) -> None:
        self._http = http

    def availability(self, *, date: str | None = None) -> dict[str, Any]:
        """GET /appointments/availability"""
        query: dict[str, Any] = {}
        if date is not None:
            query["date"] = date
        return self._http.get("/appointments/availability", query)

    def create(self, body: dict[str, Any]) -> dict[str, Any]:
        """POST /appointments"""
        return self._http.post("/appointments", body)

    def retrieve(self, appointment_id: str) -> dict[str, Any]:
        """GET /appointments/:id"""
        return self._http.get(f"/appointments/{quote(appointment_id, safe='')}")

    def cancel(
        self,
        appointment_id: str,
        body: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """PATCH /appointments/:id — defaults to status=cancelled"""
        payload = body if body is not None else {"status": "cancelled"}
        return self._http.patch(
            f"/appointments/{quote(appointment_id, safe='')}",
            payload,
        )
