<!-- Generated file — do not edit; regenerated with the SDK. -->

# Memories — operations

Accessor: `client.memories` · Source: `amazon_bedrock/apis/memories.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.memories.create_memory

- **Route**: `POST /memories/create`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_memory(*, body: MemoriesCreateRequest | MemoriesCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateMemoryOutput`
- **Returns (raw)**: `ApiResult[CreateMemoryOutput, CreateMemoryErrorBody]`
- **Error**: `CreateMemoryErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `BedrockAgentcoreControlThrottledException` [429] · `BedrockAgentcoreControlServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MemoriesCreateRequest` | `amazon_bedrock/models/memories_create_request.py` |
| `MemoriesCreateRequestDict` | `amazon_bedrock/models/memories_create_request.py` |
| `CreateMemoryOutput` | `amazon_bedrock/models/create_memory_output.py` |
| `CreateMemoryErrorBody` | `amazon_bedrock/errors/create_memory_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `BedrockAgentcoreControlThrottledException` | `amazon_bedrock/models/bedrock_agentcore_control_throttled_exception.py` |
| `BedrockAgentcoreControlServiceException` | `amazon_bedrock/models/bedrock_agentcore_control_service_exception.py` |

### client.memories.delete_agent_memory

- **Route**: `DELETE /agents/{agentId}/agentAliases/{agentAliasId}/memories`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_agent_memory(agent_id: str, agent_alias_id: str, *, memory_id: str | None = None, session_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_alias_id`
- **Params**: `agent_id` — path `agentId` · `agent_alias_id` — path `agentAliasId` · `memory_id` — query `memoryId` · `session_id` — query `sessionId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAgentMemoryErrorBody]`
- **Error**: `DeleteAgentMemoryErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `DependencyFailedException` [424] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `BadGatewayException` [502] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAgentMemoryErrorBody` | `amazon_bedrock/errors/delete_agent_memory_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `DependencyFailedException` | `amazon_bedrock/models/dependency_failed_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |
| `BadGatewayException` | `amazon_bedrock/models/bad_gateway_exception.py` |

### client.memories.get_agent_memory

- **Route**: `GET /agents/{agentId}/agentAliases/{agentAliasId}/memories`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_agent_memory(agent_id: str, agent_alias_id: str, memory_type: MemoryTypeOrStr, memory_id: str, *, next_token: str | None = None, max_items: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_alias_id`, `memory_type`, `memory_id`
- **Params**: `agent_id` — path `agentId` · `agent_alias_id` — path `agentAliasId` · `memory_type` — query `memoryType` · `memory_id` — query `memoryId` · `next_token` — query `nextToken` · `max_items` — query `maxItems`
- **Returns (parsed)**: `GetAgentMemoryResponse`
- **Returns (raw)**: `ApiResult[GetAgentMemoryResponse, GetAgentMemoryErrorBody]`
- **Error**: `GetAgentMemoryErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `DependencyFailedException` [424] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `BadGatewayException` [502] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MemoryTypeOrStr` | `amazon_bedrock/models/enums/memory_type.py` |
| `GetAgentMemoryResponse` | `amazon_bedrock/models/get_agent_memory_response.py` |
| `GetAgentMemoryErrorBody` | `amazon_bedrock/errors/get_agent_memory_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `DependencyFailedException` | `amazon_bedrock/models/dependency_failed_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |
| `BadGatewayException` | `amazon_bedrock/models/bad_gateway_exception.py` |

### client.memories.list_memories

- **Route**: `POST /memories/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_memories(*, body: MemoriesRequest | MemoriesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListMemoriesOutput`
- **Returns (raw)**: `ApiResult[ListMemoriesOutput, ListMemoriesErrorBody]`
- **Error**: `ListMemoriesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `BedrockAgentcoreControlThrottledException` [429] · `BedrockAgentcoreControlServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MemoriesRequest` | `amazon_bedrock/models/memories_request.py` |
| `MemoriesRequestDict` | `amazon_bedrock/models/memories_request.py` |
| `ListMemoriesOutput` | `amazon_bedrock/models/list_memories_output.py` |
| `ListMemoriesErrorBody` | `amazon_bedrock/errors/list_memories_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `BedrockAgentcoreControlThrottledException` | `amazon_bedrock/models/bedrock_agentcore_control_throttled_exception.py` |
| `BedrockAgentcoreControlServiceException` | `amazon_bedrock/models/bedrock_agentcore_control_service_exception.py` |

