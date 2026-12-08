<!-- Generated file — do not edit; regenerated with the SDK. -->

# ModelImportJobs — operations

Accessor: `client.model_import_jobs` · Source: `amazon_bedrock/apis/model_import_jobs.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.model_import_jobs.create_model_import_job

- **Route**: `POST /model-import-jobs`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def create_model_import_job(*, body: ModelImportJobsRequest | ModelImportJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateModelImportJobResponse`
- **Returns (raw)**: `ApiResult[CreateModelImportJobResponse, CreateModelImportJobErrorBody]`
- **Error**: `CreateModelImportJobErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ModelImportJobsRequest` | `amazon_bedrock/models/model_import_jobs_request.py` |
| `ModelImportJobsRequestDict` | `amazon_bedrock/models/model_import_jobs_request.py` |
| `CreateModelImportJobResponse` | `amazon_bedrock/models/create_model_import_job_response.py` |
| `CreateModelImportJobErrorBody` | `amazon_bedrock/errors/create_model_import_job_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.model_import_jobs.get_model_import_job

- **Route**: `GET /model-import-jobs/{jobIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_model_import_job(job_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_identifier`
- **Params**: `job_identifier` — path `jobIdentifier`
- **Returns (parsed)**: `GetModelImportJobResponse`
- **Returns (raw)**: `ApiResult[GetModelImportJobResponse, GetModelImportJobErrorBody]`
- **Error**: `GetModelImportJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetModelImportJobResponse` | `amazon_bedrock/models/get_model_import_job_response.py` |
| `GetModelImportJobErrorBody` | `amazon_bedrock/errors/get_model_import_job_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.model_import_jobs.list_model_import_jobs

- **Route**: `GET /model-import-jobs`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def list_model_import_jobs(*, creation_time_after: RFC3339DateTime | None = None, creation_time_before: RFC3339DateTime | None = None, status_equals: StatusEqualsOrStr | None = None, name_contains: str | None = None, max_results: int | None = None, next_token: str | None = None, sort_by: SortByOrStr | None = None, sort_order: SortOrderOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `creation_time_after` — query `creationTimeAfter` · `creation_time_before` — query `creationTimeBefore` · `status_equals` — query `statusEquals` · `name_contains` — query `nameContains` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `sort_by` — query `sortBy` · `sort_order` — query `sortOrder`
- **Returns (parsed)**: `ListModelImportJobsResponse`
- **Returns (raw)**: `ApiResult[ListModelImportJobsResponse, ListModelImportJobsErrorBody]`
- **Error**: `ListModelImportJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusEqualsOrStr` | `amazon_bedrock/models/enums/status_equals.py` |
| `SortByOrStr` | `amazon_bedrock/models/enums/sort_by.py` |
| `SortOrderOrStr` | `amazon_bedrock/models/enums/sort_order.py` |
| `ListModelImportJobsResponse` | `amazon_bedrock/models/list_model_import_jobs_response.py` |
| `ListModelImportJobsErrorBody` | `amazon_bedrock/errors/list_model_import_jobs_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

