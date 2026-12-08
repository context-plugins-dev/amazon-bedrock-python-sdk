<!-- Generated file — do not edit; regenerated with the SDK. -->

# BrowserProfiles — operations

Accessor: `client.browser_profiles` · Source: `amazon_bedrock/apis/browser_profiles.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.browser_profiles.create_browser_profile

- **Route**: `PUT /browser-profiles`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_browser_profile(*, body: BrowserProfilesRequest | BrowserProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateBrowserProfileResponse`
- **Returns (raw)**: `ApiResult[CreateBrowserProfileResponse, CreateBrowserProfileErrorBody]`
- **Error**: `CreateBrowserProfileErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BrowserProfilesRequest` | `amazon_bedrock/models/browser_profiles_request.py` |
| `BrowserProfilesRequestDict` | `amazon_bedrock/models/browser_profiles_request.py` |
| `CreateBrowserProfileResponse` | `amazon_bedrock/models/create_browser_profile_response.py` |
| `CreateBrowserProfileErrorBody` | `amazon_bedrock/errors/create_browser_profile_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.browser_profiles.delete_browser_profile

- **Route**: `DELETE /browser-profiles/{profileId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_browser_profile(profile_id: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_id`
- **Params**: `profile_id` — path `profileId` · `client_token` — query `clientToken`
- **Returns (parsed)**: `DeleteBrowserProfileResponse`
- **Returns (raw)**: `ApiResult[DeleteBrowserProfileResponse, DeleteBrowserProfileErrorBody]`
- **Error**: `DeleteBrowserProfileErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteBrowserProfileResponse` | `amazon_bedrock/models/delete_browser_profile_response.py` |
| `DeleteBrowserProfileErrorBody` | `amazon_bedrock/errors/delete_browser_profile_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.browser_profiles.get_browser_profile

- **Route**: `GET /browser-profiles/{profileId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_browser_profile(profile_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_id`
- **Params**: `profile_id` — path `profileId`
- **Returns (parsed)**: `GetBrowserProfileResponse`
- **Returns (raw)**: `ApiResult[GetBrowserProfileResponse, GetBrowserProfileErrorBody]`
- **Error**: `GetBrowserProfileErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetBrowserProfileResponse` | `amazon_bedrock/models/get_browser_profile_response.py` |
| `GetBrowserProfileErrorBody` | `amazon_bedrock/errors/get_browser_profile_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.browser_profiles.list_browser_profiles

- **Route**: `POST /browser-profiles`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_browser_profiles(*, max_results: int | None = None, next_token: str | None = None, body: BrowserProfilesRequestListBrowserProfiles | BrowserProfilesRequestListBrowserProfilesDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `body` — JSON body
- **Returns (parsed)**: `ListBrowserProfilesResponse`
- **Returns (raw)**: `ApiResult[ListBrowserProfilesResponse, ListBrowserProfilesErrorBody]`
- **Error**: `ListBrowserProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BrowserProfilesRequestListBrowserProfiles` | `amazon_bedrock/models/browser_profiles_request_list_browser_profiles.py` |
| `BrowserProfilesRequestListBrowserProfilesDict` | `amazon_bedrock/models/browser_profiles_request_list_browser_profiles.py` |
| `ListBrowserProfilesResponse` | `amazon_bedrock/models/list_browser_profiles_response.py` |
| `ListBrowserProfilesErrorBody` | `amazon_bedrock/errors/list_browser_profiles_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

