from __future__ import annotations

from typing import Any


class OmniderError(Exception):
    """Base Omnider SDK error."""


class OmniderApiError(OmniderError):
    def __init__(
        self,
        message: str,
        status_code: int,
        body: dict[str, Any] | str | None = None,
    ) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.body = body
