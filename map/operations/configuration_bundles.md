<!-- Generated file — do not edit; regenerated with the SDK. -->

# ConfigurationBundles — operations

Accessor: `client.configuration_bundles` · Source: `amazon_bedrock/apis/configuration_bundles.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.configuration_bundles.create_configuration_bundle

- **Route**: `POST /configuration-bundles/create`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_configuration_bundle(*, body: ConfigurationBundlesCreateRequest | ConfigurationBundlesCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateConfigurationBundleResponse`
- **Returns (raw)**: `ApiResult[CreateConfigurationBundleResponse, CreateConfigurationBundleErrorBody]`
- **Error**: `CreateConfigurationBundleErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConfigurationBundlesCreateRequest` | `amazon_bedrock/models/configuration_bundles_create_request.py` |
| `ConfigurationBundlesCreateRequestDict` | `amazon_bedrock/models/configuration_bundles_create_request.py` |
| `CreateConfigurationBundleResponse` | `amazon_bedrock/models/create_configuration_bundle_response.py` |
| `CreateConfigurationBundleErrorBody` | `amazon_bedrock/errors/create_configuration_bundle_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.configuration_bundles.delete_configuration_bundle

- **Route**: `DELETE /configuration-bundles/{bundleId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_configuration_bundle(bundle_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `bundle_id`
- **Params**: `bundle_id` — path `bundleId`
- **Returns (parsed)**: `DeleteConfigurationBundleResponse`
- **Returns (raw)**: `ApiResult[DeleteConfigurationBundleResponse, DeleteConfigurationBundleErrorBody]`
- **Error**: `DeleteConfigurationBundleErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteConfigurationBundleResponse` | `amazon_bedrock/models/delete_configuration_bundle_response.py` |
| `DeleteConfigurationBundleErrorBody` | `amazon_bedrock/errors/delete_configuration_bundle_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.configuration_bundles.get_configuration_bundle

- **Route**: `GET /configuration-bundles/{bundleId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_configuration_bundle(bundle_id: str, *, branch_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `bundle_id`
- **Params**: `bundle_id` — path `bundleId` · `branch_name` — query `branchName`
- **Returns (parsed)**: `GetConfigurationBundleResponse`
- **Returns (raw)**: `ApiResult[GetConfigurationBundleResponse, GetConfigurationBundleErrorBody]`
- **Error**: `GetConfigurationBundleErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetConfigurationBundleResponse` | `amazon_bedrock/models/get_configuration_bundle_response.py` |
| `GetConfigurationBundleErrorBody` | `amazon_bedrock/errors/get_configuration_bundle_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.configuration_bundles.list_configuration_bundles

- **Route**: `POST /configuration-bundles`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_configuration_bundles(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListConfigurationBundlesResponse`
- **Returns (raw)**: `ApiResult[ListConfigurationBundlesResponse, ListConfigurationBundlesErrorBody]`
- **Error**: `ListConfigurationBundlesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListConfigurationBundlesResponse` | `amazon_bedrock/models/list_configuration_bundles_response.py` |
| `ListConfigurationBundlesErrorBody` | `amazon_bedrock/errors/list_configuration_bundles_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.configuration_bundles.update_configuration_bundle

- **Route**: `PUT /configuration-bundles/{bundleId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_configuration_bundle(bundle_id: str, *, body: ConfigurationBundlesRequest | ConfigurationBundlesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `bundle_id`
- **Params**: `bundle_id` — path `bundleId` · `body` — JSON body
- **Returns (parsed)**: `UpdateConfigurationBundleResponse`
- **Returns (raw)**: `ApiResult[UpdateConfigurationBundleResponse, UpdateConfigurationBundleErrorBody]`
- **Error**: `UpdateConfigurationBundleErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConfigurationBundlesRequest` | `amazon_bedrock/models/configuration_bundles_request.py` |
| `ConfigurationBundlesRequestDict` | `amazon_bedrock/models/configuration_bundles_request.py` |
| `UpdateConfigurationBundleResponse` | `amazon_bedrock/models/update_configuration_bundle_response.py` |
| `UpdateConfigurationBundleErrorBody` | `amazon_bedrock/errors/update_configuration_bundle_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

