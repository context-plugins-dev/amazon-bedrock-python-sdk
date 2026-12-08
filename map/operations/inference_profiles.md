<!-- Generated file — do not edit; regenerated with the SDK. -->

# InferenceProfiles — operations

Accessor: `client.inference_profiles` · Source: `amazon_bedrock/apis/inference_profiles.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.inference_profiles.create_inference_profile

- **Route**: `POST /inference-profiles`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def create_inference_profile(*, body: InferenceProfilesRequest | InferenceProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateInferenceProfileResponse`
- **Returns (raw)**: `ApiResult[CreateInferenceProfileResponse, CreateInferenceProfileErrorBody]`
- **Error**: `CreateInferenceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InferenceProfilesRequest` | `amazon_bedrock/models/inference_profiles_request.py` |
| `InferenceProfilesRequestDict` | `amazon_bedrock/models/inference_profiles_request.py` |
| `CreateInferenceProfileResponse` | `amazon_bedrock/models/create_inference_profile_response.py` |
| `CreateInferenceProfileErrorBody` | `amazon_bedrock/errors/create_inference_profile_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.inference_profiles.delete_inference_profile

- **Route**: `DELETE /inference-profiles/{inferenceProfileIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def delete_inference_profile(inference_profile_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `inference_profile_identifier`
- **Params**: `inference_profile_identifier` — path `inferenceProfileIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteInferenceProfileErrorBody]`
- **Error**: `DeleteInferenceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteInferenceProfileErrorBody` | `amazon_bedrock/errors/delete_inference_profile_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.inference_profiles.get_inference_profile

- **Route**: `GET /inference-profiles/{inferenceProfileIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_inference_profile(inference_profile_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `inference_profile_identifier`
- **Params**: `inference_profile_identifier` — path `inferenceProfileIdentifier`
- **Returns (parsed)**: `GetInferenceProfileResponse`
- **Returns (raw)**: `ApiResult[GetInferenceProfileResponse, GetInferenceProfileErrorBody]`
- **Error**: `GetInferenceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetInferenceProfileResponse` | `amazon_bedrock/models/get_inference_profile_response.py` |
| `GetInferenceProfileErrorBody` | `amazon_bedrock/errors/get_inference_profile_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.inference_profiles.list_inference_profiles

- **Route**: `GET /inference-profiles`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def list_inference_profiles(*, max_results: int | None = None, next_token: str | None = None, type_: TypeListInferenceProfilesOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `type_` — query `type`
- **Returns (parsed)**: `ListInferenceProfilesResponse`
- **Returns (raw)**: `ApiResult[ListInferenceProfilesResponse, ListInferenceProfilesErrorBody]`
- **Error**: `ListInferenceProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TypeListInferenceProfilesOrStr` | `amazon_bedrock/models/enums/type_list_inference_profiles.py` |
| `ListInferenceProfilesResponse` | `amazon_bedrock/models/list_inference_profiles_response.py` |
| `ListInferenceProfilesErrorBody` | `amazon_bedrock/errors/list_inference_profiles_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

