# Crawlora PriceCharting Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `6`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| pricecharting | `pricecharting.big_movers` | `pricecharting-big-movers` | `GET /pricecharting/big-movers` | `category` (query String enum{video-games, coins, comic-books, funko-pops, pokemon-cards, dragon-ball-cards, lorcana-cards, magic-cards, marvel-cards, one-piece-cards, star-wars-cards, yugioh-cards, garbage-pail-cards, other-tcg-cards, other-cards, lego-sets})<br>`sort` (query String enum{dollar-increase, dollar-decrease, percent-increase, percent-decrease})<br>`region` (query String enum{all, japan, ntsc, pal}) | `ApiKeyAuth` | `PricechartingBigMoversResponse` |  |
| pricecharting | `pricecharting.categories` | `pricecharting-categories` | `GET /pricecharting/categories` | `category` (query String) | `ApiKeyAuth` | `PricechartingCategoriesResponse` |  |
| pricecharting | `pricecharting.console` | `pricecharting-console` | `GET /pricecharting/console` | `console` (query String required)<br>`sort` (query String enum{popularity, highest-price, lowest-price, name})<br>`cursor` (query i64) | `ApiKeyAuth` | `PricechartingConsoleResponse` |  |
| pricecharting | `pricecharting.price_history` | `pricecharting-price-history` | `GET /pricecharting/price-history` | `id` (query i64)<br>`url` (query String)<br>`console` (query String)<br>`slug` (query String) | `ApiKeyAuth` | `PricechartingPriceHistoryResponse` |  |
| pricecharting | `pricecharting.product` | `pricecharting-product` | `GET /pricecharting/product` | `id` (query i64)<br>`console` (query String)<br>`slug` (query String)<br>`url` (query String) | `ApiKeyAuth` | `PricechartingProductResponse` |  |
| pricecharting | `pricecharting.search` | `pricecharting-search` | `GET /pricecharting/search` | `q` (query String required)<br>`console_uid` (query String)<br>`exclude_variants` (query bool)<br>`sort` (query String enum{popularity, highest-price, name}) | `ApiKeyAuth` | `PricechartingSearchResponse` |  |
