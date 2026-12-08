<!-- Generated file — do not edit; regenerated with the SDK. -->

# ModelCopyJobs — operations

Accessor: `client.model_copy_jobs` · Source: `amazon_bedrock/apis/model_copy_jobs.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.model_copy_jobs.create_model_copy_job

- **Route**: `POST /model-copy-jobs`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def create_model_copy_job(*, body: ModelCopyJobsRequest | ModelCopyJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateModelCopyJobResponse`
- **Returns (raw)**: `ApiResult[CreateModelCopyJobResponse, CreateModelCopyJobErrorBody]`
- **Error**: `CreateModelCopyJobErrorBody` — **Case A (typed)**
- **Error arms**: `TooManyTagsException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ModelCopyJobsRequest` | `amazon_bedrock/models/model_copy_jobs_request.py` |
| `ModelCopyJobsRequestDict` | `amazon_bedrock/models/model_copy_jobs_request.py` |
| `CreateModelCopyJobResponse` | `amazon_bedrock/models/create_model_copy_job_response.py` |
| `CreateModelCopyJobErrorBody` | `amazon_bedrock/errors/create_model_copy_job_error.py` |
| `TooManyTagsException` | `amazon_bedrock/models/too_many_tags_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.model_copy_jobs.get_model_copy_job

- **Route**: `GET /model-copy-jobs/{jobArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_model_copy_job(job_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_arn`
- **Params**: `job_arn` — path `jobArn`
- **Returns (parsed)**: `GetModelCopyJobResponse`
- **Returns (raw)**: `ApiResult[GetModelCopyJobResponse, GetModelCopyJobErrorBody]`
- **Error**: `GetModelCopyJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetModelCopyJobResponse` | `amazon_bedrock/models/get_model_copy_job_response.py` |
| `GetModelCopyJobErrorBody` | `amazon_bedrock/errors/get_model_copy_job_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.model_copy_jobs.list_model_copy_jobs

- **Route**: `GET /model-copy-jobs`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def list_model_copy_jobs(*, creation_time_after: RFC3339DateTime | None = None, creation_time_before: RFC3339DateTime | None = None, status_equals: StatusEqualsOrStr | None = None, source_account_equals: str | None = None, source_model_arn_equals: str | None = None, output_model_name_contains: str | None = None, max_results: int | None = None, next_token: str | None = None, sort_by: SortByOrStr | None = None, sort_order: SortOrderOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `creation_time_after` — query `creationTimeAfter` · `creation_time_before` — query `creationTimeBefore` · `status_equals` — query `statusEquals` · `source_account_equals` — query `sourceAccountEquals` · `source_model_arn_equals` — query `sourceModelArnEquals` · `output_model_name_contains` — query `outputModelNameContains` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `sort_by` — query `sortBy` · `sort_order` — query `sortOrder`
- **Returns (parsed)**: `ListModelCopyJobsResponse`
- **Returns (raw)**: `ApiResult[ListModelCopyJobsResponse, ListModelCopyJobsErrorBody]`
- **Error**: `ListModelCopyJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusEqualsOrStr` | `amazon_bedrock/models/enums/status_equals.py` |
| `SortByOrStr` | `amazon_bedrock/models/enums/sort_by.py` |
| `SortOrderOrStr` | `amazon_bedrock/models/enums/sort_order.py` |
| `ListModelCopyJobsResponse` | `amazon_bedrock/models/list_model_copy_jobs_response.py` |
| `ListModelCopyJobsErrorBody` | `amazon_bedrock/errors/list_model_copy_jobs_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

