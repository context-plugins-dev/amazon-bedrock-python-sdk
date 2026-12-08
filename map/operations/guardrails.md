<!-- Generated file — do not edit; regenerated with the SDK. -->

# Guardrails — operations

Accessor: `client.guardrails` · Source: `amazon_bedrock/apis/guardrails.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.guardrails.create_guardrail

- **Route**: `POST /guardrails`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def create_guardrail(*, body: GuardrailsRequestCreateGuardrail | GuardrailsRequestCreateGuardrailDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateGuardrailResponse`
- **Returns (raw)**: `ApiResult[CreateGuardrailResponse, CreateGuardrailErrorBody]`
- **Error**: `CreateGuardrailErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GuardrailsRequestCreateGuardrail` | `amazon_bedrock/models/guardrails_request_create_guardrail.py` |
| `GuardrailsRequestCreateGuardrailDict` | `amazon_bedrock/models/guardrails_request_create_guardrail.py` |
| `CreateGuardrailResponse` | `amazon_bedrock/models/create_guardrail_response.py` |
| `CreateGuardrailErrorBody` | `amazon_bedrock/errors/create_guardrail_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.guardrails.create_guardrail_version

- **Route**: `POST /guardrails/{guardrailIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def create_guardrail_version(guardrail_identifier: str, *, body: GuardrailsRequest | GuardrailsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `guardrail_identifier`
- **Params**: `guardrail_identifier` — path `guardrailIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateGuardrailVersionResponse`
- **Returns (raw)**: `ApiResult[CreateGuardrailVersionResponse, CreateGuardrailVersionErrorBody]`
- **Error**: `CreateGuardrailVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GuardrailsRequest` | `amazon_bedrock/models/guardrails_request.py` |
| `GuardrailsRequestDict` | `amazon_bedrock/models/guardrails_request.py` |
| `CreateGuardrailVersionResponse` | `amazon_bedrock/models/create_guardrail_version_response.py` |
| `CreateGuardrailVersionErrorBody` | `amazon_bedrock/errors/create_guardrail_version_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.guardrails.delete_guardrail

- **Route**: `DELETE /guardrails/{guardrailIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def delete_guardrail(guardrail_identifier: str, *, guardrail_version: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `guardrail_identifier`
- **Params**: `guardrail_identifier` — path `guardrailIdentifier` · `guardrail_version` — query `guardrailVersion`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteGuardrailErrorBody]`
- **Error**: `DeleteGuardrailErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteGuardrailErrorBody` | `amazon_bedrock/errors/delete_guardrail_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.guardrails.get_guardrail

- **Route**: `GET /guardrails/{guardrailIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_guardrail(guardrail_identifier: str, *, guardrail_version: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `guardrail_identifier`
- **Params**: `guardrail_identifier` — path `guardrailIdentifier` · `guardrail_version` — query `guardrailVersion`
- **Returns (parsed)**: `GetGuardrailResponse`
- **Returns (raw)**: `ApiResult[GetGuardrailResponse, GetGuardrailErrorBody]`
- **Error**: `GetGuardrailErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetGuardrailResponse` | `amazon_bedrock/models/get_guardrail_response.py` |
| `GetGuardrailErrorBody` | `amazon_bedrock/errors/get_guardrail_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.guardrails.list_guardrails

- **Route**: `GET /guardrails`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def list_guardrails(*, guardrail_identifier: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `guardrail_identifier` — query `guardrailIdentifier` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListGuardrailsResponse`
- **Returns (raw)**: `ApiResult[ListGuardrailsResponse, ListGuardrailsErrorBody]`
- **Error**: `ListGuardrailsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListGuardrailsResponse` | `amazon_bedrock/models/list_guardrails_response.py` |
| `ListGuardrailsErrorBody` | `amazon_bedrock/errors/list_guardrails_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.guardrails.update_guardrail

- **Route**: `PUT /guardrails/{guardrailIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def update_guardrail(guardrail_identifier: str, *, body: GuardrailsRequestUpdateGuardrail | GuardrailsRequestUpdateGuardrailDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `guardrail_identifier`
- **Params**: `guardrail_identifier` — path `guardrailIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateGuardrailResponse`
- **Returns (raw)**: `ApiResult[UpdateGuardrailResponse, UpdateGuardrailErrorBody]`
- **Error**: `UpdateGuardrailErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GuardrailsRequestUpdateGuardrail` | `amazon_bedrock/models/guardrails_request_update_guardrail.py` |
| `GuardrailsRequestUpdateGuardrailDict` | `amazon_bedrock/models/guardrails_request_update_guardrail.py` |
| `UpdateGuardrailResponse` | `amazon_bedrock/models/update_guardrail_response.py` |
| `UpdateGuardrailErrorBody` | `amazon_bedrock/errors/update_guardrail_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

