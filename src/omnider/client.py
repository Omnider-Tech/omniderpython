from __future__ import annotations

from typing import Any

import httpx

from omnider.http import HttpClient
from omnider.resources.agents import Agents
from omnider.resources.appointments import Appointments
from omnider.resources.calls import Calls
from omnider.resources.campaigns import Campaigns
from omnider.resources.channels import Channels
from omnider.resources.contacts import Contacts
from omnider.resources.conversations import Conversations
from omnider.resources.departments import Departments
from omnider.resources.emails import Emails
from omnider.resources.labels import Labels
from omnider.resources.messages import Messages
from omnider.resources.oauth import OAuth
from omnider.resources.templates import Templates
from omnider.resources.whatsapp_templates import WhatsappTemplates

DEFAULT_BASE_URI = "https://rest.omnider.com"


class OmniderClient:
    """Omnider REST API client."""

    def __init__(
        self,
        api_key: str = "",
        *,
        base_uri: str = DEFAULT_BASE_URI,
        timeout: float = 30.0,
        http_client: httpx.Client | None = None,
    ) -> None:
        """Empty ``api_key`` is allowed for OAuth bootstrap."""
        self.api_key = api_key
        self.base_uri = base_uri.rstrip("/")
        self._http = HttpClient(
            base_uri=self.base_uri,
            api_key=api_key,
            timeout=timeout,
            client=http_client,
        )
        self.contacts = Contacts(self._http)
        self.oauth = OAuth(self._http)
        self.labels = Labels(self._http)
        self.departments = Departments(self._http)
        self.agents = Agents(self._http)
        self.templates = Templates(self._http)
        self.whatsapp_templates = WhatsappTemplates(self._http)
        self.campaigns = Campaigns(self._http)
        self.channels = Channels(self._http)
        self.appointments = Appointments(self._http)
        self.calls = Calls(self._http)
        self.messages = Messages(self._http)
        self.emails = Emails(self._http)
        self.conversations = Conversations(self._http)

    def close(self) -> None:
        self._http.close()

    def __enter__(self) -> OmniderClient:
        return self

    def __exit__(self, *args: Any) -> None:
        self.close()
