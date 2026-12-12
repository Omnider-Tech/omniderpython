from __future__ import annotations

import json

import httpx
from omnider import OmniderClient


def test_calls_list_retrieve_dial() -> None:
    calls: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(request)
        if request.method == "POST" and request.url.path == "/calls/dial":
            body = json.loads(request.content.decode())
            assert body["phone"] == "+905551112233"
            return httpx.Response(
                201,
                json={"success": True, "data": {"call_id": "c2", "status": "ringing"}},
            )
        if request.url.path == "/calls/c1":
            return httpx.Response(
                200,
                json={"success": True, "data": {"id": "c1", "status": "completed"}},
            )
        assert request.url.params["channel_id"] == "ch1"
        assert request.url.params["direction"] == "outbound"
        return httpx.Response(
            200,
            json={"success": True, "data": [{"id": "c1"}], "meta": {"total": 1}},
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

    client.calls.list(
        page=1,
        channel_id="ch1",
        direction="outbound",
        status="completed",
        from_="2026-01-01",
        to="2026-12-31",
    )
    assert calls[0].url.path == "/calls"

    client.calls.retrieve("c1")
    assert calls[1].url.path == "/calls/c1"

    res = client.calls.dial({"phone": "+905551112233", "channel_id": "ch1"})
    assert calls[2].method == "POST"
    assert calls[2].url.path == "/calls/dial"
    assert res["data"]["call_id"] == "c2"
