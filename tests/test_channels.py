from __future__ import annotations

import json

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


def test_channel_ai_settings() -> None:
    calls = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(request)
        return httpx.Response(200, json={"success": True, "data": {"channel_id": "ch1"}})

    transport = httpx.MockTransport(handler)
    http = httpx.Client(base_url="https://rest.example.test/", transport=transport, headers={"Accept": "application/json", "Authorization": "Bearer od_test", "X-API-Token": "od_test"})
    client = OmniderClient("od_test", base_uri="https://rest.example.test", http_client=http)
    client.channels.ai("ch1")
    client.channels.update_ai("ch1", {"ai_persona": {"bot_name": "Ada"}})
    client.channels.persona("ch1")
    client.channels.update_persona("ch1", {"bot_name": "Ada"})
    client.channels.auto_label("ch1")
    client.channels.update_auto_label("ch1", {"enabled": True})
    client.channels.session_reminder("ch1")
    client.channels.update_session_reminder("ch1", {"enabled": True, "mode": "fixed", "message": "Merhaba"})
    expected = [
        ("GET", "/channels/ch1/ai", None),
        ("PATCH", "/channels/ch1/ai", {"ai_persona": {"bot_name": "Ada"}}),
        ("GET", "/channels/ch1/ai/persona", None),
        ("PATCH", "/channels/ch1/ai/persona", {"bot_name": "Ada"}),
        ("GET", "/channels/ch1/ai/auto-label", None),
        ("PATCH", "/channels/ch1/ai/auto-label", {"enabled": True}),
        ("GET", "/channels/ch1/ai/session-reminder", None),
        ("PATCH", "/channels/ch1/ai/session-reminder", {"enabled": True, "mode": "fixed", "message": "Merhaba"}),
    ]
    assert len(calls) == len(expected)
    for request, (method, path, body) in zip(calls, expected):
        assert request.method == method
        assert request.url.path == path
        if body is not None:
            assert json.loads(request.content) == body
