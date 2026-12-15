"""Typed PriceCharting client for the Crawlora hosted API."""

from .platform import PriceChartingClient, AsyncPriceChartingClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = PriceChartingClient
AsyncClient = AsyncPriceChartingClient
__version__ = '0.1.0'
DISPLAY_NAME = 'PriceCharting'
PLATFORM = 'pricecharting'
CONTRACT_REVISION = 'sha256:f973436228846f081ada02750a39e219e6a7a73d533a5acad1ee96f3b9de353c'

__all__ = [
    "PriceChartingClient", "AsyncPriceChartingClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
