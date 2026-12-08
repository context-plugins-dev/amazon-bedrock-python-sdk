<!-- Generated file — do not edit; regenerated with the SDK. -->

# ImportedModels — operations

Accessor: `client.imported_models` · Source: `amazon_bedrock/apis/imported_models.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.imported_models.delete_imported_model

- **Route**: `DELETE /imported-models/{modelIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def delete_imported_model(model_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `model_identifier`
- **Params**: `model_identifier` — path `modelIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteImportedModelErrorBody]`
- **Error**: `DeleteImportedModelErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteImportedModelErrorBody` | `amazon_bedrock/errors/delete_imported_model_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.imported_models.get_imported_model

- **Route**: `GET /imported-models/{modelIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_imported_model(model_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `model_identifier`
- **Params**: `model_identifier` — path `modelIdentifier`
- **Returns (parsed)**: `GetImportedModelResponse`
- **Returns (raw)**: `ApiResult[GetImportedModelResponse, GetImportedModelErrorBody]`
- **Error**: `GetImportedModelErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetImportedModelResponse` | `amazon_bedrock/models/get_imported_model_response.py` |
| `GetImportedModelErrorBody` | `amazon_bedrock/errors/get_imported_model_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.imported_models.list_imported_models

- **Route**: `GET /imported-models`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def list_imported_models(*, creation_time_before: RFC3339DateTime | None = None, creation_time_after: RFC3339DateTime | None = None, name_contains: str | None = None, max_results: int | None = None, next_token: str | None = None, sort_by: SortByOrStr | None = None, sort_order: SortOrderOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `creation_time_before` — query `creationTimeBefore` · `creation_time_after` — query `creationTimeAfter` · `name_contains` — query `nameContains` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `sort_by` — query `sortBy` · `sort_order` — query `sortOrder`
- **Returns (parsed)**: `ListImportedModelsResponse`
- **Returns (raw)**: `ApiResult[ListImportedModelsResponse, ListImportedModelsErrorBody]`
- **Error**: `ListImportedModelsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortByOrStr` | `amazon_bedrock/models/enums/sort_by.py` |
| `SortOrderOrStr` | `amazon_bedrock/models/enums/sort_order.py` |
| `ListImportedModelsResponse` | `amazon_bedrock/models/list_imported_models_response.py` |
| `ListImportedModelsErrorBody` | `amazon_bedrock/errors/list_imported_models_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

