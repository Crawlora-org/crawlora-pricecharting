# crawlora-pricecharting — PriceCharting API client for Python

Python client for Crawlora's hosted PriceCharting API. It exposes 6 API endpoints covering collectible search and details, categories and consoles, price history, and recent movers. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-python-homepage); the package does not run a browser or scrape
PriceCharting locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
PriceCharting or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-python-pricing)

## Install

```sh
python -m pip install crawlora-pricecharting
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_pricecharting import PriceChartingClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with PriceChartingClient(api_key=api_key) as client:
    result_1 = client.search(q='super mario world')
    print(result_1)
    result_2 = client.product(console='super-nintendo', slug='super-mario-world')
    print(result_2)
```

The package also exports `Client` as an alias for `PriceChartingClient`. Operation
methods are available directly in snake_case and through the `pricecharting`
group. The async package client is `AsyncPriceChartingClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-pricecharting/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-pricecharting/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_pricecharting import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(q='super mario world')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-pricecharting/blob/main/examples/python.py) for a complete usage example.

## Supported PriceCharting API endpoints

This package exposes every route below through direct snake_case methods and the `pricecharting` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-pricecharting/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/pricecharting/big-movers` | `pricecharting-big-movers` | Get PriceCharting's Big Movers report |
| `GET` | `/pricecharting/categories` | `pricecharting-categories` | List PriceCharting categories and their consoles or sets |
| `GET` | `/pricecharting/console` | `pricecharting-console` | List the products of a PriceCharting console or set |
| `GET` | `/pricecharting/price-history` | `pricecharting-price-history` | Get a PriceCharting product's monthly price history |
| `GET` | `/pricecharting/product` | `pricecharting-product` | Get a PriceCharting product's prices and recent sales |
| `GET` | `/pricecharting/search` | `pricecharting-search` | Search PriceCharting products |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
