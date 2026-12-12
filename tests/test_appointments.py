from __future__ import annotations

import json

import httpx
from omnider import OmniderClient


def test_appointments_availability_create_retrieve_cancel() -> None:
    calls: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(request)
        if request.url.path.endswith("/availability"):
            assert request.url.params["date"] == "2026-12-14"
            return httpx.Response(
                200,
                json={"success": True, "data": {"date": "2026-12-14", "slots": []}},
            )
        if request.method == "POST" and request.url.path == "/appointments":
            return httpx.Response(
                201,
                json={"success": True, "data": {"id": "a1", "status": "confirmed"}},
            )
        if request.method == "PATCH":
            body = json.loads(request.content.decode())
            assert body["status"] == "cancelled"
            return httpx.Response(
                200,
                json={"success": True, "data": {"id": "a1", "status": "cancelled"}},
            )
        return httpx.Response(
            200,
            json={"success": True, "data": {"id": "a1", "status": "confirmed"}},
        )

    transport = httpx.MockTransport(handler)
    http = httpx.Client(
        base_url="https://rest.example.test/",
        transport=transport,
        headers={
            "Accept": "application/json",
            "Authorization": "Bearer od_test",
            "X-API-Token": "od_test",
        },
    )
    client = OmniderClient("od_test", base_uri="https://rest.example.test", http_client=http)

    client.appointments.availability(date="2026-12-14")
    assert calls[0].url.path == "/appointments/availability"

    client.appointments.create(
        {
            "contact_id": "c1",
            "starts_at": "2026-12-14T06:00:00.000Z",
            "request_id": "appt-1",
        }
    )
    assert calls[1].method == "POST"
    assert calls[1].url.path == "/appointments"

    client.appointments.retrieve("a1")
    assert calls[2].url.path == "/appointments/a1"

    res = client.appointments.cancel("a1")
    assert calls[3].method == "PATCH"
    assert calls[3].url.path == "/appointments/a1"
    assert res["data"]["status"] == "cancelled"
