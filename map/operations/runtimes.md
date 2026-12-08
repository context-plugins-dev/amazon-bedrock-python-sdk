<!-- Generated file — do not edit; regenerated with the SDK. -->

# Runtimes — operations

Accessor: `client.runtimes` · Source: `amazon_bedrock/apis/runtimes.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.runtimes.create_agent_runtime

- **Route**: `PUT /runtimes/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_agent_runtime(*, body: RuntimesRequest | RuntimesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateAgentRuntimeResponse`
- **Returns (raw)**: `ApiResult[CreateAgentRuntimeResponse, CreateAgentRuntimeErrorBody]`
- **Error**: `CreateAgentRuntimeErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RuntimesRequest` | `amazon_bedrock/models/runtimes_request.py` |
| `RuntimesRequestDict` | `amazon_bedrock/models/runtimes_request.py` |
| `CreateAgentRuntimeResponse` | `amazon_bedrock/models/create_agent_runtime_response.py` |
| `CreateAgentRuntimeErrorBody` | `amazon_bedrock/errors/create_agent_runtime_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.runtimes.delete_agent_runtime

- **Route**: `DELETE /runtimes/{agentRuntimeId}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_agent_runtime(agent_runtime_id: str, *, version: str | None = None, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_runtime_id`
- **Params**: `agent_runtime_id` — path `agentRuntimeId` · `version` — query · `client_token` — query `clientToken`
- **Returns (parsed)**: `DeleteAgentRuntimeResponse`
- **Returns (raw)**: `ApiResult[DeleteAgentRuntimeResponse, DeleteAgentRuntimeErrorBody]`
- **Error**: `DeleteAgentRuntimeErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAgentRuntimeResponse` | `amazon_bedrock/models/delete_agent_runtime_response.py` |
| `DeleteAgentRuntimeErrorBody` | `amazon_bedrock/errors/delete_agent_runtime_error.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.runtimes.get_agent_runtime

- **Route**: `GET /runtimes/{agentRuntimeId}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_agent_runtime(agent_runtime_id: str, *, version: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_runtime_id`
- **Params**: `agent_runtime_id` — path `agentRuntimeId` · `version` — query
- **Returns (parsed)**: `GetAgentRuntimeResponse`
- **Returns (raw)**: `ApiResult[GetAgentRuntimeResponse, GetAgentRuntimeErrorBody]`
- **Error**: `GetAgentRuntimeErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAgentRuntimeResponse` | `amazon_bedrock/models/get_agent_runtime_response.py` |
| `GetAgentRuntimeErrorBody` | `amazon_bedrock/errors/get_agent_runtime_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.runtimes.list_agent_runtimes

- **Route**: `POST /runtimes/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_agent_runtimes(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListAgentRuntimesResponse`
- **Returns (raw)**: `ApiResult[ListAgentRuntimesResponse, ListAgentRuntimesErrorBody]`
- **Error**: `ListAgentRuntimesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAgentRuntimesResponse` | `amazon_bedrock/models/list_agent_runtimes_response.py` |
| `ListAgentRuntimesErrorBody` | `amazon_bedrock/errors/list_agent_runtimes_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.runtimes.update_agent_runtime

- **Route**: `PUT /runtimes/{agentRuntimeId}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_agent_runtime(agent_runtime_id: str, *, body: RuntimesRequestUpdateAgentRuntime | RuntimesRequestUpdateAgentRuntimeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_runtime_id`
- **Params**: `agent_runtime_id` — path `agentRuntimeId` · `body` — JSON body
- **Returns (parsed)**: `UpdateAgentRuntimeResponse`
- **Returns (raw)**: `ApiResult[UpdateAgentRuntimeResponse, UpdateAgentRuntimeErrorBody]`
- **Error**: `UpdateAgentRuntimeErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RuntimesRequestUpdateAgentRuntime` | `amazon_bedrock/models/runtimes_request_update_agent_runtime.py` |
| `RuntimesRequestUpdateAgentRuntimeDict` | `amazon_bedrock/models/runtimes_request_update_agent_runtime.py` |
| `UpdateAgentRuntimeResponse` | `amazon_bedrock/models/update_agent_runtime_response.py` |
| `UpdateAgentRuntimeErrorBody` | `amazon_bedrock/errors/update_agent_runtime_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

