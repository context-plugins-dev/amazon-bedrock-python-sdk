<!-- Generated file — do not edit; regenerated with the SDK. -->

# CustomModels — operations

Accessor: `client.custom_models` · Source: `amazon_bedrock/apis/custom_models.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.custom_models.create_custom_model

- **Route**: `POST /custom-models/create-custom-model`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def create_custom_model(*, body: CustomModelsCreateCustomModelRequest | CustomModelsCreateCustomModelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateCustomModelResponse`
- **Returns (raw)**: `ApiResult[CreateCustomModelResponse, CreateCustomModelErrorBody]`
- **Error**: `CreateCustomModelErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomModelsCreateCustomModelRequest` | `amazon_bedrock/models/custom_models_create_custom_model_request.py` |
| `CustomModelsCreateCustomModelRequestDict` | `amazon_bedrock/models/custom_models_create_custom_model_request.py` |
| `CreateCustomModelResponse` | `amazon_bedrock/models/create_custom_model_response.py` |
| `CreateCustomModelErrorBody` | `amazon_bedrock/errors/create_custom_model_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.custom_models.delete_custom_model

- **Route**: `DELETE /custom-models/{modelIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def delete_custom_model(model_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `model_identifier`
- **Params**: `model_identifier` — path `modelIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteCustomModelErrorBody]`
- **Error**: `DeleteCustomModelErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCustomModelErrorBody` | `amazon_bedrock/errors/delete_custom_model_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.custom_models.get_custom_model

- **Route**: `GET /custom-models/{modelIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_custom_model(model_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `model_identifier`
- **Params**: `model_identifier` — path `modelIdentifier`
- **Returns (parsed)**: `GetCustomModelResponse`
- **Returns (raw)**: `ApiResult[GetCustomModelResponse, GetCustomModelErrorBody]`
- **Error**: `GetCustomModelErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCustomModelResponse` | `amazon_bedrock/models/get_custom_model_response.py` |
| `GetCustomModelErrorBody` | `amazon_bedrock/errors/get_custom_model_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.custom_models.list_custom_models

- **Route**: `GET /custom-models`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def list_custom_models(*, creation_time_before: RFC3339DateTime | None = None, creation_time_after: RFC3339DateTime | None = None, name_contains: str | None = None, base_model_arn_equals: str | None = None, foundation_model_arn_equals: str | None = None, max_results: int | None = None, next_token: str | None = None, sort_by: SortByOrStr | None = None, sort_order: SortOrderOrStr | None = None, is_owned: bool | None = None, model_status: ModelStatusListCustomModelsOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `creation_time_before` — query `creationTimeBefore` · `creation_time_after` — query `creationTimeAfter` · `name_contains` — query `nameContains` · `base_model_arn_equals` — query `baseModelArnEquals` · `foundation_model_arn_equals` — query `foundationModelArnEquals` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `sort_by` — query `sortBy` · `sort_order` — query `sortOrder` · `is_owned` — query `isOwned` · `model_status` — query `modelStatus`
- **Returns (parsed)**: `ListCustomModelsResponse`
- **Returns (raw)**: `ApiResult[ListCustomModelsResponse, ListCustomModelsErrorBody]`
- **Error**: `ListCustomModelsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortByOrStr` | `amazon_bedrock/models/enums/sort_by.py` |
| `SortOrderOrStr` | `amazon_bedrock/models/enums/sort_order.py` |
| `ModelStatusListCustomModelsOrStr` | `amazon_bedrock/models/enums/model_status_list_custom_models.py` |
| `ListCustomModelsResponse` | `amazon_bedrock/models/list_custom_models_response.py` |
| `ListCustomModelsErrorBody` | `amazon_bedrock/errors/list_custom_models_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

