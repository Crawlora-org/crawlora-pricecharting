import { PriceChartingClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new PriceChartingClient({ apiKey });

  const search = await client.search({ q: "super mario world" });
  console.log("search", search);
  const product = await client.product({ console: "super-nintendo", slug: "super-mario-world" });
  console.log("product", product);
