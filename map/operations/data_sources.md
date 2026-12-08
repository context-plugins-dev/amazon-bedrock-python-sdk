<!-- Generated file — do not edit; regenerated with the SDK. -->

# DataSources — operations

Accessor: `client.data_sources` · Source: `amazon_bedrock/apis/data_sources.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.data_sources.create_data_source

- **Route**: `PUT /knowledgebases/{knowledgeBaseId}/datasources/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def create_data_source(knowledge_base_id: str, *, body: KnowledgebasesDatasourcesRequest | KnowledgebasesDatasourcesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId` · `body` — JSON body
- **Returns (parsed)**: `CreateDataSourceResponse`
- **Returns (raw)**: `ApiResult[CreateDataSourceResponse, CreateDataSourceErrorBody]`
- **Error**: `CreateDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KnowledgebasesDatasourcesRequest` | `amazon_bedrock/models/knowledgebases_datasources_request.py` |
| `KnowledgebasesDatasourcesRequestDict` | `amazon_bedrock/models/knowledgebases_datasources_request.py` |
| `CreateDataSourceResponse` | `amazon_bedrock/models/create_data_source_response.py` |
| `CreateDataSourceErrorBody` | `amazon_bedrock/errors/create_data_source_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.data_sources.delete_data_source

- **Route**: `DELETE /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def delete_data_source(knowledge_base_id: str, data_source_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`, `data_source_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId` · `data_source_id` — path `dataSourceId`
- **Returns (parsed)**: `DeleteDataSourceResponse`
- **Returns (raw)**: `ApiResult[DeleteDataSourceResponse, DeleteDataSourceErrorBody]`
- **Error**: `DeleteDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDataSourceResponse` | `amazon_bedrock/models/delete_data_source_response.py` |
| `DeleteDataSourceErrorBody` | `amazon_bedrock/errors/delete_data_source_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.data_sources.get_data_source

- **Route**: `GET /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def get_data_source(knowledge_base_id: str, data_source_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`, `data_source_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId` · `data_source_id` — path `dataSourceId`
- **Returns (parsed)**: `GetDataSourceResponse`
- **Returns (raw)**: `ApiResult[GetDataSourceResponse, GetDataSourceErrorBody]`
- **Error**: `GetDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDataSourceResponse` | `amazon_bedrock/models/get_data_source_response.py` |
| `GetDataSourceErrorBody` | `amazon_bedrock/errors/get_data_source_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.data_sources.list_data_sources

- **Route**: `POST /knowledgebases/{knowledgeBaseId}/datasources/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def list_data_sources(knowledge_base_id: str, *, body: KnowledgebasesDatasourcesRequestListDataSources | KnowledgebasesDatasourcesRequestListDataSourcesDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId` · `body` — JSON body
- **Returns (parsed)**: `ListDataSourcesResponse`
- **Returns (raw)**: `ApiResult[ListDataSourcesResponse, ListDataSourcesErrorBody]`
- **Error**: `ListDataSourcesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KnowledgebasesDatasourcesRequestListDataSources` | `amazon_bedrock/models/knowledgebases_datasources_request_list_data_sources.py` |
| `KnowledgebasesDatasourcesRequestListDataSourcesDict` | `amazon_bedrock/models/knowledgebases_datasources_request_list_data_sources.py` |
| `ListDataSourcesResponse` | `amazon_bedrock/models/list_data_sources_response.py` |
| `ListDataSourcesErrorBody` | `amazon_bedrock/errors/list_data_sources_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.data_sources.update_data_source

- **Route**: `PUT /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def update_data_source(knowledge_base_id: str, data_source_id: str, *, body: KnowledgebasesDatasourcesRequestUpdateDataSource | KnowledgebasesDatasourcesRequestUpdateDataSourceDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`, `data_source_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId` · `data_source_id` — path `dataSourceId` · `body` — JSON body
- **Returns (parsed)**: `UpdateDataSourceResponse`
- **Returns (raw)**: `ApiResult[UpdateDataSourceResponse, UpdateDataSourceErrorBody]`
- **Error**: `UpdateDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KnowledgebasesDatasourcesRequestUpdateDataSource` | `amazon_bedrock/models/knowledgebases_datasources_request_update_data_source.py` |
| `KnowledgebasesDatasourcesRequestUpdateDataSourceDict` | `amazon_bedrock/models/knowledgebases_datasources_request_update_data_source.py` |
| `UpdateDataSourceResponse` | `amazon_bedrock/models/update_data_source_response.py` |
| `UpdateDataSourceErrorBody` | `amazon_bedrock/errors/update_data_source_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

