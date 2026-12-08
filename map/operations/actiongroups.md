<!-- Generated file — do not edit; regenerated with the SDK. -->

# Actiongroups — operations

Accessor: `client.actiongroups` · Source: `amazon_bedrock/apis/actiongroups.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.actiongroups.create_agent_action_group

- **Route**: `PUT /agents/{agentId}/agentversions/{agentVersion}/actiongroups/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def create_agent_action_group(agent_id: str, agent_version: str, *, body: AgentsAgentversionsActiongroupsRequest | AgentsAgentversionsActiongroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_version`
- **Params**: `agent_id` — path `agentId` · `agent_version` — path `agentVersion` · `body` — JSON body
- **Returns (parsed)**: `CreateAgentActionGroupResponse`
- **Returns (raw)**: `ApiResult[CreateAgentActionGroupResponse, CreateAgentActionGroupErrorBody]`
- **Error**: `CreateAgentActionGroupErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentsAgentversionsActiongroupsRequest` | `amazon_bedrock/models/agents_agentversions_actiongroups_request.py` |
| `AgentsAgentversionsActiongroupsRequestDict` | `amazon_bedrock/models/agents_agentversions_actiongroups_request.py` |
| `CreateAgentActionGroupResponse` | `amazon_bedrock/models/create_agent_action_group_response.py` |
| `CreateAgentActionGroupErrorBody` | `amazon_bedrock/errors/create_agent_action_group_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.actiongroups.delete_agent_action_group

- **Route**: `DELETE /agents/{agentId}/agentversions/{agentVersion}/actiongroups/{actionGroupId}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def delete_agent_action_group(agent_id: str, agent_version: str, action_group_id: str, *, skip_resource_in_use_check: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_version`, `action_group_id`
- **Params**: `agent_id` — path `agentId` · `agent_version` — path `agentVersion` · `action_group_id` — path `actionGroupId` · `skip_resource_in_use_check` — query `skipResourceInUseCheck`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAgentActionGroupErrorBody]`
- **Error**: `DeleteAgentActionGroupErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAgentActionGroupErrorBody` | `amazon_bedrock/errors/delete_agent_action_group_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.actiongroups.get_agent_action_group

- **Route**: `GET /agents/{agentId}/agentversions/{agentVersion}/actiongroups/{actionGroupId}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def get_agent_action_group(agent_id: str, agent_version: str, action_group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_version`, `action_group_id`
- **Params**: `agent_id` — path `agentId` · `agent_version` — path `agentVersion` · `action_group_id` — path `actionGroupId`
- **Returns (parsed)**: `GetAgentActionGroupResponse`
- **Returns (raw)**: `ApiResult[GetAgentActionGroupResponse, GetAgentActionGroupErrorBody]`
- **Error**: `GetAgentActionGroupErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAgentActionGroupResponse` | `amazon_bedrock/models/get_agent_action_group_response.py` |
| `GetAgentActionGroupErrorBody` | `amazon_bedrock/errors/get_agent_action_group_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.actiongroups.list_agent_action_groups

- **Route**: `POST /agents/{agentId}/agentversions/{agentVersion}/actiongroups/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def list_agent_action_groups(agent_id: str, agent_version: str, *, body: AgentsAgentversionsActiongroupsRequestListAgentActionGroups | AgentsAgentversionsActiongroupsRequestListAgentActionGroupsDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_version`
- **Params**: `agent_id` — path `agentId` · `agent_version` — path `agentVersion` · `body` — JSON body
- **Returns (parsed)**: `ListAgentActionGroupsResponse`
- **Returns (raw)**: `ApiResult[ListAgentActionGroupsResponse, ListAgentActionGroupsErrorBody]`
- **Error**: `ListAgentActionGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentsAgentversionsActiongroupsRequestListAgentActionGroups` | `amazon_bedrock/models/agents_agentversions_actiongroups_request_list_agent_action_groups.py` |
| `AgentsAgentversionsActiongroupsRequestListAgentActionGroupsDict` | `amazon_bedrock/models/agents_agentversions_actiongroups_request_list_agent_action_groups.py` |
| `ListAgentActionGroupsResponse` | `amazon_bedrock/models/list_agent_action_groups_response.py` |
| `ListAgentActionGroupsErrorBody` | `amazon_bedrock/errors/list_agent_action_groups_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.actiongroups.update_agent_action_group

- **Route**: `PUT /agents/{agentId}/agentversions/{agentVersion}/actiongroups/{actionGroupId}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def update_agent_action_group(agent_id: str, agent_version: str, action_group_id: str, *, body: AgentsAgentversionsActiongroupsActionGroupIdRequest | AgentsAgentversionsActiongroupsActionGroupIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_version`, `action_group_id`
- **Params**: `agent_id` — path `agentId` · `agent_version` — path `agentVersion` · `action_group_id` — path `actionGroupId` · `body` — JSON body
- **Returns (parsed)**: `UpdateAgentActionGroupResponse`
- **Returns (raw)**: `ApiResult[UpdateAgentActionGroupResponse, UpdateAgentActionGroupErrorBody]`
- **Error**: `UpdateAgentActionGroupErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentsAgentversionsActiongroupsActionGroupIdRequest` | `amazon_bedrock/models/agents_agentversions_actiongroups_action_group_id_request.py` |
| `AgentsAgentversionsActiongroupsActionGroupIdRequestDict` | `amazon_bedrock/models/agents_agentversions_actiongroups_action_group_id_request.py` |
| `UpdateAgentActionGroupResponse` | `amazon_bedrock/models/update_agent_action_group_response.py` |
| `UpdateAgentActionGroupErrorBody` | `amazon_bedrock/errors/update_agent_action_group_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

