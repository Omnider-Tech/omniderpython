from __future__ import annotations

import httpx

from omnider import OmniderClient

OK_LIST = {
    "success": True,
    "data": [{"id": "x1", "name": "A"}],
    "meta": {"total": 1, "page": 1, "limit": 500, "pages": 1},
}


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


def test_labels_list() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.method == "GET"
        assert request.url.path == "/labels"
        assert request.url.params["page"] == "2"
        return httpx.Response(200, json=OK_LIST)

    client = _client(httpx.MockTransport(handler))
    res = client.labels.list(page=2)
    assert res["data"][0]["id"] == "x1"
    client.close()


def test_departments_list() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/departments"
        return httpx.Response(200, json=OK_LIST)

    client = _client(httpx.MockTransport(handler))
    client.departments.list(page=1)
    client.close()


def test_agents_list_with_department() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/agents"
        assert request.url.params["department_id"] == "dep1"
        return httpx.Response(200, json=OK_LIST)

    client = _client(httpx.MockTransport(handler))
    client.agents.list(page=1, department_id="dep1")
    client.close()


def test_templates_list_and_retrieve() -> None:
    calls: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(request.url.path)
        if request.url.path == "/templates":
            assert request.url.params["search"] == "siparis"
            assert request.url.params["message_type"] == "text"
            assert request.url.params["is_active"] == "true"
            assert request.url.params["tag"] == "order"
            return httpx.Response(200, json=OK_LIST)
        if request.url.path == "/templates/t1":
            return httpx.Response(
                200,
                json={"success": True, "data": {"id": "t1", "title": "Hi"}},
            )
        raise AssertionError(request.url.path)

    client = _client(httpx.MockTransport(handler))
    client.templates.list(
        page=1,
        search="siparis",
        message_type="text",
        is_active=True,
        tag="order",
    )
    detail = client.templates.retrieve("t1")
    client.close()

    assert calls == ["/templates", "/templates/t1"]
    assert detail["data"]["id"] == "t1"


def test_whatsapp_templates_list_and_retrieve() -> None:
    calls: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(request.url.path)
        if request.url.path == "/whatsapp-templates":
            assert request.url.params["channel_id"] == "ch_wa"
            assert request.url.params["search"] == "siparis"
            assert request.url.params["language"] == "tr"
            assert request.url.params["meta_status"] == "APPROVED"
            assert request.url.params["local_status"] == "SUBMITTED"
            return httpx.Response(200, json=OK_LIST)
        if request.url.path == "/whatsapp-templates/wt1":
            return httpx.Response(
                200,
                json={"success": True, "data": {"id": "wt1", "name": "order"}},
            )
        raise AssertionError(request.url.path)

    client = _client(httpx.MockTransport(handler))
    client.whatsapp_templates.list(
        channel_id="ch_wa",
        page=1,
        search="siparis",
        language="tr",
        meta_status="APPROVED",
        local_status="SUBMITTED",
    )
    detail = client.whatsapp_templates.retrieve("wt1")
    client.close()

    assert calls == ["/whatsapp-templates", "/whatsapp-templates/wt1"]
    assert detail["data"]["id"] == "wt1"