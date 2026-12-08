<!-- Generated file — do not edit; regenerated with the SDK. -->

# Agentcollaborators — operations

Accessor: `client.agentcollaborators` · Source: `amazon_bedrock/apis/agentcollaborators.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.agentcollaborators.associate_agent_collaborator

- **Route**: `PUT /agents/{agentId}/agentversions/{agentVersion}/agentcollaborators/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def associate_agent_collaborator(agent_id: str, agent_version: str, *, body: AgentsAgentversionsAgentcollaboratorsRequest | AgentsAgentversionsAgentcollaboratorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_version`
- **Params**: `agent_id` — path `agentId` · `agent_version` — path `agentVersion` · `body` — JSON body
- **Returns (parsed)**: `AssociateAgentCollaboratorResponse`
- **Returns (raw)**: `ApiResult[AssociateAgentCollaboratorResponse, AssociateAgentCollaboratorErrorBody]`
- **Error**: `AssociateAgentCollaboratorErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentsAgentversionsAgentcollaboratorsRequest` | `amazon_bedrock/models/agents_agentversions_agentcollaborators_request.py` |
| `AgentsAgentversionsAgentcollaboratorsRequestDict` | `amazon_bedrock/models/agents_agentversions_agentcollaborators_request.py` |
| `AssociateAgentCollaboratorResponse` | `amazon_bedrock/models/associate_agent_collaborator_response.py` |
| `AssociateAgentCollaboratorErrorBody` | `amazon_bedrock/errors/associate_agent_collaborator_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.agentcollaborators.disassociate_agent_collaborator

- **Route**: `DELETE /agents/{agentId}/agentversions/{agentVersion}/agentcollaborators/{collaboratorId}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def disassociate_agent_collaborator(agent_id: str, agent_version: str, collaborator_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_version`, `collaborator_id`
- **Params**: `agent_id` — path `agentId` · `agent_version` — path `agentVersion` · `collaborator_id` — path `collaboratorId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateAgentCollaboratorErrorBody]`
- **Error**: `DisassociateAgentCollaboratorErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateAgentCollaboratorErrorBody` | `amazon_bedrock/errors/disassociate_agent_collaborator_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.agentcollaborators.get_agent_collaborator

- **Route**: `GET /agents/{agentId}/agentversions/{agentVersion}/agentcollaborators/{collaboratorId}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def get_agent_collaborator(agent_id: str, agent_version: str, collaborator_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_version`, `collaborator_id`
- **Params**: `agent_id` — path `agentId` · `agent_version` — path `agentVersion` · `collaborator_id` — path `collaboratorId`
- **Returns (parsed)**: `GetAgentCollaboratorResponse`
- **Returns (raw)**: `ApiResult[GetAgentCollaboratorResponse, GetAgentCollaboratorErrorBody]`
- **Error**: `GetAgentCollaboratorErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAgentCollaboratorResponse` | `amazon_bedrock/models/get_agent_collaborator_response.py` |
| `GetAgentCollaboratorErrorBody` | `amazon_bedrock/errors/get_agent_collaborator_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.agentcollaborators.list_agent_collaborators

- **Route**: `POST /agents/{agentId}/agentversions/{agentVersion}/agentcollaborators/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def list_agent_collaborators(agent_id: str, agent_version: str, *, body: AgentsAgentversionsAgentcollaboratorsRequestListAgentCollaborators | AgentsAgentversionsAgentcollaboratorsRequestListAgentCollaboratorsDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_version`
- **Params**: `agent_id` — path `agentId` · `agent_version` — path `agentVersion` · `body` — JSON body
- **Returns (parsed)**: `ListAgentCollaboratorsResponse`
- **Returns (raw)**: `ApiResult[ListAgentCollaboratorsResponse, ListAgentCollaboratorsErrorBody]`
- **Error**: `ListAgentCollaboratorsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentsAgentversionsAgentcollaboratorsRequestListAgentCollaborators` | `amazon_bedrock/models/agents_agentversions_agentcollaborators_request_list_agent_collaborators.py` |
| `AgentsAgentversionsAgentcollaboratorsRequestListAgentCollaboratorsDict` | `amazon_bedrock/models/agents_agentversions_agentcollaborators_request_list_agent_collaborators.py` |
| `ListAgentCollaboratorsResponse` | `amazon_bedrock/models/list_agent_collaborators_response.py` |
| `ListAgentCollaboratorsErrorBody` | `amazon_bedrock/errors/list_agent_collaborators_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.agentcollaborators.update_agent_collaborator

- **Route**: `PUT /agents/{agentId}/agentversions/{agentVersion}/agentcollaborators/{collaboratorId}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def update_agent_collaborator(agent_id: str, agent_version: str, collaborator_id: str, *, body: AgentsAgentversionsAgentcollaboratorsCollaboratorIdRequest | AgentsAgentversionsAgentcollaboratorsCollaboratorIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_version`, `collaborator_id`
- **Params**: `agent_id` — path `agentId` · `agent_version` — path `agentVersion` · `collaborator_id` — path `collaboratorId` · `body` — JSON body
- **Returns (parsed)**: `UpdateAgentCollaboratorResponse`
- **Returns (raw)**: `ApiResult[UpdateAgentCollaboratorResponse, UpdateAgentCollaboratorErrorBody]`
- **Error**: `UpdateAgentCollaboratorErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentsAgentversionsAgentcollaboratorsCollaboratorIdRequest` | `amazon_bedrock/models/agents_agentversions_agentcollaborators_collaborator_id_request.py` |
| `AgentsAgentversionsAgentcollaboratorsCollaboratorIdRequestDict` | `amazon_bedrock/models/agents_agentversions_agentcollaborators_collaborator_id_request.py` |
| `UpdateAgentCollaboratorResponse` | `amazon_bedrock/models/update_agent_collaborator_response.py` |
| `UpdateAgentCollaboratorErrorBody` | `amazon_bedrock/errors/update_agent_collaborator_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

