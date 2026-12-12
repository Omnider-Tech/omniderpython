from __future__ import annotations

import httpx
from omnider import OmniderClient


def test_messages_status() -> None:
    calls: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(request)
        return httpx.Response(
            200,
            json={"success": True, "data": {"id": "m1", "send_status": "delivered"}},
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

    res = client.messages.status("m1")
    assert calls[0].url.path == "/messages/m1/status"
    assert res["data"]["send_status"] == "delivered"
