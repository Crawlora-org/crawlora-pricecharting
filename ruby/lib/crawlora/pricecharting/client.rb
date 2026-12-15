require "json"
require "net/http"
require "uri"

module Crawlora
  module Pricecharting
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"pricecharting-big-movers": {"bodyParam": null, "bodyRequired": false, "id": "pricecharting-big-movers", "method": "GET", "params": [{"description": "Report category; default video-games", "enum": ["video-games", "coins", "comic-books", "funko-pops", "pokemon-cards", "dragon-ball-cards", "lorcana-cards", "magic-cards", "marvel-cards", "one-piece-cards", "star-wars-cards", "yugioh-cards", "garbage-pail-cards", "other-tcg-cards", "other-cards", "lego-sets"], "in": "query", "name": "category", "type": "string", "x-example": "pokemon-cards"}, {"description": "Order: dollar-increase (default), dollar-decrease, percent-increase or percent-decrease", "enum": ["dollar-increase", "dollar-decrease", "percent-increase", "percent-decrease"], "in": "query", "name": "sort", "type": "string", "x-example": "dollar-increase"}, {"description": "Region filter, video-games only: all (default), japan, ntsc or pal", "enum": ["all", "japan", "ntsc", "pal"], "in": "query", "name": "region", "type": "string", "x-example": "all"}], "path": "/pricecharting/big-movers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["video-games", "coins", "comic-books", "funko-pops", "pokemon-cards", "dragon-ball-cards", "lorcana-cards", "magic-cards", "marvel-cards", "one-piece-cards", "star-wars-cards", "yugioh-cards", "garbage-pail-cards", "other-tcg-cards", "other-cards", "lego-sets"], "in": "query", "name": "category", "type": "string"}, {"enum": ["dollar-increase", "dollar-decrease", "percent-increase", "percent-decrease"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["all", "japan", "ntsc", "pal"], "in": "query", "name": "region", "type": "string"}], "security": ["ApiKeyAuth"]}, "pricecharting-categories": {"bodyParam": null, "bodyRequired": false, "id": "pricecharting-categories", "method": "GET", "params": [{"description": "Category slug from the category list, for example pokemon-cards; omit for the category list", "in": "query", "name": "category", "type": "string", "x-example": "pokemon-cards"}], "path": "/pricecharting/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "type": "string"}], "security": ["ApiKeyAuth"]}, "pricecharting-console": {"bodyParam": null, "bodyRequired": false, "id": "pricecharting-console", "method": "GET", "params": [{"description": "Console or set slug from pricecharting-categories, for example pokemon-base-set or nes", "in": "query", "name": "console", "required": true, "type": "string", "x-example": "pokemon-base-set"}, {"description": "Ordering; defaults to popularity", "enum": ["popularity", "highest-price", "lowest-price", "name"], "in": "query", "name": "sort", "type": "string", "x-example": "highest-price"}, {"description": "The previous response's next_cursor; omit for the first page", "in": "query", "name": "cursor", "type": "integer", "x-example": 150}], "path": "/pricecharting/console", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "console", "required": true, "type": "string"}, {"enum": ["popularity", "highest-price", "lowest-price", "name"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "cursor", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pricecharting-price-history": {"bodyParam": null, "bodyRequired": false, "id": "pricecharting-price-history", "method": "GET", "params": [{"description": "PriceCharting product id from pricecharting-search or pricecharting-console (costs one extra request)", "in": "query", "name": "id", "type": "integer", "x-example": 630417}, {"description": "A pricecharting.com/game/<console>/<slug> product address", "in": "query", "name": "url", "type": "string", "x-example": "https://www.pricecharting.com/game/pokemon-base-set/charizard-4"}, {"description": "Console or set slug, used together with slug", "in": "query", "name": "console", "type": "string", "x-example": "pokemon-base-set"}, {"description": "Product slug, used together with console", "in": "query", "name": "slug", "type": "string", "x-example": "charizard-4"}], "path": "/pricecharting/price-history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "integer"}, {"in": "query", "name": "url", "type": "string"}, {"in": "query", "name": "console", "type": "string"}, {"in": "query", "name": "slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "pricecharting-product": {"bodyParam": null, "bodyRequired": false, "id": "pricecharting-product", "method": "GET", "params": [{"description": "PriceCharting product id from search or console results; costs one extra request to resolve", "in": "query", "name": "id", "type": "integer", "x-example": 630417}, {"description": "Console or set slug (for example pokemon-base-set); use with slug", "in": "query", "name": "console", "type": "string", "x-example": "pokemon-base-set"}, {"description": "Product slug from pricecharting.com/game/<console>/<slug>; use with console", "in": "query", "name": "slug", "type": "string", "x-example": "charizard-4"}, {"description": "A pricecharting.com product page address, instead of id or console and slug", "in": "query", "name": "url", "type": "string", "x-example": "https://www.pricecharting.com/game/pokemon-base-set/charizard-4"}], "path": "/pricecharting/product", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "integer"}, {"in": "query", "name": "console", "type": "string"}, {"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "pricecharting-search": {"bodyParam": null, "bodyRequired": false, "id": "pricecharting-search", "method": "GET", "params": [{"description": "Search text, 2 to 100 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "charizard"}, {"description": "Restrict to one console or set by its console_uid (for example G10623), as returned in search results and by pricecharting-console", "in": "query", "name": "console_uid", "type": "string", "x-example": "G10623"}, {"description": "Drop variant printings such as 1st Edition", "in": "query", "name": "exclude_variants", "type": "boolean", "x-example": true}, {"description": "Ordering; defaults to popularity", "enum": ["popularity", "highest-price", "name"], "in": "query", "name": "sort", "type": "string", "x-example": "highest-price"}], "path": "/pricecharting/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "console_uid", "type": "string"}, {"in": "query", "name": "exclude_variants", "type": "boolean"}, {"enum": ["popularity", "highest-price", "name"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["pricecharting-big-movers", "pricecharting-categories", "pricecharting-console", "pricecharting-price-history", "pricecharting-product", "pricecharting-search"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-pricecharting-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('big_movers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pricecharting-big-movers', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pricecharting-categories', params, response_type: response_type)
      end
      define_method('console') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pricecharting-console', params, response_type: response_type)
      end
      define_method('price_history') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pricecharting-price-history', params, response_type: response_type)
      end
      define_method('product') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pricecharting-product', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pricecharting-search', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
