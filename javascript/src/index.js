import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class PriceChartingClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-pricecharting-js/0.1.0" });
    this["bigMovers"] = (...args) => this.request("pricecharting-big-movers", ...args);
    this["categories"] = (...args) => this.request("pricecharting-categories", ...args);
    this["console"] = (...args) => this.request("pricecharting-console", ...args);
    this["priceHistory"] = (...args) => this.request("pricecharting-price-history", ...args);
    this["product"] = (...args) => this.request("pricecharting-product", ...args);
    this["search"] = (...args) => this.request("pricecharting-search", ...args);
  }
}

export { PriceChartingClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default PriceChartingClient;
