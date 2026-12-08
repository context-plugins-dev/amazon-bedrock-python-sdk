<!-- Generated file — do not edit; regenerated with the SDK. -->

# LibraryIngestionJobs — operations

Accessor: `client.library_ingestion_jobs` · Source: `amazon_bedrock/apis/library_ingestion_jobs.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.library_ingestion_jobs.get_data_automation_library_ingestion_job

- **Route**: `POST /data-automation-libraries/{libraryArn}/library-ingestion-jobs/{jobArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def get_data_automation_library_ingestion_job(library_arn: str, job_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `library_arn`, `job_arn`
- **Params**: `library_arn` — path `libraryArn` · `job_arn` — path `jobArn`
- **Returns (parsed)**: `GetDataAutomationLibraryIngestionJobResponse`
- **Returns (raw)**: `ApiResult[GetDataAutomationLibraryIngestionJobResponse, GetDataAutomationLibraryIngestionJobErrorBody]`
- **Error**: `GetDataAutomationLibraryIngestionJobErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDataAutomationLibraryIngestionJobResponse` | `amazon_bedrock/models/get_data_automation_library_ingestion_job_response.py` |
| `GetDataAutomationLibraryIngestionJobErrorBody` | `amazon_bedrock/errors/get_data_automation_library_ingestion_job_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.library_ingestion_jobs.invoke_data_automation_library_ingestion_job

- **Route**: `PUT /data-automation-libraries/{libraryArn}/library-ingestion-jobs/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def invoke_data_automation_library_ingestion_job(library_arn: str, *, body: DataAutomationLibrariesLibraryIngestionJobsRequest | DataAutomationLibrariesLibraryIngestionJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `library_arn`
- **Params**: `library_arn` — path `libraryArn` · `body` — JSON body
- **Returns (parsed)**: `InvokeDataAutomationLibraryIngestionJobResponse`
- **Returns (raw)**: `ApiResult[InvokeDataAutomationLibraryIngestionJobResponse, InvokeDataAutomationLibraryIngestionJobErrorBody]`
- **Error**: `InvokeDataAutomationLibraryIngestionJobErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataAutomationLibrariesLibraryIngestionJobsRequest` | `amazon_bedrock/models/data_automation_libraries_library_ingestion_jobs_request.py` |
| `DataAutomationLibrariesLibraryIngestionJobsRequestDict` | `amazon_bedrock/models/data_automation_libraries_library_ingestion_jobs_request.py` |
| `InvokeDataAutomationLibraryIngestionJobResponse` | `amazon_bedrock/models/invoke_data_automation_library_ingestion_job_response.py` |
| `InvokeDataAutomationLibraryIngestionJobErrorBody` | `amazon_bedrock/errors/invoke_data_automation_library_ingestion_job_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.library_ingestion_jobs.list_data_automation_library_ingestion_jobs

- **Route**: `POST /data-automation-libraries/{libraryArn}/library-ingestion-jobs/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def list_data_automation_library_ingestion_jobs(library_arn: str, *, body: DataAutomationLibrariesLibraryIngestionJobsRequestListDataAutomationLibraryIngestionJobs | DataAutomationLibrariesLibraryIngestionJobsRequestListDataAutomationLibraryIngestionJobsDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `library_arn`
- **Params**: `library_arn` — path `libraryArn` · `body` — JSON body
- **Returns (parsed)**: `ListDataAutomationLibraryIngestionJobsResponse`
- **Returns (raw)**: `ApiResult[ListDataAutomationLibraryIngestionJobsResponse, ListDataAutomationLibraryIngestionJobsErrorBody]`
- **Error**: `ListDataAutomationLibraryIngestionJobsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataAutomationLibrariesLibraryIngestionJobsRequestListDataAutomationLibraryIngestionJobs` | `amazon_bedrock/models/data_automation_libraries_library_ingestion_jobs_request_list_data_automation_library_ingestion_jobs.py` |
| `DataAutomationLibrariesLibraryIngestionJobsRequestListDataAutomationLibraryIngestionJobsDict` | `amazon_bedrock/models/data_automation_libraries_library_ingestion_jobs_request_list_data_automation_library_ingestion_jobs.py` |
| `ListDataAutomationLibraryIngestionJobsResponse` | `amazon_bedrock/models/list_data_automation_library_ingestion_jobs_response.py` |
| `ListDataAutomationLibraryIngestionJobsErrorBody` | `amazon_bedrock/errors/list_data_automation_library_ingestion_jobs_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

