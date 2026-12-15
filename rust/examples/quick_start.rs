use crawlora_pricecharting::{
    Client, ModelPricechartingSearchResponseDoc, PricechartingSearchParams,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .pricecharting
        .search(PricechartingSearchParams {
            q: Some("super mario world".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelPricechartingSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
