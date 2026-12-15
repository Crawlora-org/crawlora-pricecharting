<?php

declare(strict_types=1);

namespace Crawlora\Pricecharting;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'pricecharting';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 6;
    public const OPERATION_IDS = ["pricecharting-big-movers", "pricecharting-categories", "pricecharting-console", "pricecharting-price-history", "pricecharting-product", "pricecharting-search"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"pricecharting-big-movers": {"bodyParam": null, "bodyRequired": false, "id": "pricecharting-big-movers", "method": "GET", "params": [{"description": "Report category; default video-games", "enum": ["video-games", "coins", "comic-books", "funko-pops", "pokemon-cards", "dragon-ball-cards", "lorcana-cards", "magic-cards", "marvel-cards", "one-piece-cards", "star-wars-cards", "yugioh-cards", "garbage-pail-cards", "other-tcg-cards", "other-cards", "lego-sets"], "in": "query", "name": "category", "type": "string", "x-example": "pokemon-cards"}, {"description": "Order: dollar-increase (default), dollar-decrease, percent-increase or percent-decrease", "enum": ["dollar-increase", "dollar-decrease", "percent-increase", "percent-decrease"], "in": "query", "name": "sort", "type": "string", "x-example": "dollar-increase"}, {"description": "Region filter, video-games only: all (default), japan, ntsc or pal", "enum": ["all", "japan", "ntsc", "pal"], "in": "query", "name": "region", "type": "string", "x-example": "all"}], "path": "/pricecharting/big-movers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["video-games", "coins", "comic-books", "funko-pops", "pokemon-cards", "dragon-ball-cards", "lorcana-cards", "magic-cards", "marvel-cards", "one-piece-cards", "star-wars-cards", "yugioh-cards", "garbage-pail-cards", "other-tcg-cards", "other-cards", "lego-sets"], "in": "query", "name": "category", "type": "string"}, {"enum": ["dollar-increase", "dollar-decrease", "percent-increase", "percent-decrease"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["all", "japan", "ntsc", "pal"], "in": "query", "name": "region", "type": "string"}], "security": ["ApiKeyAuth"]}, "pricecharting-categories": {"bodyParam": null, "bodyRequired": false, "id": "pricecharting-categories", "method": "GET", "params": [{"description": "Category slug from the category list, for example pokemon-cards; omit for the category list", "in": "query", "name": "category", "type": "string", "x-example": "pokemon-cards"}], "path": "/pricecharting/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "type": "string"}], "security": ["ApiKeyAuth"]}, "pricecharting-console": {"bodyParam": null, "bodyRequired": false, "id": "pricecharting-console", "method": "GET", "params": [{"description": "Console or set slug from pricecharting-categories, for example pokemon-base-set or nes", "in": "query", "name": "console", "required": true, "type": "string", "x-example": "pokemon-base-set"}, {"description": "Ordering; defaults to popularity", "enum": ["popularity", "highest-price", "lowest-price", "name"], "in": "query", "name": "sort", "type": "string", "x-example": "highest-price"}, {"description": "The previous response's next_cursor; omit for the first page", "in": "query", "name": "cursor", "type": "integer", "x-example": 150}], "path": "/pricecharting/console", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "console", "required": true, "type": "string"}, {"enum": ["popularity", "highest-price", "lowest-price", "name"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "cursor", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pricecharting-price-history": {"bodyParam": null, "bodyRequired": false, "id": "pricecharting-price-history", "method": "GET", "params": [{"description": "PriceCharting product id from pricecharting-search or pricecharting-console (costs one extra request)", "in": "query", "name": "id", "type": "integer", "x-example": 630417}, {"description": "A pricecharting.com/game/<console>/<slug> product address", "in": "query", "name": "url", "type": "string", "x-example": "https://www.pricecharting.com/game/pokemon-base-set/charizard-4"}, {"description": "Console or set slug, used together with slug", "in": "query", "name": "console", "type": "string", "x-example": "pokemon-base-set"}, {"description": "Product slug, used together with console", "in": "query", "name": "slug", "type": "string", "x-example": "charizard-4"}], "path": "/pricecharting/price-history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "integer"}, {"in": "query", "name": "url", "type": "string"}, {"in": "query", "name": "console", "type": "string"}, {"in": "query", "name": "slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "pricecharting-product": {"bodyParam": null, "bodyRequired": false, "id": "pricecharting-product", "method": "GET", "params": [{"description": "PriceCharting product id from search or console results; costs one extra request to resolve", "in": "query", "name": "id", "type": "integer", "x-example": 630417}, {"description": "Console or set slug (for example pokemon-base-set); use with slug", "in": "query", "name": "console", "type": "string", "x-example": "pokemon-base-set"}, {"description": "Product slug from pricecharting.com/game/<console>/<slug>; use with console", "in": "query", "name": "slug", "type": "string", "x-example": "charizard-4"}, {"description": "A pricecharting.com product page address, instead of id or console and slug", "in": "query", "name": "url", "type": "string", "x-example": "https://www.pricecharting.com/game/pokemon-base-set/charizard-4"}], "path": "/pricecharting/product", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "integer"}, {"in": "query", "name": "console", "type": "string"}, {"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "pricecharting-search": {"bodyParam": null, "bodyRequired": false, "id": "pricecharting-search", "method": "GET", "params": [{"description": "Search text, 2 to 100 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "charizard"}, {"description": "Restrict to one console or set by its console_uid (for example G10623), as returned in search results and by pricecharting-console", "in": "query", "name": "console_uid", "type": "string", "x-example": "G10623"}, {"description": "Drop variant printings such as 1st Edition", "in": "query", "name": "exclude_variants", "type": "boolean", "x-example": true}, {"description": "Ordering; defaults to popularity", "enum": ["popularity", "highest-price", "name"], "in": "query", "name": "sort", "type": "string", "x-example": "highest-price"}], "path": "/pricecharting/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "console_uid", "type": "string"}, {"in": "query", "name": "exclude_variants", "type": "boolean"}, {"enum": ["popularity", "highest-price", "name"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-pricecharting-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function big_movers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pricecharting-big-movers", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pricecharting-categories", $params, $responseType);
    }
    public function console(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pricecharting-console", $params, $responseType);
    }
    public function price_history(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pricecharting-price-history", $params, $responseType);
    }
    public function product(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pricecharting-product", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pricecharting-search", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
