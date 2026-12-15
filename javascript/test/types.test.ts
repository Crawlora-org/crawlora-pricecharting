import { PriceChartingClient } from "../src/index.js";

const client = new PriceChartingClient({ apiKey: "test-key" });
void client.console({"console": "sample"});
void client.request("pricecharting-console", {"console": "sample"});
const streamResponse: Promise<Response> = client.request("pricecharting-console", {"console": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("pricecharting-console", {"console": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.console({"console": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("pricecharting-console", {"console": "sample", "sort": "popularity", "cursor": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("pricecharting-console", {"console": "sample"}, { responseType: "text" });
void rawText;


void client.bigMovers();
void client.request("pricecharting-big-movers");
// @ts-expect-error The selected operation requires its documented params.
void client.console();
