<!-- Generated file — do not edit; regenerated with the SDK. -->

# Targets — operations

Accessor: `client.targets` · Source: `amazon_bedrock/apis/targets.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.targets.create_gateway_target

- **Route**: `POST /gateways/{gatewayIdentifier}/targets/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_gateway_target(gateway_identifier: str, *, body: GatewaysTargetsRequest | GatewaysTargetsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gateway_identifier`
- **Params**: `gateway_identifier` — path `gatewayIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateGatewayTargetResponse`
- **Returns (raw)**: `ApiResult[CreateGatewayTargetResponse, CreateGatewayTargetErrorBody]`
- **Error**: `CreateGatewayTargetErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GatewaysTargetsRequest` | `amazon_bedrock/models/gateways_targets_request.py` |
| `GatewaysTargetsRequestDict` | `amazon_bedrock/models/gateways_targets_request.py` |
| `CreateGatewayTargetResponse` | `amazon_bedrock/models/create_gateway_target_response.py` |
| `CreateGatewayTargetErrorBody` | `amazon_bedrock/errors/create_gateway_target_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.targets.delete_gateway_target

- **Route**: `DELETE /gateways/{gatewayIdentifier}/targets/{targetId}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_gateway_target(gateway_identifier: str, target_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gateway_identifier`, `target_id`
- **Params**: `gateway_identifier` — path `gatewayIdentifier` · `target_id` — path `targetId`
- **Returns (parsed)**: `DeleteGatewayTargetResponse`
- **Returns (raw)**: `ApiResult[DeleteGatewayTargetResponse, DeleteGatewayTargetErrorBody]`
- **Error**: `DeleteGatewayTargetErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteGatewayTargetResponse` | `amazon_bedrock/models/delete_gateway_target_response.py` |
| `DeleteGatewayTargetErrorBody` | `amazon_bedrock/errors/delete_gateway_target_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.targets.get_gateway_target

- **Route**: `GET /gateways/{gatewayIdentifier}/targets/{targetId}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_gateway_target(gateway_identifier: str, target_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gateway_identifier`, `target_id`
- **Params**: `gateway_identifier` — path `gatewayIdentifier` · `target_id` — path `targetId`
- **Returns (parsed)**: `GetGatewayTargetResponse`
- **Returns (raw)**: `ApiResult[GetGatewayTargetResponse, GetGatewayTargetErrorBody]`
- **Error**: `GetGatewayTargetErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetGatewayTargetResponse` | `amazon_bedrock/models/get_gateway_target_response.py` |
| `GetGatewayTargetErrorBody` | `amazon_bedrock/errors/get_gateway_target_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.targets.list_gateway_targets

- **Route**: `GET /gateways/{gatewayIdentifier}/targets/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_gateway_targets(gateway_identifier: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gateway_identifier`
- **Params**: `gateway_identifier` — path `gatewayIdentifier` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListGatewayTargetsResponse`
- **Returns (raw)**: `ApiResult[ListGatewayTargetsResponse, ListGatewayTargetsErrorBody]`
- **Error**: `ListGatewayTargetsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListGatewayTargetsResponse` | `amazon_bedrock/models/list_gateway_targets_response.py` |
| `ListGatewayTargetsErrorBody` | `amazon_bedrock/errors/list_gateway_targets_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.targets.update_gateway_target

- **Route**: `PUT /gateways/{gatewayIdentifier}/targets/{targetId}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_gateway_target(gateway_identifier: str, target_id: str, *, body: GatewaysTargetsRequestUpdateGatewayTarget | GatewaysTargetsRequestUpdateGatewayTargetDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gateway_identifier`, `target_id`
- **Params**: `gateway_identifier` — path `gatewayIdentifier` · `target_id` — path `targetId` · `body` — JSON body
- **Returns (parsed)**: `UpdateGatewayTargetResponse`
- **Returns (raw)**: `ApiResult[UpdateGatewayTargetResponse, UpdateGatewayTargetErrorBody]`
- **Error**: `UpdateGatewayTargetErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GatewaysTargetsRequestUpdateGatewayTarget` | `amazon_bedrock/models/gateways_targets_request_update_gateway_target.py` |
| `GatewaysTargetsRequestUpdateGatewayTargetDict` | `amazon_bedrock/models/gateways_targets_request_update_gateway_target.py` |
| `UpdateGatewayTargetResponse` | `amazon_bedrock/models/update_gateway_target_response.py` |
| `UpdateGatewayTargetErrorBody` | `amazon_bedrock/errors/update_gateway_target_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

