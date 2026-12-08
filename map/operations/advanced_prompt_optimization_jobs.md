<!-- Generated file — do not edit; regenerated with the SDK. -->

# AdvancedPromptOptimizationJobs — operations

Accessor: `client.advanced_prompt_optimization_jobs` · Source: `amazon_bedrock/apis/advanced_prompt_optimization_jobs.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.advanced_prompt_optimization_jobs.batch_delete_advanced_prompt_optimization_job

- **Route**: `POST /advanced-prompt-optimization-job/batch-delete`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def batch_delete_advanced_prompt_optimization_job(*, body: AdvancedPromptOptimizationJobBatchDeleteRequest | AdvancedPromptOptimizationJobBatchDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchDeleteAdvancedPromptOptimizationJobResponse`
- **Returns (raw)**: `ApiResult[BatchDeleteAdvancedPromptOptimizationJobResponse, BatchDeleteAdvancedPromptOptimizationJobErrorBody]`
- **Error**: `BatchDeleteAdvancedPromptOptimizationJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AdvancedPromptOptimizationJobBatchDeleteRequest` | `amazon_bedrock/models/advanced_prompt_optimization_job_batch_delete_request.py` |
| `AdvancedPromptOptimizationJobBatchDeleteRequestDict` | `amazon_bedrock/models/advanced_prompt_optimization_job_batch_delete_request.py` |
| `BatchDeleteAdvancedPromptOptimizationJobResponse` | `amazon_bedrock/models/batch_delete_advanced_prompt_optimization_job_response.py` |
| `BatchDeleteAdvancedPromptOptimizationJobErrorBody` | `amazon_bedrock/errors/batch_delete_advanced_prompt_optimization_job_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.advanced_prompt_optimization_jobs.create_advanced_prompt_optimization_job

- **Route**: `POST /advanced-prompt-optimization-jobs`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def create_advanced_prompt_optimization_job(*, body: AdvancedPromptOptimizationJobsRequest | AdvancedPromptOptimizationJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateAdvancedPromptOptimizationJobResponse`
- **Returns (raw)**: `ApiResult[CreateAdvancedPromptOptimizationJobResponse, CreateAdvancedPromptOptimizationJobErrorBody]`
- **Error**: `CreateAdvancedPromptOptimizationJobErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AdvancedPromptOptimizationJobsRequest` | `amazon_bedrock/models/advanced_prompt_optimization_jobs_request.py` |
| `AdvancedPromptOptimizationJobsRequestDict` | `amazon_bedrock/models/advanced_prompt_optimization_jobs_request.py` |
| `CreateAdvancedPromptOptimizationJobResponse` | `amazon_bedrock/models/create_advanced_prompt_optimization_job_response.py` |
| `CreateAdvancedPromptOptimizationJobErrorBody` | `amazon_bedrock/errors/create_advanced_prompt_optimization_job_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.advanced_prompt_optimization_jobs.get_advanced_prompt_optimization_job

- **Route**: `GET /advanced-prompt-optimization-jobs/{jobIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_advanced_prompt_optimization_job(job_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_identifier`
- **Params**: `job_identifier` — path `jobIdentifier`
- **Returns (parsed)**: `GetAdvancedPromptOptimizationJobResponse`
- **Returns (raw)**: `ApiResult[GetAdvancedPromptOptimizationJobResponse, GetAdvancedPromptOptimizationJobErrorBody]`
- **Error**: `GetAdvancedPromptOptimizationJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAdvancedPromptOptimizationJobResponse` | `amazon_bedrock/models/get_advanced_prompt_optimization_job_response.py` |
| `GetAdvancedPromptOptimizationJobErrorBody` | `amazon_bedrock/errors/get_advanced_prompt_optimization_job_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.advanced_prompt_optimization_jobs.list_advanced_prompt_optimization_jobs

- **Route**: `GET /advanced-prompt-optimization-jobs`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def list_advanced_prompt_optimization_jobs(*, max_results: int | None = None, next_token: str | None = None, sort_by: SortByOrStr | None = None, sort_order: SortOrderOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `sort_by` — query `sortBy` · `sort_order` — query `sortOrder`
- **Returns (parsed)**: `ListAdvancedPromptOptimizationJobsResponse`
- **Returns (raw)**: `ApiResult[ListAdvancedPromptOptimizationJobsResponse, ListAdvancedPromptOptimizationJobsErrorBody]`
- **Error**: `ListAdvancedPromptOptimizationJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortByOrStr` | `amazon_bedrock/models/enums/sort_by.py` |
| `SortOrderOrStr` | `amazon_bedrock/models/enums/sort_order.py` |
| `ListAdvancedPromptOptimizationJobsResponse` | `amazon_bedrock/models/list_advanced_prompt_optimization_jobs_response.py` |
| `ListAdvancedPromptOptimizationJobsErrorBody` | `amazon_bedrock/errors/list_advanced_prompt_optimization_jobs_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

