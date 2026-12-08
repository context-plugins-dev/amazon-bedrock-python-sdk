<!-- Generated file — do not edit; regenerated with the SDK. -->

# RateLimits — operations

Accessor: `client.rate_limits` · Source: `amazon_bedrock/apis/rate_limits.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.rate_limits.batch_put_gateway_rate_limits

- **Route**: `PUT /gateways/{gatewayIdentifier}/rate-limits/batch`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def batch_put_gateway_rate_limits(gateway_identifier: str, *, body: GatewaysRateLimitsBatchRequest | GatewaysRateLimitsBatchRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gateway_identifier`
- **Params**: `gateway_identifier` — path `gatewayIdentifier` · `body` — JSON body
- **Returns (parsed)**: `BatchPutGatewayRateLimitsResponse`
- **Returns (raw)**: `ApiResult[BatchPutGatewayRateLimitsResponse, BatchPutGatewayRateLimitsErrorBody]`
- **Error**: `BatchPutGatewayRateLimitsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GatewaysRateLimitsBatchRequest` | `amazon_bedrock/models/gateways_rate_limits_batch_request.py` |
| `GatewaysRateLimitsBatchRequestDict` | `amazon_bedrock/models/gateways_rate_limits_batch_request.py` |
| `BatchPutGatewayRateLimitsResponse` | `amazon_bedrock/models/batch_put_gateway_rate_limits_response.py` |
| `BatchPutGatewayRateLimitsErrorBody` | `amazon_bedrock/errors/batch_put_gateway_rate_limits_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.rate_limits.create_gateway_rate_limit

- **Route**: `POST /gateways/{gatewayIdentifier}/rate-limits`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_gateway_rate_limit(gateway_identifier: str, *, body: GatewaysRateLimitsRequest | GatewaysRateLimitsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gateway_identifier`
- **Params**: `gateway_identifier` — path `gatewayIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateGatewayRateLimitResponse`
- **Returns (raw)**: `ApiResult[CreateGatewayRateLimitResponse, CreateGatewayRateLimitErrorBody]`
- **Error**: `CreateGatewayRateLimitErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GatewaysRateLimitsRequest` | `amazon_bedrock/models/gateways_rate_limits_request.py` |
| `GatewaysRateLimitsRequestDict` | `amazon_bedrock/models/gateways_rate_limits_request.py` |
| `CreateGatewayRateLimitResponse` | `amazon_bedrock/models/create_gateway_rate_limit_response.py` |
| `CreateGatewayRateLimitErrorBody` | `amazon_bedrock/errors/create_gateway_rate_limit_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.rate_limits.delete_gateway_rate_limit

- **Route**: `DELETE /gateways/{gatewayIdentifier}/rate-limits/{rateLimitId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_gateway_rate_limit(gateway_identifier: str, rate_limit_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gateway_identifier`, `rate_limit_id`
- **Params**: `gateway_identifier` — path `gatewayIdentifier` · `rate_limit_id` — path `rateLimitId`
- **Returns (parsed)**: `DeleteGatewayRateLimitResponse`
- **Returns (raw)**: `ApiResult[DeleteGatewayRateLimitResponse, DeleteGatewayRateLimitErrorBody]`
- **Error**: `DeleteGatewayRateLimitErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteGatewayRateLimitResponse` | `amazon_bedrock/models/delete_gateway_rate_limit_response.py` |
| `DeleteGatewayRateLimitErrorBody` | `amazon_bedrock/errors/delete_gateway_rate_limit_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.rate_limits.get_gateway_rate_limit

- **Route**: `GET /gateways/{gatewayIdentifier}/rate-limits/{rateLimitId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_gateway_rate_limit(gateway_identifier: str, rate_limit_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gateway_identifier`, `rate_limit_id`
- **Params**: `gateway_identifier` — path `gatewayIdentifier` · `rate_limit_id` — path `rateLimitId`
- **Returns (parsed)**: `GetGatewayRateLimitResponse`
- **Returns (raw)**: `ApiResult[GetGatewayRateLimitResponse, GetGatewayRateLimitErrorBody]`
- **Error**: `GetGatewayRateLimitErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetGatewayRateLimitResponse` | `amazon_bedrock/models/get_gateway_rate_limit_response.py` |
| `GetGatewayRateLimitErrorBody` | `amazon_bedrock/errors/get_gateway_rate_limit_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.rate_limits.list_gateway_rate_limits

- **Route**: `GET /gateways/{gatewayIdentifier}/rate-limits`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_gateway_rate_limits(gateway_identifier: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gateway_identifier`
- **Params**: `gateway_identifier` — path `gatewayIdentifier` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListGatewayRateLimitsResponse`
- **Returns (raw)**: `ApiResult[ListGatewayRateLimitsResponse, ListGatewayRateLimitsErrorBody]`
- **Error**: `ListGatewayRateLimitsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListGatewayRateLimitsResponse` | `amazon_bedrock/models/list_gateway_rate_limits_response.py` |
| `ListGatewayRateLimitsErrorBody` | `amazon_bedrock/errors/list_gateway_rate_limits_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.rate_limits.update_gateway_rate_limit

- **Route**: `PATCH /gateways/{gatewayIdentifier}/rate-limits/{rateLimitId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_gateway_rate_limit(gateway_identifier: str, rate_limit_id: str, *, body: GatewaysRateLimitsRequestUpdateGatewayRateLimit | GatewaysRateLimitsRequestUpdateGatewayRateLimitDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gateway_identifier`, `rate_limit_id`
- **Params**: `gateway_identifier` — path `gatewayIdentifier` · `rate_limit_id` — path `rateLimitId` · `body` — JSON body
- **Returns (parsed)**: `UpdateGatewayRateLimitResponse`
- **Returns (raw)**: `ApiResult[UpdateGatewayRateLimitResponse, UpdateGatewayRateLimitErrorBody]`
- **Error**: `UpdateGatewayRateLimitErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GatewaysRateLimitsRequestUpdateGatewayRateLimit` | `amazon_bedrock/models/gateways_rate_limits_request_update_gateway_rate_limit.py` |
| `GatewaysRateLimitsRequestUpdateGatewayRateLimitDict` | `amazon_bedrock/models/gateways_rate_limits_request_update_gateway_rate_limit.py` |
| `UpdateGatewayRateLimitResponse` | `amazon_bedrock/models/update_gateway_rate_limit_response.py` |
| `UpdateGatewayRateLimitErrorBody` | `amazon_bedrock/errors/update_gateway_rate_limit_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

