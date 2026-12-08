<!-- Generated file — do not edit; regenerated with the SDK. -->

# FoundationModels — operations

Accessor: `client.foundation_models` · Source: `amazon_bedrock/apis/foundation_models.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.foundation_models.get_foundation_model

- **Route**: `GET /foundation-models/{modelIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_foundation_model(model_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `model_identifier`
- **Params**: `model_identifier` — path `modelIdentifier`
- **Returns (parsed)**: `GetFoundationModelResponse`
- **Returns (raw)**: `ApiResult[GetFoundationModelResponse, GetFoundationModelErrorBody]`
- **Error**: `GetFoundationModelErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetFoundationModelResponse` | `amazon_bedrock/models/get_foundation_model_response.py` |
| `GetFoundationModelErrorBody` | `amazon_bedrock/errors/get_foundation_model_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.foundation_models.list_foundation_models

- **Route**: `GET /foundation-models`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def list_foundation_models(*, by_provider: str | None = None, by_customization_type: ByCustomizationTypeOrStr | None = None, by_output_modality: ByOutputModalityOrStr | None = None, by_inference_type: ByInferenceTypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `by_provider` — query `byProvider` · `by_customization_type` — query `byCustomizationType` · `by_output_modality` — query `byOutputModality` · `by_inference_type` — query `byInferenceType`
- **Returns (parsed)**: `ListFoundationModelsResponse`
- **Returns (raw)**: `ApiResult[ListFoundationModelsResponse, ListFoundationModelsErrorBody]`
- **Error**: `ListFoundationModelsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ByCustomizationTypeOrStr` | `amazon_bedrock/models/enums/by_customization_type.py` |
| `ByOutputModalityOrStr` | `amazon_bedrock/models/enums/by_output_modality.py` |
| `ByInferenceTypeOrStr` | `amazon_bedrock/models/enums/by_inference_type.py` |
| `ListFoundationModelsResponse` | `amazon_bedrock/models/list_foundation_models_response.py` |
| `ListFoundationModelsErrorBody` | `amazon_bedrock/errors/list_foundation_models_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

