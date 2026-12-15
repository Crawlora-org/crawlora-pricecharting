# PriceCharting API endpoint reference and client usage

This reference lists all 6 public PriceCharting API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/pricecharting`, `crawlora-pricecharting`, and `crawlora-pricecharting` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape PriceCharting locally; Crawlora is independent from and not endorsed by PriceCharting or its owners.

The package tracks the public API contract revision `sha256:f973436228846f081ada02750a39e219e6a7a73d533a5acad1ee96f3b9de353c` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `pricecharting`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `bigMovers` | `big_movers` | `pricecharting.big_movers` | `GET /pricecharting/big-movers` | `category` (query, optional; values: `video-games`, `coins`, `comic-books`, `funko-pops`, `pokemon-cards`, `dragon-ball-cards`, `lorcana-cards`, `magic-cards`, `marvel-cards`, `one-piece-cards`, `star-wars-cards`, `yugioh-cards`, `garbage-pail-cards`, `other-tcg-cards`, `other-cards`, `lego-sets`), `sort` (query, optional; values: `dollar-increase`, `dollar-decrease`, `percent-increase`, `percent-decrease`), `region` (query, optional; values: `all`, `japan`, `ntsc`, `pal`) | Get PriceCharting's Big Movers report |
| `categories` | `categories` | `pricecharting.categories` | `GET /pricecharting/categories` | `category` (query, optional) | List PriceCharting categories and their consoles or sets |
| `console` | `console` | `pricecharting.console` | `GET /pricecharting/console` | `console` (query, required), `sort` (query, optional; values: `popularity`, `highest-price`, `lowest-price`, `name`), `cursor` (query, optional) | List the products of a PriceCharting console or set |
| `priceHistory` | `price_history` | `pricecharting.price_history` | `GET /pricecharting/price-history` | `id` (query, optional), `url` (query, optional), `console` (query, optional), `slug` (query, optional) | Get a PriceCharting product's monthly price history |
| `product` | `product` | `pricecharting.product` | `GET /pricecharting/product` | `id` (query, optional), `console` (query, optional), `slug` (query, optional), `url` (query, optional) | Get a PriceCharting product's prices and recent sales |
| `search` | `search` | `pricecharting.search` | `GET /pricecharting/search` | `q` (query, required), `console_uid` (query, optional), `exclude_variants` (query, optional), `sort` (query, optional; values: `popularity`, `highest-price`, `name`) | Search PriceCharting products |

## Client forms

- JavaScript: import `PriceChartingClient` (also exported as `Client`) from `@crawlora-org/pricecharting`; use `new PriceChartingClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `PriceChartingClient` (also exported as `Client`) from `crawlora_pricecharting`; use `with PriceChartingClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncPriceChartingClient`, used with `async with` and `await`.
- Rust: add `crawlora-pricecharting` with Cargo; import `Client` and the generated operation parameter struct, then call `client.pricecharting.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-pricecharting/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
