from __future__ import annotations

import httpx
from omnider import OmniderClient


def test_conversations_surface() -> None:
    calls: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(request)
        return httpx.Response(200, json={"success": True, "data": {}})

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

    client.conversations.list(page=1, unread=True)
    assert calls[0].url.path == "/conversations"
    assert calls[0].url.params["unread"] == "true"

    client.conversations.find(phone="905551112233")
    assert calls[1].url.path == "/conversations/find"

    client.conversations.messages("cv1", page=1)
    assert calls[2].url.path == "/conversations/cv1/messages"

    client.conversations.send({"contact_id": "c1", "message": "hi"})
    assert calls[3].method == "POST"
    assert calls[3].url.path == "/conversations/send"

    client.conversations.assign("cv1", {"agent_id": "a1"})
    assert calls[4].method == "PATCH"
    assert calls[4].url.path == "/conversations/cv1/assign"

    client.conversations.close("cv1")
    assert calls[5].url.path == "/conversations/cv1/close"

    client.conversations.reopen("cv1")
    assert calls[6].url.path == "/conversations/cv1/reopen"

    client.conversations.add_label("cv1", "l1")
    assert calls[7].method == "PUT"
    assert calls[7].url.path == "/conversations/cv1/labels/l1"

    client.conversations.remove_label("cv1", "l1")
    assert calls[8].method == "DELETE"
    assert calls[8].url.path == "/conversations/cv1/labels/l1"
