<!-- Generated file — do not edit; regenerated with the SDK. -->

# EvaluationJobs — operations

Accessor: `client.evaluation_jobs` · Source: `amazon_bedrock/apis/evaluation_jobs.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.evaluation_jobs.batch_delete_evaluation_job

- **Route**: `POST /evaluation-jobs/batch-delete`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def batch_delete_evaluation_job(*, body: EvaluationJobsBatchDeleteRequest | EvaluationJobsBatchDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchDeleteEvaluationJobResponse`
- **Returns (raw)**: `ApiResult[BatchDeleteEvaluationJobResponse, BatchDeleteEvaluationJobErrorBody]`
- **Error**: `BatchDeleteEvaluationJobErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EvaluationJobsBatchDeleteRequest` | `amazon_bedrock/models/evaluation_jobs_batch_delete_request.py` |
| `EvaluationJobsBatchDeleteRequestDict` | `amazon_bedrock/models/evaluation_jobs_batch_delete_request.py` |
| `BatchDeleteEvaluationJobResponse` | `amazon_bedrock/models/batch_delete_evaluation_job_response.py` |
| `BatchDeleteEvaluationJobErrorBody` | `amazon_bedrock/errors/batch_delete_evaluation_job_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.evaluation_jobs.create_evaluation_job

- **Route**: `POST /evaluation-jobs`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def create_evaluation_job(*, body: EvaluationJobsRequest | EvaluationJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateEvaluationJobResponse`
- **Returns (raw)**: `ApiResult[CreateEvaluationJobResponse, CreateEvaluationJobErrorBody]`
- **Error**: `CreateEvaluationJobErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EvaluationJobsRequest` | `amazon_bedrock/models/evaluation_jobs_request.py` |
| `EvaluationJobsRequestDict` | `amazon_bedrock/models/evaluation_jobs_request.py` |
| `CreateEvaluationJobResponse` | `amazon_bedrock/models/create_evaluation_job_response.py` |
| `CreateEvaluationJobErrorBody` | `amazon_bedrock/errors/create_evaluation_job_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.evaluation_jobs.get_evaluation_job

- **Route**: `GET /evaluation-jobs/{jobIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_evaluation_job(job_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_identifier`
- **Params**: `job_identifier` — path `jobIdentifier`
- **Returns (parsed)**: `GetEvaluationJobResponse`
- **Returns (raw)**: `ApiResult[GetEvaluationJobResponse, GetEvaluationJobErrorBody]`
- **Error**: `GetEvaluationJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEvaluationJobResponse` | `amazon_bedrock/models/get_evaluation_job_response.py` |
| `GetEvaluationJobErrorBody` | `amazon_bedrock/errors/get_evaluation_job_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.evaluation_jobs.list_evaluation_jobs

- **Route**: `GET /evaluation-jobs`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def list_evaluation_jobs(*, creation_time_after: RFC3339DateTime | None = None, creation_time_before: RFC3339DateTime | None = None, status_equals: StatusEqualsAmazonBedrockEvaluationJobsApiOrStr | None = None, application_type_equals: ApplicationTypeEqualsOrStr | None = None, name_contains: str | None = None, max_results: int | None = None, next_token: str | None = None, sort_by: SortByOrStr | None = None, sort_order: SortOrderOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `creation_time_after` — query `creationTimeAfter` · `creation_time_before` — query `creationTimeBefore` · `status_equals` — query `statusEquals` · `application_type_equals` — query `applicationTypeEquals` · `name_contains` — query `nameContains` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `sort_by` — query `sortBy` · `sort_order` — query `sortOrder`
- **Returns (parsed)**: `ListEvaluationJobsResponse`
- **Returns (raw)**: `ApiResult[ListEvaluationJobsResponse, ListEvaluationJobsErrorBody]`
- **Error**: `ListEvaluationJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusEqualsAmazonBedrockEvaluationJobsApiOrStr` | `amazon_bedrock/models/enums/status_equals_amazon_bedrock_evaluation_jobs_api.py` |
| `ApplicationTypeEqualsOrStr` | `amazon_bedrock/models/enums/application_type_equals.py` |
| `SortByOrStr` | `amazon_bedrock/models/enums/sort_by.py` |
| `SortOrderOrStr` | `amazon_bedrock/models/enums/sort_order.py` |
| `ListEvaluationJobsResponse` | `amazon_bedrock/models/list_evaluation_jobs_response.py` |
| `ListEvaluationJobsErrorBody` | `amazon_bedrock/errors/list_evaluation_jobs_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

