from __future__ import annotations

import json

import httpx
from omnider import OmniderClient


def test_emails_list_find_messages_send_reply_status() -> None:
    calls: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(request)
        if request.method == "POST":
            return httpx.Response(
                201,
                json={"success": True, "data": {"id": "m2", "send_status": "pending"}},
            )
        if request.url.path.endswith("/status"):
            return httpx.Response(
                200,
                json={"success": True, "data": {"id": "m2", "send_status": "delivered"}},
            )
        if request.url.path == "/emails":
            assert request.url.params["unread"] == "true"
        return httpx.Response(
            200,
            json={"success": True, "data": [{"id": "e1"}], "meta": {"total": 1}},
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

    client.emails.list(page=1, channel_id="ch1", unread=True, search="hello")
    assert calls[0].url.path == "/emails"

    client.emails.find(email="ayse@example.com")
    assert calls[1].url.path == "/emails/find"

    client.emails.messages("e1", page=1)
    assert calls[2].url.path == "/emails/e1/messages"

    client.emails.send(
        {
            "channel_id": "ch1",
            "to": "ayse@example.com",
            "subject": "Hi",
            "message": "<p>Hello</p>",
        }
    )
    assert calls[3].method == "POST"
    assert calls[3].url.path == "/emails/send"

    client.emails.reply("e1", {"message": "<p>Re</p>"})
    assert calls[4].url.path == "/emails/e1/reply"
    assert json.loads(calls[4].content.decode())["message"] == "<p>Re</p>"

    res = client.emails.status("m2")
    assert calls[5].url.path == "/emails/m2/status"
    assert res["data"]["send_status"] == "delivered"
