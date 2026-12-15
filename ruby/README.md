# Crawlora PriceCharting API client for Ruby (`crawlora-pricecharting`)

This Ruby gem calls Crawlora's hosted PriceCharting API at `https://api.crawlora.net/api/v1`. It exposes 6 endpoints covering collectible search and details, categories and consoles, price history, and recent movers; it does not call or scrape PriceCharting directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-ruby-pricing)

## Install

```ruby
gem "crawlora-pricecharting"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/pricecharting"

client = Crawlora::Pricecharting::Client.new
result = client.request("pricecharting-search", JSON.parse("{\"q\": \"super mario world\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 6 API operations.

```ruby
client = Crawlora::Pricecharting::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported PriceCharting API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-pricecharting/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/pricecharting/big-movers` | `pricecharting-big-movers` | Get PriceCharting's Big Movers report |
| `GET` | `/pricecharting/categories` | `pricecharting-categories` | List PriceCharting categories and their consoles or sets |
| `GET` | `/pricecharting/console` | `pricecharting-console` | List the products of a PriceCharting console or set |
| `GET` | `/pricecharting/price-history` | `pricecharting-price-history` | Get a PriceCharting product's monthly price history |
| `GET` | `/pricecharting/product` | `pricecharting-product` | Get a PriceCharting product's prices and recent sales |
| `GET` | `/pricecharting/search` | `pricecharting-search` | Search PriceCharting products |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-pricecharting) for account setup, the API operation reference, and release history.
