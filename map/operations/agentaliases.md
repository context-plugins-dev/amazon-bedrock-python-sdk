<!-- Generated file — do not edit; regenerated with the SDK. -->

# Agentaliases — operations

Accessor: `client.agentaliases` · Source: `amazon_bedrock/apis/agentaliases.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.agentaliases.create_agent_alias

- **Route**: `PUT /agents/{agentId}/agentaliases/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def create_agent_alias(agent_id: str, *, body: AgentsAgentaliasesRequest | AgentsAgentaliasesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`
- **Params**: `agent_id` — path `agentId` · `body` — JSON body
- **Returns (parsed)**: `CreateAgentAliasResponse`
- **Returns (raw)**: `ApiResult[CreateAgentAliasResponse, CreateAgentAliasErrorBody]`
- **Error**: `CreateAgentAliasErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentsAgentaliasesRequest` | `amazon_bedrock/models/agents_agentaliases_request.py` |
| `AgentsAgentaliasesRequestDict` | `amazon_bedrock/models/agents_agentaliases_request.py` |
| `CreateAgentAliasResponse` | `amazon_bedrock/models/create_agent_alias_response.py` |
| `CreateAgentAliasErrorBody` | `amazon_bedrock/errors/create_agent_alias_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.agentaliases.delete_agent_alias

- **Route**: `DELETE /agents/{agentId}/agentaliases/{agentAliasId}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def delete_agent_alias(agent_id: str, agent_alias_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_alias_id`
- **Params**: `agent_id` — path `agentId` · `agent_alias_id` — path `agentAliasId`
- **Returns (parsed)**: `DeleteAgentAliasResponse`
- **Returns (raw)**: `ApiResult[DeleteAgentAliasResponse, DeleteAgentAliasErrorBody]`
- **Error**: `DeleteAgentAliasErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAgentAliasResponse` | `amazon_bedrock/models/delete_agent_alias_response.py` |
| `DeleteAgentAliasErrorBody` | `amazon_bedrock/errors/delete_agent_alias_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.agentaliases.get_agent_alias

- **Route**: `GET /agents/{agentId}/agentaliases/{agentAliasId}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def get_agent_alias(agent_id: str, agent_alias_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_alias_id`
- **Params**: `agent_id` — path `agentId` · `agent_alias_id` — path `agentAliasId`
- **Returns (parsed)**: `GetAgentAliasResponse`
- **Returns (raw)**: `ApiResult[GetAgentAliasResponse, GetAgentAliasErrorBody]`
- **Error**: `GetAgentAliasErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAgentAliasResponse` | `amazon_bedrock/models/get_agent_alias_response.py` |
| `GetAgentAliasErrorBody` | `amazon_bedrock/errors/get_agent_alias_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.agentaliases.list_agent_aliases

- **Route**: `POST /agents/{agentId}/agentaliases/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def list_agent_aliases(agent_id: str, *, body: AgentsAgentaliasesRequestListAgentAliases | AgentsAgentaliasesRequestListAgentAliasesDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`
- **Params**: `agent_id` — path `agentId` · `body` — JSON body
- **Returns (parsed)**: `ListAgentAliasesResponse`
- **Returns (raw)**: `ApiResult[ListAgentAliasesResponse, ListAgentAliasesErrorBody]`
- **Error**: `ListAgentAliasesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentsAgentaliasesRequestListAgentAliases` | `amazon_bedrock/models/agents_agentaliases_request_list_agent_aliases.py` |
| `AgentsAgentaliasesRequestListAgentAliasesDict` | `amazon_bedrock/models/agents_agentaliases_request_list_agent_aliases.py` |
| `ListAgentAliasesResponse` | `amazon_bedrock/models/list_agent_aliases_response.py` |
| `ListAgentAliasesErrorBody` | `amazon_bedrock/errors/list_agent_aliases_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.agentaliases.update_agent_alias

- **Route**: `PUT /agents/{agentId}/agentaliases/{agentAliasId}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def update_agent_alias(agent_id: str, agent_alias_id: str, *, body: AgentsAgentaliasesRequestUpdateAgentAlias | AgentsAgentaliasesRequestUpdateAgentAliasDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_alias_id`
- **Params**: `agent_id` — path `agentId` · `agent_alias_id` — path `agentAliasId` · `body` — JSON body
- **Returns (parsed)**: `UpdateAgentAliasResponse`
- **Returns (raw)**: `ApiResult[UpdateAgentAliasResponse, UpdateAgentAliasErrorBody]`
- **Error**: `UpdateAgentAliasErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentsAgentaliasesRequestUpdateAgentAlias` | `amazon_bedrock/models/agents_agentaliases_request_update_agent_alias.py` |
| `AgentsAgentaliasesRequestUpdateAgentAliasDict` | `amazon_bedrock/models/agents_agentaliases_request_update_agent_alias.py` |
| `UpdateAgentAliasResponse` | `amazon_bedrock/models/update_agent_alias_response.py` |
| `UpdateAgentAliasErrorBody` | `amazon_bedrock/errors/update_agent_alias_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

