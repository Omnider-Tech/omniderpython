from __future__ import annotations

import httpx

from omnider import OmniderClient


def test_campaigns_list() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.method == "GET"
        assert request.url.path == "/campaigns"
        assert request.url.params["page"] == "2"
        assert request.url.params["is_active"] == "true"
        assert request.url.params["status"] == "running"
        return httpx.Response(
            200,
            json={
                "success": True,
                "data": [{"id": "c1", "name": "Promo"}],
                "meta": {"total": 1, "page": 1, "limit": 500, "pages": 1},
            },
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
    res = client.campaigns.list(
        page=2,
        search="promo",
        channel_id="ch1",
        status="running",
        is_active=True,
    )
    assert res["data"][0]["id"] == "c1"
