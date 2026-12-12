import pytest

from omnider import DEFAULT_BASE_URI, OmniderClient, OmniderError


def test_constructs_with_api_key() -> None:
    client = OmniderClient("od_test_key")
    assert client.api_key == "od_test_key"
    assert client.base_uri == DEFAULT_BASE_URI
    assert client.contacts is not None
    client.close()


def test_rejects_empty_api_key() -> None:
    with pytest.raises(OmniderError):
        OmniderClient("")
