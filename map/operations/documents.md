<!-- Generated file — do not edit; regenerated with the SDK. -->

# Documents — operations

Accessor: `client.documents` · Source: `amazon_bedrock/apis/documents.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.documents.delete_knowledge_base_documents

- **Route**: `POST /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/documents/deleteDocuments`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def delete_knowledge_base_documents(knowledge_base_id: str, data_source_id: str, *, body: KnowledgebasesDatasourcesDocumentsDeleteDocumentsRequest | KnowledgebasesDatasourcesDocumentsDeleteDocumentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`, `data_source_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId` · `data_source_id` — path `dataSourceId` · `body` — JSON body
- **Returns (parsed)**: `DeleteKnowledgeBaseDocumentsResponse`
- **Returns (raw)**: `ApiResult[DeleteKnowledgeBaseDocumentsResponse, DeleteKnowledgeBaseDocumentsErrorBody]`
- **Error**: `DeleteKnowledgeBaseDocumentsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KnowledgebasesDatasourcesDocumentsDeleteDocumentsRequest` | `amazon_bedrock/models/knowledgebases_datasources_documents_delete_documents_request.py` |
| `KnowledgebasesDatasourcesDocumentsDeleteDocumentsRequestDict` | `amazon_bedrock/models/knowledgebases_datasources_documents_delete_documents_request.py` |
| `DeleteKnowledgeBaseDocumentsResponse` | `amazon_bedrock/models/delete_knowledge_base_documents_response.py` |
| `DeleteKnowledgeBaseDocumentsErrorBody` | `amazon_bedrock/errors/delete_knowledge_base_documents_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.documents.get_knowledge_base_documents

- **Route**: `POST /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/documents/getDocuments`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def get_knowledge_base_documents(knowledge_base_id: str, data_source_id: str, *, body: KnowledgebasesDatasourcesDocumentsGetDocumentsRequest | KnowledgebasesDatasourcesDocumentsGetDocumentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`, `data_source_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId` · `data_source_id` — path `dataSourceId` · `body` — JSON body
- **Returns (parsed)**: `GetKnowledgeBaseDocumentsResponse`
- **Returns (raw)**: `ApiResult[GetKnowledgeBaseDocumentsResponse, GetKnowledgeBaseDocumentsErrorBody]`
- **Error**: `GetKnowledgeBaseDocumentsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KnowledgebasesDatasourcesDocumentsGetDocumentsRequest` | `amazon_bedrock/models/knowledgebases_datasources_documents_get_documents_request.py` |
| `KnowledgebasesDatasourcesDocumentsGetDocumentsRequestDict` | `amazon_bedrock/models/knowledgebases_datasources_documents_get_documents_request.py` |
| `GetKnowledgeBaseDocumentsResponse` | `amazon_bedrock/models/get_knowledge_base_documents_response.py` |
| `GetKnowledgeBaseDocumentsErrorBody` | `amazon_bedrock/errors/get_knowledge_base_documents_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.documents.ingest_knowledge_base_documents

- **Route**: `PUT /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/documents`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def ingest_knowledge_base_documents(knowledge_base_id: str, data_source_id: str, *, body: KnowledgebasesDatasourcesDocumentsRequest | KnowledgebasesDatasourcesDocumentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`, `data_source_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId` · `data_source_id` — path `dataSourceId` · `body` — JSON body
- **Returns (parsed)**: `IngestKnowledgeBaseDocumentsResponse`
- **Returns (raw)**: `ApiResult[IngestKnowledgeBaseDocumentsResponse, IngestKnowledgeBaseDocumentsErrorBody]`
- **Error**: `IngestKnowledgeBaseDocumentsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KnowledgebasesDatasourcesDocumentsRequest` | `amazon_bedrock/models/knowledgebases_datasources_documents_request.py` |
| `KnowledgebasesDatasourcesDocumentsRequestDict` | `amazon_bedrock/models/knowledgebases_datasources_documents_request.py` |
| `IngestKnowledgeBaseDocumentsResponse` | `amazon_bedrock/models/ingest_knowledge_base_documents_response.py` |
| `IngestKnowledgeBaseDocumentsErrorBody` | `amazon_bedrock/errors/ingest_knowledge_base_documents_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.documents.list_knowledge_base_documents

- **Route**: `POST /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/documents`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def list_knowledge_base_documents(knowledge_base_id: str, data_source_id: str, *, body: KnowledgebasesDatasourcesDocumentsRequestListKnowledgeBaseDocuments | KnowledgebasesDatasourcesDocumentsRequestListKnowledgeBaseDocumentsDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`, `data_source_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId` · `data_source_id` — path `dataSourceId` · `body` — JSON body
- **Returns (parsed)**: `ListKnowledgeBaseDocumentsResponse`
- **Returns (raw)**: `ApiResult[ListKnowledgeBaseDocumentsResponse, ListKnowledgeBaseDocumentsErrorBody]`
- **Error**: `ListKnowledgeBaseDocumentsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KnowledgebasesDatasourcesDocumentsRequestListKnowledgeBaseDocuments` | `amazon_bedrock/models/knowledgebases_datasources_documents_request_list_knowledge_base_documents.py` |
| `KnowledgebasesDatasourcesDocumentsRequestListKnowledgeBaseDocumentsDict` | `amazon_bedrock/models/knowledgebases_datasources_documents_request_list_knowledge_base_documents.py` |
| `ListKnowledgeBaseDocumentsResponse` | `amazon_bedrock/models/list_knowledge_base_documents_response.py` |
| `ListKnowledgeBaseDocumentsErrorBody` | `amazon_bedrock/errors/list_knowledge_base_documents_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

