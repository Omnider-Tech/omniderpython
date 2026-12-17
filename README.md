# omnider (Python)

Official Python SDK for the Omnider REST API.

## What is Omnider?

**[Omnider](https://omnider.com)** is an **omnichannel customer communication platform**. Teams run messaging, email, voice, social, and campaigns from one workspace — shared inbox, contacts, channels, templates, and automations — instead of bouncing between separate apps.

### Platforms Omnider supports

| Area | Channels |
|------|----------|
| **Messaging** | WhatsApp Business (Meta), WhatsApp Personal (QR), Instagram, Facebook Messenger, Telegram Bot / Personal, LINE, LinkedIn, SMS, Webchat |
| **Email** | Custom domain, Gmail (OAuth), Outlook (OAuth), IMAP/SMTP |
| **Call Center** | Inbound & outbound SIP / virtual numbers |
| **Campaigns** | Email, WhatsApp, SMS (recurring & one-off) |
| **Ops** | Contacts, labels, templates, FAQs, appointments, agent assignment |

<p align="center">
  <img src="docs/screenshots/inbox-chat.jpg" alt="Omnider shared inbox" width="900" />
</p>

<p align="center"><em>Shared inbox — WhatsApp and other channels in one place</em></p>

<p align="center">
  <img src="docs/screenshots/channel-messaging.png" alt="Omnider messaging channels" width="420" />
  &nbsp;
  <img src="docs/screenshots/channel-email.png" alt="Omnider email channels" width="420" />
</p>

<p align="center">
  <img src="docs/screenshots/channel-call-center.jpg" alt="Omnider call center channel" width="420" />
  &nbsp;
  <img src="docs/screenshots/campaigns.jpg" alt="Omnider campaigns" width="420" />
</p>

## Documentation

- **SDK guide & samples:** [https://omnider.com/developers/python](https://omnider.com/developers/python)
- **REST API reference:** [https://omnider.com/developers/rest](https://omnider.com/developers/rest)
- **All SDKs:** [https://omnider.com/developers](https://omnider.com/developers)

This package talks to the public REST API (`https://rest.omnider.com`) with your API key / Bearer token.

---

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

`channels.list` / `connection` → `GET /channels`, `GET /channels/:id/connection`. `ai` / `update_ai`, `persona` / `update_persona`, `auto_label` / `update_auto_label`, `session_reminder` / `update_session_reminder` → `GET|PATCH /channels/:id/ai`, `/ai/persona`, `/ai/auto-label`, `/ai/session-reminder`.

`appointments.availability` / `create` / `retrieve` / `cancel` → `GET /appointments/availability`, `POST /appointments`, `GET /appointments/:id`, `PATCH /appointments/:id`.

`calls.list` / `retrieve` / `dial` → `GET /calls`, `GET /calls/:id`, `POST /calls/dial`.

`messages.status` → `GET /messages/:id/status`.

`emails.list` / `find` / `messages` / `send` / `reply` / `status` → `GET /emails`, `GET /emails/find`, `GET /emails/:id/messages`, `POST /emails/send`, `POST /emails/:conversationId/reply`, `GET /emails/:id/status`.

`conversations.list` / `find` / `messages` / `send` / `assign` / `close` / `reopen` / `addLabel` / `removeLabel` → `GET /conversations`, `GET /conversations/find`, `GET /conversations/:id/messages`, `POST /conversations/send`, `PATCH /conversations/:id/assign`, `PATCH /conversations/:id/close`, `PATCH /conversations/:id/reopen`, `PUT /conversations/:id/labels/:labelId`, `DELETE /conversations/:id/labels/:labelId`.
