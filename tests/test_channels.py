from __future__ import annotations

import httpx
from omnider import OmniderClient

def test_channels_list_and_connection() -> None:
    calls = []
    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(request)
        if request.url.path.endswith("/connection"):
            return httpx.Response(200, json={"success": True, "data": {"channel_id": "ch1", "is_connected": True}})
        assert request.url.params["is_active"] == "true"
        return httpx.Response(200, json={"success": True, "data": [{"id": "ch1"}], "meta": {}})
    transport = httpx.MockTransport(handler)
    http = httpx.Client(base_url="https://rest.example.test/", transport=transport, headers={"Accept": "application/json", "Authorization": "Bearer od_test", "X-API-Token": "od_test"})
    client = OmniderClient("od_test", base_uri="https://rest.example.test", http_client=http)
    client.channels.list(page=1, platform="whatsappbusiness", is_active=True)
    res = client.channels.connection("ch1")
    assert res["data"]["is_connected"] is True
    assert calls[1].url.path == "/channels/ch1/connection"
