from __future__ import annotations

import httpx
import pytest

from omnider import OmniderApiError, OmniderClient


def _client(handler: httpx.MockTransport) -> OmniderClient:
    transport_client = httpx.Client(
        base_url="https://rest.example.test/",
        transport=handler,
        headers={
            "Accept": "application/json",
            "Authorization": "Bearer od_test",
            "X-API-Token": "od_test",
        },
    )
    return OmniderClient(
        "od_test",
        base_uri="https://rest.example.test",
        http_client=transport_client,
    )


def test_list_contacts() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.method == "GET"
        assert request.url.path == "/contacts"
        assert request.url.params["page"] == "2"
        assert request.headers["Authorization"] == "Bearer od_test"
        assert request.headers["X-API-Token"] == "od_test"
        return httpx.Response(
            200,
            json={
                "success": True,
                "data": [{"id": "c1"}],
                "meta": {"total": 1, "page": 1, "limit": 100, "pages": 1},
            },
        )

    client = _client(httpx.MockTransport(handler))
    res = client.contacts.list(page=2, search="Ayşe", platform="whatsappbusiness", channel_id="ch1")
    assert res["data"][0]["id"] == "c1"
    client.close()


def test_find_repeats_keys() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/contacts/find"
        assert request.url.params.get_list("phone") == ["905551112233", "905559998877"]
        return httpx.Response(200, json={"success": True, "data": []})

    client = _client(httpx.MockTransport(handler))
    client.contacts.find(phone=["905551112233", "905559998877"], whatsapp="905551112233")
    client.close()


def test_create_update_upsert_capture_retrieve() -> None:
    calls: list[tuple[str, str]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append((request.method, request.url.path))
        return httpx.Response(200, json={"success": True, "data": {"id": "abc"}})

    client = _client(httpx.MockTransport(handler))
    client.contacts.retrieve("abc")
    client.contacts.create({"channel_id": "ch1", "phone": "905551112233"})
    client.contacts.capture({"phones": ["905551112233"]})
    client.contacts.update("abc", {"name": "Yeni"})
    client.contacts.upsert({"filter": {"phone": "905551112233"}, "payload": {"name": "Ayşe"}})
    client.close()

    assert calls == [
        ("GET", "/contacts/abc"),
        ("POST", "/contacts"),
        ("POST", "/contacts/capture"),
        ("PUT", "/contacts/abc"),
        ("PUT", "/contacts/update"),
    ]


def test_api_error() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            404,
            json={"success": False, "error": "not found", "code": "CONTACT_NOT_FOUND"},
        )

    client = _client(httpx.MockTransport(handler))
    with pytest.raises(OmniderApiError) as exc:
        client.contacts.retrieve("missing")
    assert exc.value.status_code == 404
    assert exc.value.body["code"] == "CONTACT_NOT_FOUND"
    client.close()
