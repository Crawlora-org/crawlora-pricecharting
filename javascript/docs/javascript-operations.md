# Crawlora PriceCharting JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `6`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| pricecharting | `pricecharting.bigMovers` | `pricecharting-big-movers` | `GET /pricecharting/big-movers` | `category` (query "video-games" \| "coins" \| "comic-books" \| "funko-pops" \| "pokemon-cards" \| "dragon-ball-cards" \| "lorcana-cards" \| "magic-cards" \| "marvel-cards" \| "one-piece-cards" \| "star-wars-cards" \| "yugioh-cards" \| "garbage-pail-cards" \| "other-tcg-cards" \| "other-cards" \| "lego-sets")<br>`sort` (query "dollar-increase" \| "dollar-decrease" \| "percent-increase" \| "percent-decrease")<br>`region` (query "all" \| "japan" \| "ntsc" \| "pal") | `ApiKeyAuth` | `PricechartingBigMoversResponse` |  |
| pricecharting | `pricecharting.categories` | `pricecharting-categories` | `GET /pricecharting/categories` | `category` (query string) | `ApiKeyAuth` | `PricechartingCategoriesResponse` |  |
| pricecharting | `pricecharting.console` | `pricecharting-console` | `GET /pricecharting/console` | `console` (query string required)<br>`sort` (query "popularity" \| "highest-price" \| "lowest-price" \| "name")<br>`cursor` (query number) | `ApiKeyAuth` | `PricechartingConsoleResponse` |  |
| pricecharting | `pricecharting.priceHistory` | `pricecharting-price-history` | `GET /pricecharting/price-history` | `id` (query number)<br>`url` (query string)<br>`console` (query string)<br>`slug` (query string) | `ApiKeyAuth` | `PricechartingPriceHistoryResponse` |  |
| pricecharting | `pricecharting.product` | `pricecharting-product` | `GET /pricecharting/product` | `id` (query number)<br>`console` (query string)<br>`slug` (query string)<br>`url` (query string) | `ApiKeyAuth` | `PricechartingProductResponse` |  |
| pricecharting | `pricecharting.search` | `pricecharting-search` | `GET /pricecharting/search` | `q` (query string required)<br>`console_uid` (query string)<br>`exclude_variants` (query boolean)<br>`sort` (query "popularity" \| "highest-price" \| "name") | `ApiKeyAuth` | `PricechartingSearchResponse` |  |
