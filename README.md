# omnider (Python)

Official Python SDK for the Omnider REST API.

## Requirements

- Python **3.10+**
- pip / uv / poetry

## Install

```bash
pip install omnider
```

Editable (monorepo):

```bash
pip install -e ".[dev]"
```

## Quick start

```python
import os
from omnider import OmniderClient

omnider = OmniderClient(os.environ.get("OMNIDER_API_KEY", "od_..."))
print(omnider.base_uri)
```

## Develop

```bash
pip install -e ".[dev]"
pytest
```

## Package

| Field | Value |
|-------|-------|
| PyPI | `omnider` |
| Import | `omnider` |
| License | MIT |

## Contacts

| Method | HTTP |
|--------|------|
| `contacts.list` / `List` / `list` | `GET /contacts` |
| `contacts.find` | `GET /contacts/find` |
| `contacts.retrieve` | `GET /contacts/:id` |
| `contacts.create` | `POST /contacts` |
| `contacts.capture` | `POST /contacts/capture` |
| `contacts.update` | `PUT /contacts/:id` |
| `contacts.upsert` | `PUT /contacts/update` |

Auth: `Authorization: Bearer` + `X-API-Token`. Responses are native maps/dicts/objects.
