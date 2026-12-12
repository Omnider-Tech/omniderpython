# Agent notes — omniderpython

## Amaç

PyPI paketi **`omnider`**: Omnider REST API için resmi Python client (scriptler, backend, data/AI araçları).

## Bağımsızlık

- Diğer Omnider SDK paketlerine bağımlılık yok.
- Import yolu: `omnider` (paket adı ile aynı).

## Kimlik

| | |
|--|--|
| PyPI | `omnider` |
| Python | `>=3.10` |
| HTTP | `httpx` |
| Layout | `src/omnider/` (src-layout) |
| Base URI | `https://rest.omnider.com` |

## Superpowers

Orta/büyük işlerde brainstorm → plan → TDD. Küçük fix’te atlanabilir.

## Kaynak gerçek

- `omniderweb2` API reference
- `omniderrest/routes/`

## Hedef klasör yapısı

```
omniderpython/
  src/omnider/
    __init__.py
    client.py
    http.py
    errors.py
    resources/
      contacts.py
      conversations.py
      emails.py
      …
  tests/
  pyproject.toml
  README.md
  AGENTS.md
```

## Responses (v1)

- JSON → **`dict` / `list`** (standart `json` / httpx `.json()`).
- Pydantic model zorunlu değil (v1). İleride opsiyonel TypedDict / model.
- Hatalar: `OmniderError` / `ApiError` + status + body dict.

```python
res = omnider.contacts.list(page=1)
item_id = res["data"][0]["id"]
```

## Resource sırası

Http/Auth/Errors → Contacts → Conversations (+ send) → Emails → kalanlar.

## Kurallar

- Tip ipuçları (`dict[str, Any]`) kullan; ağır ORM/DTO yok.
- Testler: `pytest`; sistem pip’e kurma — `.venv` kullan.
- Secrets commit etme.

## Commit

Kullanıcı istemeden commit/push yok.

## Integration tests

- Secrets: gitignored `.env` (see `.env.example`). Never commit tokens.
- Vars: `OMNIDER_BASE_URI`, `OMNIDER_API_TOKEN`, `OMNIDER_REFRESH_TOKEN`.
- Live tests skip when those vars are unset.
