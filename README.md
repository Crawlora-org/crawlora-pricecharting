# PriceCharting clients for Crawlora

Official Crawlora client packages for the hosted PriceCharting API. Access 6 API endpoints covering collectible search and details, categories and consoles, price history, and recent movers from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape PriceCharting locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by PriceCharting or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/pricecharting`](javascript/README.md)
- Python: [`crawlora-pricecharting`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-pricecharting`](go.mod)
- Ruby: [`crawlora-pricecharting`](ruby/README.md)
- Java: [`net.crawlora:crawlora-pricecharting:0.1.0`](java/README.md)
- PHP: [`crawlora/pricecharting`](php/README.md)
- Rust: [`crawlora-pricecharting`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 6 selected public PriceCharting API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/pricecharting/big-movers` | `pricecharting-big-movers` | Get PriceCharting's Big Movers report |
| `GET` | `/pricecharting/categories` | `pricecharting-categories` | List PriceCharting categories and their consoles or sets |
| `GET` | `/pricecharting/console` | `pricecharting-console` | List the products of a PriceCharting console or set |
| `GET` | `/pricecharting/price-history` | `pricecharting-price-history` | Get a PriceCharting product's monthly price history |
| `GET` | `/pricecharting/product` | `pricecharting-product` | Get a PriceCharting product's prices and recent sales |
| `GET` | `/pricecharting/search` | `pricecharting-search` | Search PriceCharting products |

## License

MIT. See [LICENSE](LICENSE).
