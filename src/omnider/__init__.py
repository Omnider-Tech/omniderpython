"""Official Omnider Python SDK."""

from omnider.client import DEFAULT_BASE_URI, OmniderClient
from omnider.errors import OmniderApiError, OmniderError
from omnider.resources.contacts import Contacts

__all__ = [
    "DEFAULT_BASE_URI",
    "OmniderClient",
    "OmniderError",
    "OmniderApiError",
    "Contacts",
]
__version__ = "0.1.0"
