from __future__ import annotations

from typing import Any

import httpx

from omnider.errors import OmniderError
from omnider.http import HttpClient
from omnider.resources.contacts import Contacts

DEFAULT_BASE_URI = "https://rest.omnider.com"


class OmniderClient:
    """Omnider REST API client."""

    def __init__(
        self,
        api_key: str,
        *,
        base_uri: str = DEFAULT_BASE_URI,
        timeout: float = 30.0,
        http_client: httpx.Client | None = None,
    ) -> None:
        if not api_key:
            raise OmniderError("Omnider API key must not be empty.")
        self.api_key = api_key
        self.base_uri = base_uri.rstrip("/")
        self._http = HttpClient(
            base_uri=self.base_uri,
            api_key=api_key,
            timeout=timeout,
            client=http_client,
        )
        self.contacts = Contacts(self._http)

    def close(self) -> None:
        self._http.close()

    def __enter__(self) -> OmniderClient:
        return self

    def __exit__(self, *args: Any) -> None:
        self.close()
