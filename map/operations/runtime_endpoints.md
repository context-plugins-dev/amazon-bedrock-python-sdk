<!-- Generated file — do not edit; regenerated with the SDK. -->

# RuntimeEndpoints — operations

Accessor: `client.runtime_endpoints` · Source: `amazon_bedrock/apis/runtime_endpoints.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.runtime_endpoints.create_agent_runtime_endpoint

- **Route**: `PUT /runtimes/{agentRuntimeId}/runtime-endpoints/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_agent_runtime_endpoint(agent_runtime_id: str, *, body: RuntimesRuntimeEndpointsRequest | RuntimesRuntimeEndpointsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_runtime_id`
- **Params**: `agent_runtime_id` — path `agentRuntimeId` · `body` — JSON body
- **Returns (parsed)**: `CreateAgentRuntimeEndpointResponse`
- **Returns (raw)**: `ApiResult[CreateAgentRuntimeEndpointResponse, CreateAgentRuntimeEndpointErrorBody]`
- **Error**: `CreateAgentRuntimeEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RuntimesRuntimeEndpointsRequest` | `amazon_bedrock/models/runtimes_runtime_endpoints_request.py` |
| `RuntimesRuntimeEndpointsRequestDict` | `amazon_bedrock/models/runtimes_runtime_endpoints_request.py` |
| `CreateAgentRuntimeEndpointResponse` | `amazon_bedrock/models/create_agent_runtime_endpoint_response.py` |
| `CreateAgentRuntimeEndpointErrorBody` | `amazon_bedrock/errors/create_agent_runtime_endpoint_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.runtime_endpoints.delete_agent_runtime_endpoint

- **Route**: `DELETE /runtimes/{agentRuntimeId}/runtime-endpoints/{endpointName}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_agent_runtime_endpoint(agent_runtime_id: str, endpoint_name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_runtime_id`, `endpoint_name`
- **Params**: `agent_runtime_id` — path `agentRuntimeId` · `endpoint_name` — path `endpointName` · `client_token` — query `clientToken`
- **Returns (parsed)**: `DeleteAgentRuntimeEndpointResponse`
- **Returns (raw)**: `ApiResult[DeleteAgentRuntimeEndpointResponse, DeleteAgentRuntimeEndpointErrorBody]`
- **Error**: `DeleteAgentRuntimeEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAgentRuntimeEndpointResponse` | `amazon_bedrock/models/delete_agent_runtime_endpoint_response.py` |
| `DeleteAgentRuntimeEndpointErrorBody` | `amazon_bedrock/errors/delete_agent_runtime_endpoint_error.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.runtime_endpoints.get_agent_runtime_endpoint

- **Route**: `GET /runtimes/{agentRuntimeId}/runtime-endpoints/{endpointName}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_agent_runtime_endpoint(agent_runtime_id: str, endpoint_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_runtime_id`, `endpoint_name`
- **Params**: `agent_runtime_id` — path `agentRuntimeId` · `endpoint_name` — path `endpointName`
- **Returns (parsed)**: `GetAgentRuntimeEndpointResponse`
- **Returns (raw)**: `ApiResult[GetAgentRuntimeEndpointResponse, GetAgentRuntimeEndpointErrorBody]`
- **Error**: `GetAgentRuntimeEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAgentRuntimeEndpointResponse` | `amazon_bedrock/models/get_agent_runtime_endpoint_response.py` |
| `GetAgentRuntimeEndpointErrorBody` | `amazon_bedrock/errors/get_agent_runtime_endpoint_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.runtime_endpoints.list_agent_runtime_endpoints

- **Route**: `POST /runtimes/{agentRuntimeId}/runtime-endpoints/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_agent_runtime_endpoints(agent_runtime_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_runtime_id`
- **Params**: `agent_runtime_id` — path `agentRuntimeId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListAgentRuntimeEndpointsResponse`
- **Returns (raw)**: `ApiResult[ListAgentRuntimeEndpointsResponse, ListAgentRuntimeEndpointsErrorBody]`
- **Error**: `ListAgentRuntimeEndpointsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAgentRuntimeEndpointsResponse` | `amazon_bedrock/models/list_agent_runtime_endpoints_response.py` |
| `ListAgentRuntimeEndpointsErrorBody` | `amazon_bedrock/errors/list_agent_runtime_endpoints_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.runtime_endpoints.update_agent_runtime_endpoint

- **Route**: `PUT /runtimes/{agentRuntimeId}/runtime-endpoints/{endpointName}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_agent_runtime_endpoint(agent_runtime_id: str, endpoint_name: str, *, body: RuntimesRuntimeEndpointsRequestUpdateAgentRuntimeEndpoint | RuntimesRuntimeEndpointsRequestUpdateAgentRuntimeEndpointDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_runtime_id`, `endpoint_name`
- **Params**: `agent_runtime_id` — path `agentRuntimeId` · `endpoint_name` — path `endpointName` · `body` — JSON body
- **Returns (parsed)**: `UpdateAgentRuntimeEndpointResponse`
- **Returns (raw)**: `ApiResult[UpdateAgentRuntimeEndpointResponse, UpdateAgentRuntimeEndpointErrorBody]`
- **Error**: `UpdateAgentRuntimeEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RuntimesRuntimeEndpointsRequestUpdateAgentRuntimeEndpoint` | `amazon_bedrock/models/runtimes_runtime_endpoints_request_update_agent_runtime_endpoint.py` |
| `RuntimesRuntimeEndpointsRequestUpdateAgentRuntimeEndpointDict` | `amazon_bedrock/models/runtimes_runtime_endpoints_request_update_agent_runtime_endpoint.py` |
| `UpdateAgentRuntimeEndpointResponse` | `amazon_bedrock/models/update_agent_runtime_endpoint_response.py` |
| `UpdateAgentRuntimeEndpointErrorBody` | `amazon_bedrock/errors/update_agent_runtime_endpoint_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

