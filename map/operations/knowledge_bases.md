<!-- Generated file — do not edit; regenerated with the SDK. -->

# KnowledgeBases — operations

Accessor: `client.knowledge_bases` · Source: `amazon_bedrock/apis/knowledge_bases.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.knowledge_bases.associate_agent_knowledge_base

- **Route**: `PUT /agents/{agentId}/agentversions/{agentVersion}/knowledgebases/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def associate_agent_knowledge_base(agent_id: str, agent_version: str, *, body: AgentsAgentversionsKnowledgebasesRequest | AgentsAgentversionsKnowledgebasesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_version`
- **Params**: `agent_id` — path `agentId` · `agent_version` — path `agentVersion` · `body` — JSON body
- **Returns (parsed)**: `AssociateAgentKnowledgeBaseResponse`
- **Returns (raw)**: `ApiResult[AssociateAgentKnowledgeBaseResponse, AssociateAgentKnowledgeBaseErrorBody]`
- **Error**: `AssociateAgentKnowledgeBaseErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentsAgentversionsKnowledgebasesRequest` | `amazon_bedrock/models/agents_agentversions_knowledgebases_request.py` |
| `AgentsAgentversionsKnowledgebasesRequestDict` | `amazon_bedrock/models/agents_agentversions_knowledgebases_request.py` |
| `AssociateAgentKnowledgeBaseResponse` | `amazon_bedrock/models/associate_agent_knowledge_base_response.py` |
| `AssociateAgentKnowledgeBaseErrorBody` | `amazon_bedrock/errors/associate_agent_knowledge_base_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.knowledge_bases.create_knowledge_base

- **Route**: `PUT /knowledgebases/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def create_knowledge_base(*, body: KnowledgebasesRequest | KnowledgebasesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateKnowledgeBaseResponse`
- **Returns (raw)**: `ApiResult[CreateKnowledgeBaseResponse, CreateKnowledgeBaseErrorBody]`
- **Error**: `CreateKnowledgeBaseErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KnowledgebasesRequest` | `amazon_bedrock/models/knowledgebases_request.py` |
| `KnowledgebasesRequestDict` | `amazon_bedrock/models/knowledgebases_request.py` |
| `CreateKnowledgeBaseResponse` | `amazon_bedrock/models/create_knowledge_base_response.py` |
| `CreateKnowledgeBaseErrorBody` | `amazon_bedrock/errors/create_knowledge_base_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.knowledge_bases.delete_knowledge_base

- **Route**: `DELETE /knowledgebases/{knowledgeBaseId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def delete_knowledge_base(knowledge_base_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId`
- **Returns (parsed)**: `DeleteKnowledgeBaseResponse`
- **Returns (raw)**: `ApiResult[DeleteKnowledgeBaseResponse, DeleteKnowledgeBaseErrorBody]`
- **Error**: `DeleteKnowledgeBaseErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteKnowledgeBaseResponse` | `amazon_bedrock/models/delete_knowledge_base_response.py` |
| `DeleteKnowledgeBaseErrorBody` | `amazon_bedrock/errors/delete_knowledge_base_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.knowledge_bases.disassociate_agent_knowledge_base

- **Route**: `DELETE /agents/{agentId}/agentversions/{agentVersion}/knowledgebases/{knowledgeBaseId}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def disassociate_agent_knowledge_base(agent_id: str, agent_version: str, knowledge_base_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_version`, `knowledge_base_id`
- **Params**: `agent_id` — path `agentId` · `agent_version` — path `agentVersion` · `knowledge_base_id` — path `knowledgeBaseId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateAgentKnowledgeBaseErrorBody]`
- **Error**: `DisassociateAgentKnowledgeBaseErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateAgentKnowledgeBaseErrorBody` | `amazon_bedrock/errors/disassociate_agent_knowledge_base_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.knowledge_bases.get_agent_knowledge_base

- **Route**: `GET /agents/{agentId}/agentversions/{agentVersion}/knowledgebases/{knowledgeBaseId}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def get_agent_knowledge_base(agent_id: str, agent_version: str, knowledge_base_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_version`, `knowledge_base_id`
- **Params**: `agent_id` — path `agentId` · `agent_version` — path `agentVersion` · `knowledge_base_id` — path `knowledgeBaseId`
- **Returns (parsed)**: `GetAgentKnowledgeBaseResponse`
- **Returns (raw)**: `ApiResult[GetAgentKnowledgeBaseResponse, GetAgentKnowledgeBaseErrorBody]`
- **Error**: `GetAgentKnowledgeBaseErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAgentKnowledgeBaseResponse` | `amazon_bedrock/models/get_agent_knowledge_base_response.py` |
| `GetAgentKnowledgeBaseErrorBody` | `amazon_bedrock/errors/get_agent_knowledge_base_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.knowledge_bases.get_knowledge_base

- **Route**: `GET /knowledgebases/{knowledgeBaseId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def get_knowledge_base(knowledge_base_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId`
- **Returns (parsed)**: `GetKnowledgeBaseResponse`
- **Returns (raw)**: `ApiResult[GetKnowledgeBaseResponse, GetKnowledgeBaseErrorBody]`
- **Error**: `GetKnowledgeBaseErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetKnowledgeBaseResponse` | `amazon_bedrock/models/get_knowledge_base_response.py` |
| `GetKnowledgeBaseErrorBody` | `amazon_bedrock/errors/get_knowledge_base_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.knowledge_bases.list_agent_knowledge_bases

- **Route**: `POST /agents/{agentId}/agentversions/{agentVersion}/knowledgebases/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def list_agent_knowledge_bases(agent_id: str, agent_version: str, *, body: AgentsAgentversionsKnowledgebasesRequestListAgentKnowledgeBases | AgentsAgentversionsKnowledgebasesRequestListAgentKnowledgeBasesDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_version`
- **Params**: `agent_id` — path `agentId` · `agent_version` — path `agentVersion` · `body` — JSON body
- **Returns (parsed)**: `ListAgentKnowledgeBasesResponse`
- **Returns (raw)**: `ApiResult[ListAgentKnowledgeBasesResponse, ListAgentKnowledgeBasesErrorBody]`
- **Error**: `ListAgentKnowledgeBasesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentsAgentversionsKnowledgebasesRequestListAgentKnowledgeBases` | `amazon_bedrock/models/agents_agentversions_knowledgebases_request_list_agent_knowledge_bases.py` |
| `AgentsAgentversionsKnowledgebasesRequestListAgentKnowledgeBasesDict` | `amazon_bedrock/models/agents_agentversions_knowledgebases_request_list_agent_knowledge_bases.py` |
| `ListAgentKnowledgeBasesResponse` | `amazon_bedrock/models/list_agent_knowledge_bases_response.py` |
| `ListAgentKnowledgeBasesErrorBody` | `amazon_bedrock/errors/list_agent_knowledge_bases_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.knowledge_bases.list_knowledge_bases

- **Route**: `POST /knowledgebases/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def list_knowledge_bases(*, body: KnowledgebasesRequestListKnowledgeBases | KnowledgebasesRequestListKnowledgeBasesDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListKnowledgeBasesResponse`
- **Returns (raw)**: `ApiResult[ListKnowledgeBasesResponse, ListKnowledgeBasesErrorBody]`
- **Error**: `ListKnowledgeBasesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KnowledgebasesRequestListKnowledgeBases` | `amazon_bedrock/models/knowledgebases_request_list_knowledge_bases.py` |
| `KnowledgebasesRequestListKnowledgeBasesDict` | `amazon_bedrock/models/knowledgebases_request_list_knowledge_bases.py` |
| `ListKnowledgeBasesResponse` | `amazon_bedrock/models/list_knowledge_bases_response.py` |
| `ListKnowledgeBasesErrorBody` | `amazon_bedrock/errors/list_knowledge_bases_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.knowledge_bases.update_agent_knowledge_base

- **Route**: `PUT /agents/{agentId}/agentversions/{agentVersion}/knowledgebases/{knowledgeBaseId}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def update_agent_knowledge_base(agent_id: str, agent_version: str, knowledge_base_id: str, *, body: AgentsAgentversionsKnowledgebasesKnowledgeBaseIdRequest | AgentsAgentversionsKnowledgebasesKnowledgeBaseIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_version`, `knowledge_base_id`
- **Params**: `agent_id` — path `agentId` · `agent_version` — path `agentVersion` · `knowledge_base_id` — path `knowledgeBaseId` · `body` — JSON body
- **Returns (parsed)**: `UpdateAgentKnowledgeBaseResponse`
- **Returns (raw)**: `ApiResult[UpdateAgentKnowledgeBaseResponse, UpdateAgentKnowledgeBaseErrorBody]`
- **Error**: `UpdateAgentKnowledgeBaseErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentsAgentversionsKnowledgebasesKnowledgeBaseIdRequest` | `amazon_bedrock/models/agents_agentversions_knowledgebases_knowledge_base_id_request.py` |
| `AgentsAgentversionsKnowledgebasesKnowledgeBaseIdRequestDict` | `amazon_bedrock/models/agents_agentversions_knowledgebases_knowledge_base_id_request.py` |
| `UpdateAgentKnowledgeBaseResponse` | `amazon_bedrock/models/update_agent_knowledge_base_response.py` |
| `UpdateAgentKnowledgeBaseErrorBody` | `amazon_bedrock/errors/update_agent_knowledge_base_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.knowledge_bases.update_knowledge_base

- **Route**: `PUT /knowledgebases/{knowledgeBaseId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def update_knowledge_base(knowledge_base_id: str, *, body: KnowledgebasesRequestUpdateKnowledgeBase | KnowledgebasesRequestUpdateKnowledgeBaseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId` · `body` — JSON body
- **Returns (parsed)**: `UpdateKnowledgeBaseResponse`
- **Returns (raw)**: `ApiResult[UpdateKnowledgeBaseResponse, UpdateKnowledgeBaseErrorBody]`
- **Error**: `UpdateKnowledgeBaseErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KnowledgebasesRequestUpdateKnowledgeBase` | `amazon_bedrock/models/knowledgebases_request_update_knowledge_base.py` |
| `KnowledgebasesRequestUpdateKnowledgeBaseDict` | `amazon_bedrock/models/knowledgebases_request_update_knowledge_base.py` |
| `UpdateKnowledgeBaseResponse` | `amazon_bedrock/models/update_knowledge_base_response.py` |
| `UpdateKnowledgeBaseErrorBody` | `amazon_bedrock/errors/update_knowledge_base_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

