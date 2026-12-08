<!-- Generated file — do not edit; regenerated with the SDK. -->

# Gateways — operations

Accessor: `client.gateways` · Source: `amazon_bedrock/apis/gateways.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.gateways.create_gateway

- **Route**: `POST /gateways/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_gateway(*, body: GatewaysRequest | GatewaysRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateGatewayResponse`
- **Returns (raw)**: `ApiResult[CreateGatewayResponse, CreateGatewayErrorBody]`
- **Error**: `CreateGatewayErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GatewaysRequest` | `amazon_bedrock/models/gateways_request.py` |
| `GatewaysRequestDict` | `amazon_bedrock/models/gateways_request.py` |
| `CreateGatewayResponse` | `amazon_bedrock/models/create_gateway_response.py` |
| `CreateGatewayErrorBody` | `amazon_bedrock/errors/create_gateway_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.gateways.delete_gateway

- **Route**: `DELETE /gateways/{gatewayIdentifier}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_gateway(gateway_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gateway_identifier`
- **Params**: `gateway_identifier` — path `gatewayIdentifier`
- **Returns (parsed)**: `DeleteGatewayResponse`
- **Returns (raw)**: `ApiResult[DeleteGatewayResponse, DeleteGatewayErrorBody]`
- **Error**: `DeleteGatewayErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteGatewayResponse` | `amazon_bedrock/models/delete_gateway_response.py` |
| `DeleteGatewayErrorBody` | `amazon_bedrock/errors/delete_gateway_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.gateways.get_gateway

- **Route**: `GET /gateways/{gatewayIdentifier}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_gateway(gateway_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gateway_identifier`
- **Params**: `gateway_identifier` — path `gatewayIdentifier`
- **Returns (parsed)**: `GetGatewayResponse`
- **Returns (raw)**: `ApiResult[GetGatewayResponse, GetGatewayErrorBody]`
- **Error**: `GetGatewayErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetGatewayResponse` | `amazon_bedrock/models/get_gateway_response.py` |
| `GetGatewayErrorBody` | `amazon_bedrock/errors/get_gateway_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.gateways.list_gateways

- **Route**: `GET /gateways/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_gateways(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListGatewaysResponse`
- **Returns (raw)**: `ApiResult[ListGatewaysResponse, ListGatewaysErrorBody]`
- **Error**: `ListGatewaysErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListGatewaysResponse` | `amazon_bedrock/models/list_gateways_response.py` |
| `ListGatewaysErrorBody` | `amazon_bedrock/errors/list_gateways_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.gateways.update_gateway

- **Route**: `PUT /gateways/{gatewayIdentifier}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_gateway(gateway_identifier: str, *, body: GatewaysRequestUpdateGateway | GatewaysRequestUpdateGatewayDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gateway_identifier`
- **Params**: `gateway_identifier` — path `gatewayIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateGatewayResponse`
- **Returns (raw)**: `ApiResult[UpdateGatewayResponse, UpdateGatewayErrorBody]`
- **Error**: `UpdateGatewayErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GatewaysRequestUpdateGateway` | `amazon_bedrock/models/gateways_request_update_gateway.py` |
| `GatewaysRequestUpdateGatewayDict` | `amazon_bedrock/models/gateways_request_update_gateway.py` |
| `UpdateGatewayResponse` | `amazon_bedrock/models/update_gateway_response.py` |
| `UpdateGatewayErrorBody` | `amazon_bedrock/errors/update_gateway_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

