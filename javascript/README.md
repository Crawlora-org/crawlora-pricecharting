# @crawlora-org/pricecharting — PriceCharting API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted PriceCharting API.
It exposes 6 API endpoints for collectible search and details, categories and consoles, price history, and recent movers through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-javascript-homepage). It does not run a browser or scrape PriceCharting locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by PriceCharting or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-javascript-pricing)

## Install

```sh
npm install @crawlora-org/pricecharting
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { PriceChartingClient } from "@crawlora-org/pricecharting";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new PriceChartingClient({ apiKey });
const result1 = await client.search({ q: "super mario world" });
console.log(result1);
const result2 = await client.product({ console: "super-nintendo", slug: "super-mario-world" });
console.log(result2);
```

The client also exports `Client` as an alias for `PriceChartingClient`. Operation
methods are available directly in camelCase and through the `pricecharting`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-pricecharting/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-pricecharting/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported PriceCharting API endpoints

This package exposes each route below as a direct method and through the `pricecharting` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-pricecharting/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/pricecharting/big-movers` | `pricecharting-big-movers` | Get PriceCharting's Big Movers report |
| `GET` | `/pricecharting/categories` | `pricecharting-categories` | List PriceCharting categories and their consoles or sets |
| `GET` | `/pricecharting/console` | `pricecharting-console` | List the products of a PriceCharting console or set |
| `GET` | `/pricecharting/price-history` | `pricecharting-price-history` | Get a PriceCharting product's monthly price history |
| `GET` | `/pricecharting/product` | `pricecharting-product` | Get a PriceCharting product's prices and recent sales |
| `GET` | `/pricecharting/search` | `pricecharting-search` | Search PriceCharting products |

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
