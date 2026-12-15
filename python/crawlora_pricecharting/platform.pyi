from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelPricechartingSearchResponseDoc = TypedDict('ModelPricechartingSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPricechartingSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPricechartingSearchResponse = TypedDict('ModelPricechartingSearchResponse', {
    'products': NotRequired[list[ModelPricechartingSearchProduct]],
    'query': NotRequired[str],
    'sort': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelPricechartingSearchProduct = TypedDict('ModelPricechartingSearchProduct', {
    'category': NotRequired[str],
    'complete_price': NotRequired[float],
    'console': NotRequired[str],
    'console_uid': NotRequired[str],
    'id': NotRequired[int],
    'image_url': NotRequired[str],
    'loose_price': NotRequired[float],
    'name': NotRequired[str],
    'new_price': NotRequired[float],
}, total=False)

ModelPricechartingProductResponseDoc = TypedDict('ModelPricechartingProductResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPricechartingProductResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPricechartingProductResponse = TypedDict('ModelPricechartingProductResponse', {
    'product': NotRequired[ModelPricechartingProduct],
}, total=False)

ModelPricechartingProduct = TypedDict('ModelPricechartingProduct', {
    'attributes': NotRequired[dict[str, str]],
    'console': NotRequired[str],
    'console_slug': NotRequired[str],
    'full_prices': NotRequired[list[ModelPricechartingPriceCell]],
    'id': NotRequired[int],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'prices': NotRequired[list[ModelPricechartingPriceCell]],
    'recent_sales': NotRequired[list[ModelPricechartingSale]],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPricechartingSale = TypedDict('ModelPricechartingSale', {
    'date': NotRequired[str],
    'grade': NotRequired[str],
    'item_id': NotRequired[str],
    'item_url': NotRequired[str],
    'price': NotRequired[float],
    'source': NotRequired[str],
    'tab': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelPricechartingPriceCell = TypedDict('ModelPricechartingPriceCell', {
    'change': NotRequired[float],
    'label': NotRequired[str],
    'price': NotRequired[float],
}, total=False)

ModelPricechartingPriceHistoryResponseDoc = TypedDict('ModelPricechartingPriceHistoryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPricechartingPriceHistoryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPricechartingPriceHistoryResponse = TypedDict('ModelPricechartingPriceHistoryResponse', {
    'currency': NotRequired[str],
    'population': NotRequired[ModelPricechartingPopulation],
    'product': NotRequired[ModelPricechartingProductRef],
    'series': NotRequired[list[ModelPricechartingPriceSeries]],
}, total=False)

ModelPricechartingPriceSeries = TypedDict('ModelPricechartingPriceSeries', {
    'label': NotRequired[str],
    'points': NotRequired[list[ModelPricechartingPricePoint]],
    'tab': NotRequired[str],
}, total=False)

ModelPricechartingPricePoint = TypedDict('ModelPricechartingPricePoint', {
    'date': NotRequired[str],
    'price': NotRequired[float],
}, total=False)

ModelPricechartingProductRef = TypedDict('ModelPricechartingProductRef', {
    'console': NotRequired[str],
    'console_slug': NotRequired[str],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPricechartingPopulation = TypedDict('ModelPricechartingPopulation', {
    'cgc': NotRequired[list[ModelPricechartingGradeCount]],
    'psa': NotRequired[list[ModelPricechartingGradeCount]],
}, total=False)

ModelPricechartingGradeCount = TypedDict('ModelPricechartingGradeCount', {
    'count': NotRequired[int],
    'grade': NotRequired[int],
}, total=False)

ModelPricechartingConsoleResponseDoc = TypedDict('ModelPricechartingConsoleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPricechartingConsoleResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPricechartingConsoleResponse = TypedDict('ModelPricechartingConsoleResponse', {
    'console': NotRequired[str],
    'cursor': NotRequired[int],
    'next_cursor': NotRequired[int],
    'price_labels': NotRequired[list[str]],
    'products': NotRequired[list[ModelPricechartingConsoleProduct]],
    'sort': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelPricechartingConsoleProduct = TypedDict('ModelPricechartingConsoleProduct', {
    'complete_price': NotRequired[float],
    'id': NotRequired[int],
    'image_url': NotRequired[str],
    'loose_price': NotRequired[float],
    'name': NotRequired[str],
    'new_price': NotRequired[float],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPricechartingCategoriesResponseDoc = TypedDict('ModelPricechartingCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPricechartingCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPricechartingCategoriesResponse = TypedDict('ModelPricechartingCategoriesResponse', {
    'categories': NotRequired[list[ModelPricechartingCategory]],
    'category': NotRequired[str],
    'consoles': NotRequired[list[ModelPricechartingConsole]],
}, total=False)

ModelPricechartingConsole = TypedDict('ModelPricechartingConsole', {
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelPricechartingCategory = TypedDict('ModelPricechartingCategory', {
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelPricechartingBigMoversResponseDoc = TypedDict('ModelPricechartingBigMoversResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPricechartingBigMoversResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPricechartingBigMoversResponse = TypedDict('ModelPricechartingBigMoversResponse', {
    'categories': NotRequired[list[ModelPricechartingCategory]],
    'category': NotRequired[str],
    'change_unit': NotRequired[str],
    'price_label': NotRequired[str],
    'products': NotRequired[list[ModelPricechartingBigMover]],
    'region': NotRequired[str],
    'sort': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelPricechartingBigMover = TypedDict('ModelPricechartingBigMover', {
    'change': NotRequired[float],
    'console': NotRequired[str],
    'console_slug': NotRequired[str],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'price': NotRequired[float],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

PricechartingBigMoversResponse = ModelPricechartingBigMoversResponseDoc
PricechartingBigMoversParams = TypedDict('PricechartingBigMoversParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': NotRequired[Literal['video-games', 'coins', 'comic-books', 'funko-pops', 'pokemon-cards', 'dragon-ball-cards', 'lorcana-cards', 'magic-cards', 'marvel-cards', 'one-piece-cards', 'star-wars-cards', 'yugioh-cards', 'garbage-pail-cards', 'other-tcg-cards', 'other-cards', 'lego-sets']],
    'sort': NotRequired[Literal['dollar-increase', 'dollar-decrease', 'percent-increase', 'percent-decrease']],
    'region': NotRequired[Literal['all', 'japan', 'ntsc', 'pal']],
}, total=False)

PricechartingCategoriesResponse = ModelPricechartingCategoriesResponseDoc
PricechartingCategoriesParams = TypedDict('PricechartingCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': NotRequired[str],
}, total=False)

PricechartingConsoleResponse = ModelPricechartingConsoleResponseDoc
PricechartingConsoleParams = TypedDict('PricechartingConsoleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'console': Required[str],
    'sort': NotRequired[Literal['popularity', 'highest-price', 'lowest-price', 'name']],
    'cursor': NotRequired[int],
}, total=False)

PricechartingPriceHistoryResponse = ModelPricechartingPriceHistoryResponseDoc
PricechartingPriceHistoryParams = TypedDict('PricechartingPriceHistoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': NotRequired[int],
    'url': NotRequired[str],
    'console': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

PricechartingProductResponse = ModelPricechartingProductResponseDoc
PricechartingProductParams = TypedDict('PricechartingProductParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': NotRequired[int],
    'console': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

PricechartingSearchResponse = ModelPricechartingSearchResponseDoc
PricechartingSearchParams = TypedDict('PricechartingSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'console_uid': NotRequired[str],
    'exclude_variants': NotRequired[bool],
    'sort': NotRequired[Literal['popularity', 'highest-price', 'name']],
}, total=False)

class PricechartingGroup:
    @overload
    def big_movers(self, **params: Unpack[PricechartingBigMoversStreamParams]) -> BinaryIO: ...
    @overload
    def big_movers(self, **params: Unpack[PricechartingBigMoversTextResponseParams]) -> str: ...
    @overload
    def big_movers(self, **params: Unpack[PricechartingBigMoversDefaultParams]) -> PricechartingBigMoversResponse: ...
    @overload
    def categories(self, **params: Unpack[PricechartingCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[PricechartingCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[PricechartingCategoriesDefaultParams]) -> PricechartingCategoriesResponse: ...
    @overload
    def console(self, **params: Unpack[PricechartingConsoleStreamParams]) -> BinaryIO: ...
    @overload
    def console(self, **params: Unpack[PricechartingConsoleTextResponseParams]) -> str: ...
    @overload
    def console(self, **params: Unpack[PricechartingConsoleDefaultParams]) -> PricechartingConsoleResponse: ...
    @overload
    def price_history(self, **params: Unpack[PricechartingPriceHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def price_history(self, **params: Unpack[PricechartingPriceHistoryTextResponseParams]) -> str: ...
    @overload
    def price_history(self, **params: Unpack[PricechartingPriceHistoryDefaultParams]) -> PricechartingPriceHistoryResponse: ...
    @overload
    def product(self, **params: Unpack[PricechartingProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[PricechartingProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[PricechartingProductDefaultParams]) -> PricechartingProductResponse: ...
    @overload
    def search(self, **params: Unpack[PricechartingSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[PricechartingSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[PricechartingSearchDefaultParams]) -> PricechartingSearchResponse: ...

OperationId = Literal[
    'pricecharting-big-movers',
    'pricecharting-categories',
    'pricecharting-console',
    'pricecharting-price-history',
    'pricecharting-product',
    'pricecharting-search',
]

class CrawloraClient:
    pricecharting: PricechartingGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pricecharting-big-movers'],
        params: PricechartingBigMoversParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PricechartingBigMoversResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pricecharting-categories'],
        params: PricechartingCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PricechartingCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pricecharting-console'],
        params: PricechartingConsoleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PricechartingConsoleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pricecharting-price-history'],
        params: PricechartingPriceHistoryParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PricechartingPriceHistoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pricecharting-product'],
        params: PricechartingProductParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PricechartingProductResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pricecharting-search'],
        params: PricechartingSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PricechartingSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['pricecharting-big-movers'],
        params: PricechartingBigMoversParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PricechartingBigMoversResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pricecharting-categories'],
        params: PricechartingCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PricechartingCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pricecharting-console'],
        params: PricechartingConsoleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PricechartingConsoleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pricecharting-price-history'],
        params: PricechartingPriceHistoryParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PricechartingPriceHistoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pricecharting-product'],
        params: PricechartingProductParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PricechartingProductResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pricecharting-search'],
        params: PricechartingSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PricechartingSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class PriceChartingClient(CrawloraClient):
    def __enter__(self) -> PriceChartingClient: ...
    @overload
    def big_movers(self, **params: Unpack[PricechartingBigMoversStreamParams]) -> BinaryIO: ...
    @overload
    def big_movers(self, **params: Unpack[PricechartingBigMoversTextResponseParams]) -> str: ...
    @overload
    def big_movers(self, **params: Unpack[PricechartingBigMoversDefaultParams]) -> PricechartingBigMoversResponse: ...
    @overload
    def categories(self, **params: Unpack[PricechartingCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[PricechartingCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[PricechartingCategoriesDefaultParams]) -> PricechartingCategoriesResponse: ...
    @overload
    def console(self, **params: Unpack[PricechartingConsoleStreamParams]) -> BinaryIO: ...
    @overload
    def console(self, **params: Unpack[PricechartingConsoleTextResponseParams]) -> str: ...
    @overload
    def console(self, **params: Unpack[PricechartingConsoleDefaultParams]) -> PricechartingConsoleResponse: ...
    @overload
    def price_history(self, **params: Unpack[PricechartingPriceHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def price_history(self, **params: Unpack[PricechartingPriceHistoryTextResponseParams]) -> str: ...
    @overload
    def price_history(self, **params: Unpack[PricechartingPriceHistoryDefaultParams]) -> PricechartingPriceHistoryResponse: ...
    @overload
    def product(self, **params: Unpack[PricechartingProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[PricechartingProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[PricechartingProductDefaultParams]) -> PricechartingProductResponse: ...
    @overload
    def search(self, **params: Unpack[PricechartingSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[PricechartingSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[PricechartingSearchDefaultParams]) -> PricechartingSearchResponse: ...

class AsyncPriceChartingClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncPriceChartingClient: ...
    pricecharting: _AsyncPricechartingGroup
    @overload
    async def big_movers(self, **params: Unpack[PricechartingBigMoversStreamParams]) -> BinaryIO: ...
    @overload
    async def big_movers(self, **params: Unpack[PricechartingBigMoversTextResponseParams]) -> str: ...
    @overload
    async def big_movers(self, **params: Unpack[PricechartingBigMoversDefaultParams]) -> PricechartingBigMoversResponse: ...
    @overload
    async def categories(self, **params: Unpack[PricechartingCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[PricechartingCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[PricechartingCategoriesDefaultParams]) -> PricechartingCategoriesResponse: ...
    @overload
    async def console(self, **params: Unpack[PricechartingConsoleStreamParams]) -> BinaryIO: ...
    @overload
    async def console(self, **params: Unpack[PricechartingConsoleTextResponseParams]) -> str: ...
    @overload
    async def console(self, **params: Unpack[PricechartingConsoleDefaultParams]) -> PricechartingConsoleResponse: ...
    @overload
    async def price_history(self, **params: Unpack[PricechartingPriceHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def price_history(self, **params: Unpack[PricechartingPriceHistoryTextResponseParams]) -> str: ...
    @overload
    async def price_history(self, **params: Unpack[PricechartingPriceHistoryDefaultParams]) -> PricechartingPriceHistoryResponse: ...
    @overload
    async def product(self, **params: Unpack[PricechartingProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[PricechartingProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[PricechartingProductDefaultParams]) -> PricechartingProductResponse: ...
    @overload
    async def search(self, **params: Unpack[PricechartingSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[PricechartingSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[PricechartingSearchDefaultParams]) -> PricechartingSearchResponse: ...

class _AsyncPricechartingGroup:
    @overload
    async def big_movers(self, **params: Unpack[PricechartingBigMoversStreamParams]) -> BinaryIO: ...
    @overload
    async def big_movers(self, **params: Unpack[PricechartingBigMoversTextResponseParams]) -> str: ...
    @overload
    async def big_movers(self, **params: Unpack[PricechartingBigMoversDefaultParams]) -> PricechartingBigMoversResponse: ...
    @overload
    async def categories(self, **params: Unpack[PricechartingCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[PricechartingCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[PricechartingCategoriesDefaultParams]) -> PricechartingCategoriesResponse: ...
    @overload
    async def console(self, **params: Unpack[PricechartingConsoleStreamParams]) -> BinaryIO: ...
    @overload
    async def console(self, **params: Unpack[PricechartingConsoleTextResponseParams]) -> str: ...
    @overload
    async def console(self, **params: Unpack[PricechartingConsoleDefaultParams]) -> PricechartingConsoleResponse: ...
    @overload
    async def price_history(self, **params: Unpack[PricechartingPriceHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def price_history(self, **params: Unpack[PricechartingPriceHistoryTextResponseParams]) -> str: ...
    @overload
    async def price_history(self, **params: Unpack[PricechartingPriceHistoryDefaultParams]) -> PricechartingPriceHistoryResponse: ...
    @overload
    async def product(self, **params: Unpack[PricechartingProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[PricechartingProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[PricechartingProductDefaultParams]) -> PricechartingProductResponse: ...
    @overload
    async def search(self, **params: Unpack[PricechartingSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[PricechartingSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[PricechartingSearchDefaultParams]) -> PricechartingSearchResponse: ...

PricechartingBigMoversDefaultParams = TypedDict('PricechartingBigMoversDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': NotRequired[Literal['video-games', 'coins', 'comic-books', 'funko-pops', 'pokemon-cards', 'dragon-ball-cards', 'lorcana-cards', 'magic-cards', 'marvel-cards', 'one-piece-cards', 'star-wars-cards', 'yugioh-cards', 'garbage-pail-cards', 'other-tcg-cards', 'other-cards', 'lego-sets']],
    'sort': NotRequired[Literal['dollar-increase', 'dollar-decrease', 'percent-increase', 'percent-decrease']],
    'region': NotRequired[Literal['all', 'japan', 'ntsc', 'pal']],
}, total=False)

PricechartingBigMoversTextResponseParams = TypedDict('PricechartingBigMoversTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': NotRequired[Literal['video-games', 'coins', 'comic-books', 'funko-pops', 'pokemon-cards', 'dragon-ball-cards', 'lorcana-cards', 'magic-cards', 'marvel-cards', 'one-piece-cards', 'star-wars-cards', 'yugioh-cards', 'garbage-pail-cards', 'other-tcg-cards', 'other-cards', 'lego-sets']],
    'sort': NotRequired[Literal['dollar-increase', 'dollar-decrease', 'percent-increase', 'percent-decrease']],
    'region': NotRequired[Literal['all', 'japan', 'ntsc', 'pal']],
}, total=False)

PricechartingBigMoversStreamParams = TypedDict('PricechartingBigMoversStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': NotRequired[Literal['video-games', 'coins', 'comic-books', 'funko-pops', 'pokemon-cards', 'dragon-ball-cards', 'lorcana-cards', 'magic-cards', 'marvel-cards', 'one-piece-cards', 'star-wars-cards', 'yugioh-cards', 'garbage-pail-cards', 'other-tcg-cards', 'other-cards', 'lego-sets']],
    'sort': NotRequired[Literal['dollar-increase', 'dollar-decrease', 'percent-increase', 'percent-decrease']],
    'region': NotRequired[Literal['all', 'japan', 'ntsc', 'pal']],
}, total=False)

PricechartingCategoriesDefaultParams = TypedDict('PricechartingCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': NotRequired[str],
}, total=False)

PricechartingCategoriesTextResponseParams = TypedDict('PricechartingCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': NotRequired[str],
}, total=False)

PricechartingCategoriesStreamParams = TypedDict('PricechartingCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': NotRequired[str],
}, total=False)

PricechartingConsoleDefaultParams = TypedDict('PricechartingConsoleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'console': Required[str],
    'sort': NotRequired[Literal['popularity', 'highest-price', 'lowest-price', 'name']],
    'cursor': NotRequired[int],
}, total=False)

PricechartingConsoleTextResponseParams = TypedDict('PricechartingConsoleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'console': Required[str],
    'sort': NotRequired[Literal['popularity', 'highest-price', 'lowest-price', 'name']],
    'cursor': NotRequired[int],
}, total=False)

PricechartingConsoleStreamParams = TypedDict('PricechartingConsoleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'console': Required[str],
    'sort': NotRequired[Literal['popularity', 'highest-price', 'lowest-price', 'name']],
    'cursor': NotRequired[int],
}, total=False)

PricechartingPriceHistoryDefaultParams = TypedDict('PricechartingPriceHistoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': NotRequired[int],
    'url': NotRequired[str],
    'console': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

PricechartingPriceHistoryTextResponseParams = TypedDict('PricechartingPriceHistoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': NotRequired[int],
    'url': NotRequired[str],
    'console': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

PricechartingPriceHistoryStreamParams = TypedDict('PricechartingPriceHistoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': NotRequired[int],
    'url': NotRequired[str],
    'console': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

PricechartingProductDefaultParams = TypedDict('PricechartingProductDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': NotRequired[int],
    'console': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

PricechartingProductTextResponseParams = TypedDict('PricechartingProductTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': NotRequired[int],
    'console': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

PricechartingProductStreamParams = TypedDict('PricechartingProductStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': NotRequired[int],
    'console': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

PricechartingSearchDefaultParams = TypedDict('PricechartingSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'console_uid': NotRequired[str],
    'exclude_variants': NotRequired[bool],
    'sort': NotRequired[Literal['popularity', 'highest-price', 'name']],
}, total=False)

PricechartingSearchTextResponseParams = TypedDict('PricechartingSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'console_uid': NotRequired[str],
    'exclude_variants': NotRequired[bool],
    'sort': NotRequired[Literal['popularity', 'highest-price', 'name']],
}, total=False)

PricechartingSearchStreamParams = TypedDict('PricechartingSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'console_uid': NotRequired[str],
    'exclude_variants': NotRequired[bool],
    'sort': NotRequired[Literal['popularity', 'highest-price', 'name']],
}, total=False)
