from __future__ import annotations

import os

import pytest

from omnider import OmniderClient


@pytest.mark.skipif(
    not os.getenv("OMNIDER_API_TOKEN") or not os.getenv("OMNIDER_BASE_URI"),
    reason="Set OMNIDER_BASE_URI and OMNIDER_API_TOKEN in .env (see .env.example).",
)
def test_list_contacts_live() -> None:
    client = OmniderClient(
        os.environ["OMNIDER_API_TOKEN"],
        base_uri=os.environ["OMNIDER_BASE_URI"],
    )
    response = client.contacts.list(page=1)
    assert response.get("success") is True
    assert isinstance(response.get("data"), list)
