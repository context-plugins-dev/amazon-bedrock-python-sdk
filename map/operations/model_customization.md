<!-- Generated file — do not edit; regenerated with the SDK. -->

# ModelCustomization — operations

Accessor: `client.model_customization` · Source: `amazon_bedrock/apis/model_customization.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.model_customization.create_custom_model_deployment

- **Route**: `POST /model-customization/custom-model-deployments`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def create_custom_model_deployment(*, body: ModelCustomizationCustomModelDeploymentsRequest | ModelCustomizationCustomModelDeploymentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateCustomModelDeploymentResponse`
- **Returns (raw)**: `ApiResult[CreateCustomModelDeploymentResponse, CreateCustomModelDeploymentErrorBody]`
- **Error**: `CreateCustomModelDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ModelCustomizationCustomModelDeploymentsRequest` | `amazon_bedrock/models/model_customization_custom_model_deployments_request.py` |
| `ModelCustomizationCustomModelDeploymentsRequestDict` | `amazon_bedrock/models/model_customization_custom_model_deployments_request.py` |
| `CreateCustomModelDeploymentResponse` | `amazon_bedrock/models/create_custom_model_deployment_response.py` |
| `CreateCustomModelDeploymentErrorBody` | `amazon_bedrock/errors/create_custom_model_deployment_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.model_customization.create_model_customization_job

- **Route**: `POST /model-customization-jobs`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def create_model_customization_job(*, body: ModelCustomizationJobsRequest | ModelCustomizationJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateModelCustomizationJobResponse`
- **Returns (raw)**: `ApiResult[CreateModelCustomizationJobResponse, CreateModelCustomizationJobErrorBody]`
- **Error**: `CreateModelCustomizationJobErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ModelCustomizationJobsRequest` | `amazon_bedrock/models/model_customization_jobs_request.py` |
| `ModelCustomizationJobsRequestDict` | `amazon_bedrock/models/model_customization_jobs_request.py` |
| `CreateModelCustomizationJobResponse` | `amazon_bedrock/models/create_model_customization_job_response.py` |
| `CreateModelCustomizationJobErrorBody` | `amazon_bedrock/errors/create_model_customization_job_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.model_customization.delete_custom_model_deployment

- **Route**: `DELETE /model-customization/custom-model-deployments/{customModelDeploymentIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def delete_custom_model_deployment(custom_model_deployment_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `custom_model_deployment_identifier`
- **Params**: `custom_model_deployment_identifier` — path `customModelDeploymentIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteCustomModelDeploymentErrorBody]`
- **Error**: `DeleteCustomModelDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCustomModelDeploymentErrorBody` | `amazon_bedrock/errors/delete_custom_model_deployment_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.model_customization.get_custom_model_deployment

- **Route**: `GET /model-customization/custom-model-deployments/{customModelDeploymentIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_custom_model_deployment(custom_model_deployment_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `custom_model_deployment_identifier`
- **Params**: `custom_model_deployment_identifier` — path `customModelDeploymentIdentifier`
- **Returns (parsed)**: `GetCustomModelDeploymentResponse`
- **Returns (raw)**: `ApiResult[GetCustomModelDeploymentResponse, GetCustomModelDeploymentErrorBody]`
- **Error**: `GetCustomModelDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCustomModelDeploymentResponse` | `amazon_bedrock/models/get_custom_model_deployment_response.py` |
| `GetCustomModelDeploymentErrorBody` | `amazon_bedrock/errors/get_custom_model_deployment_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.model_customization.get_model_customization_job

- **Route**: `GET /model-customization-jobs/{jobIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_model_customization_job(job_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_identifier`
- **Params**: `job_identifier` — path `jobIdentifier`
- **Returns (parsed)**: `GetModelCustomizationJobResponse`
- **Returns (raw)**: `ApiResult[GetModelCustomizationJobResponse, GetModelCustomizationJobErrorBody]`
- **Error**: `GetModelCustomizationJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetModelCustomizationJobResponse` | `amazon_bedrock/models/get_model_customization_job_response.py` |
| `GetModelCustomizationJobErrorBody` | `amazon_bedrock/errors/get_model_customization_job_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.model_customization.list_custom_model_deployments

- **Route**: `GET /model-customization/custom-model-deployments`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def list_custom_model_deployments(*, created_before: RFC3339DateTime | None = None, created_after: RFC3339DateTime | None = None, name_contains: str | None = None, max_results: int | None = None, next_token: str | None = None, sort_by: SortByOrStr | None = None, sort_order: SortOrderOrStr | None = None, status_equals: StatusEqualsAmazonBedrockModelCustomizationApiOrStr | None = None, model_arn_equals: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `created_before` — query `createdBefore` · `created_after` — query `createdAfter` · `name_contains` — query `nameContains` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `sort_by` — query `sortBy` · `sort_order` — query `sortOrder` · `status_equals` — query `statusEquals` · `model_arn_equals` — query `modelArnEquals`
- **Returns (parsed)**: `ListCustomModelDeploymentsResponse`
- **Returns (raw)**: `ApiResult[ListCustomModelDeploymentsResponse, ListCustomModelDeploymentsErrorBody]`
- **Error**: `ListCustomModelDeploymentsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortByOrStr` | `amazon_bedrock/models/enums/sort_by.py` |
| `SortOrderOrStr` | `amazon_bedrock/models/enums/sort_order.py` |
| `StatusEqualsAmazonBedrockModelCustomizationApiOrStr` | `amazon_bedrock/models/enums/status_equals_amazon_bedrock_model_customization_api.py` |
| `ListCustomModelDeploymentsResponse` | `amazon_bedrock/models/list_custom_model_deployments_response.py` |
| `ListCustomModelDeploymentsErrorBody` | `amazon_bedrock/errors/list_custom_model_deployments_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.model_customization.list_model_customization_jobs

- **Route**: `GET /model-customization-jobs`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def list_model_customization_jobs(*, creation_time_after: RFC3339DateTime | None = None, creation_time_before: RFC3339DateTime | None = None, status_equals: StatusEqualsListModelCustomizationJobsOrStr | None = None, name_contains: str | None = None, max_results: int | None = None, next_token: str | None = None, sort_by: SortByOrStr | None = None, sort_order: SortOrderOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `creation_time_after` — query `creationTimeAfter` · `creation_time_before` — query `creationTimeBefore` · `status_equals` — query `statusEquals` · `name_contains` — query `nameContains` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `sort_by` — query `sortBy` · `sort_order` — query `sortOrder`
- **Returns (parsed)**: `ListModelCustomizationJobsResponse`
- **Returns (raw)**: `ApiResult[ListModelCustomizationJobsResponse, ListModelCustomizationJobsErrorBody]`
- **Error**: `ListModelCustomizationJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusEqualsListModelCustomizationJobsOrStr` | `amazon_bedrock/models/enums/status_equals_list_model_customization_jobs.py` |
| `SortByOrStr` | `amazon_bedrock/models/enums/sort_by.py` |
| `SortOrderOrStr` | `amazon_bedrock/models/enums/sort_order.py` |
| `ListModelCustomizationJobsResponse` | `amazon_bedrock/models/list_model_customization_jobs_response.py` |
| `ListModelCustomizationJobsErrorBody` | `amazon_bedrock/errors/list_model_customization_jobs_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.model_customization.update_custom_model_deployment

- **Route**: `PATCH /model-customization/custom-model-deployments/{customModelDeploymentIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def update_custom_model_deployment(custom_model_deployment_identifier: str, *, body: ModelCustomizationCustomModelDeploymentsRequestUpdateCustomModelDeployment | ModelCustomizationCustomModelDeploymentsRequestUpdateCustomModelDeploymentDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `custom_model_deployment_identifier`
- **Params**: `custom_model_deployment_identifier` — path `customModelDeploymentIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateCustomModelDeploymentResponse`
- **Returns (raw)**: `ApiResult[UpdateCustomModelDeploymentResponse, UpdateCustomModelDeploymentErrorBody]`
- **Error**: `UpdateCustomModelDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ModelCustomizationCustomModelDeploymentsRequestUpdateCustomModelDeployment` | `amazon_bedrock/models/model_customization_custom_model_deployments_request_update_custom_model_deployment.py` |
| `ModelCustomizationCustomModelDeploymentsRequestUpdateCustomModelDeploymentDict` | `amazon_bedrock/models/model_customization_custom_model_deployments_request_update_custom_model_deployment.py` |
| `UpdateCustomModelDeploymentResponse` | `amazon_bedrock/models/update_custom_model_deployment_response.py` |
| `UpdateCustomModelDeploymentErrorBody` | `amazon_bedrock/errors/update_custom_model_deployment_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

