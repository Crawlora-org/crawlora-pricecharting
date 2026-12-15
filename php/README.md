# Crawlora PriceCharting API client for PHP (`crawlora/pricecharting`)

This PHP package calls Crawlora's hosted PriceCharting API at `https://api.crawlora.net/api/v1`. It exposes 6 endpoints covering collectible search and details, categories and consoles, price history, and recent movers. It does not call or scrape PriceCharting directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-php-pricing)

## Install

```sh
composer require crawlora/pricecharting
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Pricecharting\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("pricecharting-search", ['q' => 'super mario world']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 6 API operations.

## Supported PriceCharting API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-pricecharting/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/pricecharting/big-movers` | `pricecharting-big-movers` | Get PriceCharting's Big Movers report |
| `GET` | `/pricecharting/categories` | `pricecharting-categories` | List PriceCharting categories and their consoles or sets |
| `GET` | `/pricecharting/console` | `pricecharting-console` | List the products of a PriceCharting console or set |
| `GET` | `/pricecharting/price-history` | `pricecharting-price-history` | Get a PriceCharting product's monthly price history |
| `GET` | `/pricecharting/product` | `pricecharting-product` | Get a PriceCharting product's prices and recent sales |
| `GET` | `/pricecharting/search` | `pricecharting-search` | Search PriceCharting products |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-pricecharting). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-pricecharting/blob/main/docs/usage.md).
