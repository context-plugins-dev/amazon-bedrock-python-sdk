<!-- Generated file — do not edit; regenerated with the SDK. -->

# Agentversions — operations

Accessor: `client.agentversions` · Source: `amazon_bedrock/apis/agentversions.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.agentversions.delete_agent_version

- **Route**: `DELETE /agents/{agentId}/agentversions/{agentVersion}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def delete_agent_version(agent_id: str, agent_version: str, *, skip_resource_in_use_check: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_version`
- **Params**: `agent_id` — path `agentId` · `agent_version` — path `agentVersion` · `skip_resource_in_use_check` — query `skipResourceInUseCheck`
- **Returns (parsed)**: `DeleteAgentVersionResponse`
- **Returns (raw)**: `ApiResult[DeleteAgentVersionResponse, DeleteAgentVersionErrorBody]`
- **Error**: `DeleteAgentVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAgentVersionResponse` | `amazon_bedrock/models/delete_agent_version_response.py` |
| `DeleteAgentVersionErrorBody` | `amazon_bedrock/errors/delete_agent_version_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.agentversions.get_agent_version

- **Route**: `GET /agents/{agentId}/agentversions/{agentVersion}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def get_agent_version(agent_id: str, agent_version: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_version`
- **Params**: `agent_id` — path `agentId` · `agent_version` — path `agentVersion`
- **Returns (parsed)**: `GetAgentVersionResponse`
- **Returns (raw)**: `ApiResult[GetAgentVersionResponse, GetAgentVersionErrorBody]`
- **Error**: `GetAgentVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAgentVersionResponse` | `amazon_bedrock/models/get_agent_version_response.py` |
| `GetAgentVersionErrorBody` | `amazon_bedrock/errors/get_agent_version_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.agentversions.list_agent_versions

- **Route**: `POST /agents/{agentId}/agentversions/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def list_agent_versions(agent_id: str, *, body: AgentsAgentversionsRequest | AgentsAgentversionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`
- **Params**: `agent_id` — path `agentId` · `body` — JSON body
- **Returns (parsed)**: `ListAgentVersionsResponse`
- **Returns (raw)**: `ApiResult[ListAgentVersionsResponse, ListAgentVersionsErrorBody]`
- **Error**: `ListAgentVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentsAgentversionsRequest` | `amazon_bedrock/models/agents_agentversions_request.py` |
| `AgentsAgentversionsRequestDict` | `amazon_bedrock/models/agents_agentversions_request.py` |
| `ListAgentVersionsResponse` | `amazon_bedrock/models/list_agent_versions_response.py` |
| `ListAgentVersionsErrorBody` | `amazon_bedrock/errors/list_agent_versions_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

