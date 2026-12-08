<!-- Generated file — do not edit; regenerated with the SDK. -->

# CapacityProviders — operations

Accessor: `client.capacity_providers` · Source: `amazon_bedrock/apis/capacity_providers.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.capacity_providers.create_capacity_provider

- **Route**: `PUT /capacity-providers`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_capacity_provider(*, body: CapacityProvidersRequest | CapacityProvidersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateCapacityProviderOutput`
- **Returns (raw)**: `ApiResult[CreateCapacityProviderOutput, CreateCapacityProviderErrorBody]`
- **Error**: `CreateCapacityProviderErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CapacityProvidersRequest` | `amazon_bedrock/models/capacity_providers_request.py` |
| `CapacityProvidersRequestDict` | `amazon_bedrock/models/capacity_providers_request.py` |
| `CreateCapacityProviderOutput` | `amazon_bedrock/models/create_capacity_provider_output.py` |
| `CreateCapacityProviderErrorBody` | `amazon_bedrock/errors/create_capacity_provider_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.capacity_providers.delete_capacity_provider

- **Route**: `DELETE /capacity-providers/{capacityProviderId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_capacity_provider(capacity_provider_id: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `capacity_provider_id`
- **Params**: `capacity_provider_id` — path `capacityProviderId` · `client_token` — query `clientToken`
- **Returns (parsed)**: `DeleteCapacityProviderOutput`
- **Returns (raw)**: `ApiResult[DeleteCapacityProviderOutput, DeleteCapacityProviderErrorBody]`
- **Error**: `DeleteCapacityProviderErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCapacityProviderOutput` | `amazon_bedrock/models/delete_capacity_provider_output.py` |
| `DeleteCapacityProviderErrorBody` | `amazon_bedrock/errors/delete_capacity_provider_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.capacity_providers.get_capacity_provider

- **Route**: `GET /capacity-providers/{capacityProviderId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_capacity_provider(capacity_provider_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `capacity_provider_id`
- **Params**: `capacity_provider_id` — path `capacityProviderId`
- **Returns (parsed)**: `GetCapacityProviderOutput`
- **Returns (raw)**: `ApiResult[GetCapacityProviderOutput, GetCapacityProviderErrorBody]`
- **Error**: `GetCapacityProviderErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCapacityProviderOutput` | `amazon_bedrock/models/get_capacity_provider_output.py` |
| `GetCapacityProviderErrorBody` | `amazon_bedrock/errors/get_capacity_provider_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.capacity_providers.list_capacity_providers

- **Route**: `POST /capacity-providers`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_capacity_providers(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListCapacityProvidersOutput`
- **Returns (raw)**: `ApiResult[ListCapacityProvidersOutput, ListCapacityProvidersErrorBody]`
- **Error**: `ListCapacityProvidersErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCapacityProvidersOutput` | `amazon_bedrock/models/list_capacity_providers_output.py` |
| `ListCapacityProvidersErrorBody` | `amazon_bedrock/errors/list_capacity_providers_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.capacity_providers.update_capacity_provider

- **Route**: `PUT /capacity-providers/{capacityProviderId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_capacity_provider(capacity_provider_id: str, *, body: CapacityProvidersRequestUpdateCapacityProvider | CapacityProvidersRequestUpdateCapacityProviderDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `capacity_provider_id`
- **Params**: `capacity_provider_id` — path `capacityProviderId` · `body` — JSON body
- **Returns (parsed)**: `UpdateCapacityProviderOutput`
- **Returns (raw)**: `ApiResult[UpdateCapacityProviderOutput, UpdateCapacityProviderErrorBody]`
- **Error**: `UpdateCapacityProviderErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CapacityProvidersRequestUpdateCapacityProvider` | `amazon_bedrock/models/capacity_providers_request_update_capacity_provider.py` |
| `CapacityProvidersRequestUpdateCapacityProviderDict` | `amazon_bedrock/models/capacity_providers_request_update_capacity_provider.py` |
| `UpdateCapacityProviderOutput` | `amazon_bedrock/models/update_capacity_provider_output.py` |
| `UpdateCapacityProviderErrorBody` | `amazon_bedrock/errors/update_capacity_provider_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

