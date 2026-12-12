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

## Catalog resources (GET)

| Method | HTTP |
|--------|------|
| `labels.list` | `GET /labels` |
| `departments.list` | `GET /departments` |
| `agents.list` | `GET /agents` |
| `templates.list` / `retrieve` | `GET /templates`, `GET /templates/:id` |
| `whatsapp_templates.list` / `retrieve` | `GET /whatsapp-templates`, `GET /whatsapp-templates/:id` |

Auth: `Authorization: Bearer` + `X-API-Token`. Responses are native maps/dicts/objects.

## OAuth (Authorization Code + PKCE S256)

Use an empty API key for the OAuth bootstrap flow:

```python
client = OmniderClient("", base_uri="https://rest.omnider.com")
auth = client.oauth.create_authorization_url(
    client_id="my-app",
    redirect_uri="https://app.example.com/oauth/callback",
    scope=["contacts:list"],
)
# Redirect user to auth["url"]; store auth["state"] and auth["code_verifier"]
tokens = client.oauth.exchange_code(
    code="...",
    redirect_uri="https://app.example.com/oauth/callback",
    client_id="my-app",
    code_verifier=auth["code_verifier"],
)
refreshed = client.oauth.refresh(refresh_token=tokens["refresh_token"], client_id="my-app")
```

`campaigns.list` → `GET /campaigns` (`page`, `search`, `channel_id`, `status`, `is_active`).

`channels.list` / `connection` → `GET /channels`, `GET /channels/:id/connection`.

`appointments.availability` / `create` / `retrieve` / `cancel` → `GET /appointments/availability`, `POST /appointments`, `GET /appointments/:id`, `PATCH /appointments/:id`.

`calls.list` / `retrieve` / `dial` → `GET /calls`, `GET /calls/:id`, `POST /calls/dial`.

`messages.status` → `GET /messages/:id/status`.

`emails.list` / `find` / `messages` / `send` / `reply` / `status` → `GET /emails`, `GET /emails/find`, `GET /emails/:id/messages`, `POST /emails/send`, `POST /emails/:conversationId/reply`, `GET /emails/:id/status`.

`conversations.list` / `find` / `messages` / `send` / `assign` / `close` / `reopen` / `addLabel` / `removeLabel` → `GET /conversations`, `GET /conversations/find`, `GET /conversations/:id/messages`, `POST /conversations/send`, `PATCH /conversations/:id/assign`, `PATCH /conversations/:id/close`, `PATCH /conversations/:id/reopen`, `PUT /conversations/:id/labels/:labelId`, `DELETE /conversations/:id/labels/:labelId`.
