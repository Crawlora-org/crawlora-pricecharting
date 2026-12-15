import os

from crawlora_pricecharting import PriceChartingClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with PriceChartingClient(api_key=api_key) as client:
    search = client.search(q='super mario world')
    print('search', search)
    product = client.product(console='super-nintendo', slug='super-mario-world')
    print('product', product)
