<!-- Generated file — do not edit; regenerated with the SDK. -->

# Agents — operations

Accessor: `client.agents` · Source: `amazon_bedrock/apis/agents.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.agents.create_agent

- **Route**: `PUT /agents/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def create_agent(*, body: AgentsRequest | AgentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateAgentResponse`
- **Returns (raw)**: `ApiResult[CreateAgentResponse, CreateAgentErrorBody]`
- **Error**: `CreateAgentErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentsRequest` | `amazon_bedrock/models/agents_request.py` |
| `AgentsRequestDict` | `amazon_bedrock/models/agents_request.py` |
| `CreateAgentResponse` | `amazon_bedrock/models/create_agent_response.py` |
| `CreateAgentErrorBody` | `amazon_bedrock/errors/create_agent_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.agents.delete_agent

- **Route**: `DELETE /agents/{agentId}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def delete_agent(agent_id: str, *, skip_resource_in_use_check: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`
- **Params**: `agent_id` — path `agentId` · `skip_resource_in_use_check` — query `skipResourceInUseCheck`
- **Returns (parsed)**: `DeleteAgentResponse`
- **Returns (raw)**: `ApiResult[DeleteAgentResponse, DeleteAgentErrorBody]`
- **Error**: `DeleteAgentErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAgentResponse` | `amazon_bedrock/models/delete_agent_response.py` |
| `DeleteAgentErrorBody` | `amazon_bedrock/errors/delete_agent_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.agents.get_agent

- **Route**: `GET /agents/{agentId}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def get_agent(agent_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`
- **Params**: `agent_id` — path `agentId`
- **Returns (parsed)**: `GetAgentResponse`
- **Returns (raw)**: `ApiResult[GetAgentResponse, GetAgentErrorBody]`
- **Error**: `GetAgentErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAgentResponse` | `amazon_bedrock/models/get_agent_response.py` |
| `GetAgentErrorBody` | `amazon_bedrock/errors/get_agent_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.agents.invoke_inline_agent

- **Route**: `POST /agents/{sessionId}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def invoke_inline_agent(session_id: str, *, body: AgentsRequestInvokeInlineAgent | AgentsRequestInvokeInlineAgentDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `session_id`
- **Params**: `session_id` — path `sessionId` · `body` — JSON body
- **Returns (parsed)**: `InvokeInlineAgentResponse`
- **Returns (raw)**: `ApiResult[InvokeInlineAgentResponse, InvokeInlineAgentErrorBody]`
- **Error**: `InvokeInlineAgentErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `DependencyFailedException` [424] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `BadGatewayException` [502] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentsRequestInvokeInlineAgent` | `amazon_bedrock/models/agents_request_invoke_inline_agent.py` |
| `AgentsRequestInvokeInlineAgentDict` | `amazon_bedrock/models/agents_request_invoke_inline_agent.py` |
| `InvokeInlineAgentResponse` | `amazon_bedrock/models/invoke_inline_agent_response.py` |
| `InvokeInlineAgentErrorBody` | `amazon_bedrock/errors/invoke_inline_agent_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `DependencyFailedException` | `amazon_bedrock/models/dependency_failed_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |
| `BadGatewayException` | `amazon_bedrock/models/bad_gateway_exception.py` |

### client.agents.list_agents

- **Route**: `POST /agents/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def list_agents(*, body: AgentsRequestListAgents | AgentsRequestListAgentsDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListAgentsResponse`
- **Returns (raw)**: `ApiResult[ListAgentsResponse, ListAgentsErrorBody]`
- **Error**: `ListAgentsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentsRequestListAgents` | `amazon_bedrock/models/agents_request_list_agents.py` |
| `AgentsRequestListAgentsDict` | `amazon_bedrock/models/agents_request_list_agents.py` |
| `ListAgentsResponse` | `amazon_bedrock/models/list_agents_response.py` |
| `ListAgentsErrorBody` | `amazon_bedrock/errors/list_agents_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.agents.prepare_agent

- **Route**: `POST /agents/{agentId}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def prepare_agent(agent_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`
- **Params**: `agent_id` — path `agentId`
- **Returns (parsed)**: `PrepareAgentResponse`
- **Returns (raw)**: `ApiResult[PrepareAgentResponse, PrepareAgentErrorBody]`
- **Error**: `PrepareAgentErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PrepareAgentResponse` | `amazon_bedrock/models/prepare_agent_response.py` |
| `PrepareAgentErrorBody` | `amazon_bedrock/errors/prepare_agent_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.agents.update_agent

- **Route**: `PUT /agents/{agentId}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def update_agent(agent_id: str, *, body: AgentsRequestUpdateAgent | AgentsRequestUpdateAgentDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`
- **Params**: `agent_id` — path `agentId` · `body` — JSON body
- **Returns (parsed)**: `UpdateAgentResponse`
- **Returns (raw)**: `ApiResult[UpdateAgentResponse, UpdateAgentErrorBody]`
- **Error**: `UpdateAgentErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentsRequestUpdateAgent` | `amazon_bedrock/models/agents_request_update_agent.py` |
| `AgentsRequestUpdateAgentDict` | `amazon_bedrock/models/agents_request_update_agent.py` |
| `UpdateAgentResponse` | `amazon_bedrock/models/update_agent_response.py` |
| `UpdateAgentErrorBody` | `amazon_bedrock/errors/update_agent_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

