require_relative "lib/crawlora/pricecharting/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-pricecharting"
  spec.version = Crawlora::Pricecharting::VERSION
  spec.summary = "PriceCharting API client for Crawlora (6 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted PriceCharting API. Access collectible search and details, categories and consoles, price history, and recent movers. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pricecharting-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-pricecharting", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-pricecharting/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
