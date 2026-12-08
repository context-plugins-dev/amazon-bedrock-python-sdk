<!-- Generated file — do not edit; regenerated with the SDK. -->

# Ingestionjobs — operations

Accessor: `client.ingestionjobs` · Source: `amazon_bedrock/apis/ingestionjobs.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ingestionjobs.get_ingestion_job

- **Route**: `GET /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/ingestionjobs/{ingestionJobId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def get_ingestion_job(knowledge_base_id: str, data_source_id: str, ingestion_job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`, `data_source_id`, `ingestion_job_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId` · `data_source_id` — path `dataSourceId` · `ingestion_job_id` — path `ingestionJobId`
- **Returns (parsed)**: `GetIngestionJobResponse`
- **Returns (raw)**: `ApiResult[GetIngestionJobResponse, GetIngestionJobErrorBody]`
- **Error**: `GetIngestionJobErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetIngestionJobResponse` | `amazon_bedrock/models/get_ingestion_job_response.py` |
| `GetIngestionJobErrorBody` | `amazon_bedrock/errors/get_ingestion_job_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.ingestionjobs.list_ingestion_jobs

- **Route**: `POST /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/ingestionjobs/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def list_ingestion_jobs(knowledge_base_id: str, data_source_id: str, *, body: KnowledgebasesDatasourcesIngestionjobsRequest | KnowledgebasesDatasourcesIngestionjobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`, `data_source_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId` · `data_source_id` — path `dataSourceId` · `body` — JSON body
- **Returns (parsed)**: `ListIngestionJobsResponse`
- **Returns (raw)**: `ApiResult[ListIngestionJobsResponse, ListIngestionJobsErrorBody]`
- **Error**: `ListIngestionJobsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KnowledgebasesDatasourcesIngestionjobsRequest` | `amazon_bedrock/models/knowledgebases_datasources_ingestionjobs_request.py` |
| `KnowledgebasesDatasourcesIngestionjobsRequestDict` | `amazon_bedrock/models/knowledgebases_datasources_ingestionjobs_request.py` |
| `ListIngestionJobsResponse` | `amazon_bedrock/models/list_ingestion_jobs_response.py` |
| `ListIngestionJobsErrorBody` | `amazon_bedrock/errors/list_ingestion_jobs_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.ingestionjobs.start_ingestion_job

- **Route**: `PUT /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/ingestionjobs/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def start_ingestion_job(knowledge_base_id: str, data_source_id: str, *, body: KnowledgebasesDatasourcesIngestionjobsRequestStartIngestionJob | KnowledgebasesDatasourcesIngestionjobsRequestStartIngestionJobDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`, `data_source_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId` · `data_source_id` — path `dataSourceId` · `body` — JSON body
- **Returns (parsed)**: `StartIngestionJobResponse`
- **Returns (raw)**: `ApiResult[StartIngestionJobResponse, StartIngestionJobErrorBody]`
- **Error**: `StartIngestionJobErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KnowledgebasesDatasourcesIngestionjobsRequestStartIngestionJob` | `amazon_bedrock/models/knowledgebases_datasources_ingestionjobs_request_start_ingestion_job.py` |
| `KnowledgebasesDatasourcesIngestionjobsRequestStartIngestionJobDict` | `amazon_bedrock/models/knowledgebases_datasources_ingestionjobs_request_start_ingestion_job.py` |
| `StartIngestionJobResponse` | `amazon_bedrock/models/start_ingestion_job_response.py` |
| `StartIngestionJobErrorBody` | `amazon_bedrock/errors/start_ingestion_job_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

