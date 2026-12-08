<!-- Generated file — do not edit; regenerated with the SDK. -->

# Registries — operations

Accessor: `client.registries` · Source: `amazon_bedrock/apis/registries.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.registries.create_registry

- **Route**: `POST /registries`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_registry(*, body: RegistriesRequest | RegistriesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateRegistryResponse`
- **Returns (raw)**: `ApiResult[CreateRegistryResponse, CreateRegistryErrorBody]`
- **Error**: `CreateRegistryErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RegistriesRequest` | `amazon_bedrock/models/registries_request.py` |
| `RegistriesRequestDict` | `amazon_bedrock/models/registries_request.py` |
| `CreateRegistryResponse` | `amazon_bedrock/models/create_registry_response.py` |
| `CreateRegistryErrorBody` | `amazon_bedrock/errors/create_registry_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.registries.delete_registry

- **Route**: `DELETE /registries/{registryId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_registry(registry_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `registry_id`
- **Params**: `registry_id` — path `registryId`
- **Returns (parsed)**: `DeleteRegistryResponse`
- **Returns (raw)**: `ApiResult[DeleteRegistryResponse, DeleteRegistryErrorBody]`
- **Error**: `DeleteRegistryErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRegistryResponse` | `amazon_bedrock/models/delete_registry_response.py` |
| `DeleteRegistryErrorBody` | `amazon_bedrock/errors/delete_registry_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.registries.get_registry

- **Route**: `GET /registries/{registryId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_registry(registry_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `registry_id`
- **Params**: `registry_id` — path `registryId`
- **Returns (parsed)**: `GetRegistryResponse`
- **Returns (raw)**: `ApiResult[GetRegistryResponse, GetRegistryErrorBody]`
- **Error**: `GetRegistryErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRegistryResponse` | `amazon_bedrock/models/get_registry_response.py` |
| `GetRegistryErrorBody` | `amazon_bedrock/errors/get_registry_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.registries.list_registries

- **Route**: `GET /registries`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_registries(*, max_results: int | None = None, next_token: str | None = None, status: StatusListRegistriesOrStr | None = None, authorizer_type: AuthorizerTypeListRegistriesOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `status` — query · `authorizer_type` — query `authorizerType`
- **Returns (parsed)**: `ListRegistriesResponse`
- **Returns (raw)**: `ApiResult[ListRegistriesResponse, ListRegistriesErrorBody]`
- **Error**: `ListRegistriesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListRegistriesOrStr` | `amazon_bedrock/models/enums/status_list_registries.py` |
| `AuthorizerTypeListRegistriesOrStr` | `amazon_bedrock/models/enums/authorizer_type_list_registries.py` |
| `ListRegistriesResponse` | `amazon_bedrock/models/list_registries_response.py` |
| `ListRegistriesErrorBody` | `amazon_bedrock/errors/list_registries_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.registries.update_registry

- **Route**: `PATCH /registries/{registryId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_registry(registry_id: str, *, body: RegistriesRequestUpdateRegistry | RegistriesRequestUpdateRegistryDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `registry_id`
- **Params**: `registry_id` — path `registryId` · `body` — JSON body
- **Returns (parsed)**: `UpdateRegistryResponse`
- **Returns (raw)**: `ApiResult[UpdateRegistryResponse, UpdateRegistryErrorBody]`
- **Error**: `UpdateRegistryErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RegistriesRequestUpdateRegistry` | `amazon_bedrock/models/registries_request_update_registry.py` |
| `RegistriesRequestUpdateRegistryDict` | `amazon_bedrock/models/registries_request_update_registry.py` |
| `UpdateRegistryResponse` | `amazon_bedrock/models/update_registry_response.py` |
| `UpdateRegistryErrorBody` | `amazon_bedrock/errors/update_registry_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

