"""Official Omnider Python SDK."""

from omnider.client import DEFAULT_BASE_URI, OmniderClient
from omnider.errors import OmniderApiError, OmniderError
from omnider.resources.contacts import Contacts
from omnider.resources.oauth import OAuth

__all__ = [
    "DEFAULT_BASE_URI",
    "OmniderClient",
    "OmniderError",
    "OmniderApiError",
    "Contacts",
    "OAuth",
]
__version__ = "0.1.0"
