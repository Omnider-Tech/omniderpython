from omnider import DEFAULT_BASE_URI, OmniderClient


def test_constructs_with_api_key() -> None:
    client = OmniderClient("od_test_key")
    assert client.api_key == "od_test_key"
    assert client.base_uri == DEFAULT_BASE_URI
    assert client.contacts is not None
    assert client.oauth is not None
    client.close()


def test_allows_empty_api_key_for_oauth_bootstrap() -> None:
    client = OmniderClient("")
    assert client.api_key == ""
    assert client.oauth is not None
    client.close()
