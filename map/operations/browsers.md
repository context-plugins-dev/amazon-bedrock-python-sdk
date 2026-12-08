<!-- Generated file — do not edit; regenerated with the SDK. -->

# Browsers — operations

Accessor: `client.browsers` · Source: `amazon_bedrock/apis/browsers.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.browsers.create_browser

- **Route**: `PUT /browsers`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_browser(*, body: BrowsersRequest | BrowsersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateBrowserResponse`
- **Returns (raw)**: `ApiResult[CreateBrowserResponse, CreateBrowserErrorBody]`
- **Error**: `CreateBrowserErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BrowsersRequest` | `amazon_bedrock/models/browsers_request.py` |
| `BrowsersRequestDict` | `amazon_bedrock/models/browsers_request.py` |
| `CreateBrowserResponse` | `amazon_bedrock/models/create_browser_response.py` |
| `CreateBrowserErrorBody` | `amazon_bedrock/errors/create_browser_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.browsers.delete_browser

- **Route**: `DELETE /browsers/{browserId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_browser(browser_id: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `browser_id`
- **Params**: `browser_id` — path `browserId` · `client_token` — query `clientToken`
- **Returns (parsed)**: `DeleteBrowserResponse`
- **Returns (raw)**: `ApiResult[DeleteBrowserResponse, DeleteBrowserErrorBody]`
- **Error**: `DeleteBrowserErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteBrowserResponse` | `amazon_bedrock/models/delete_browser_response.py` |
| `DeleteBrowserErrorBody` | `amazon_bedrock/errors/delete_browser_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.browsers.get_browser

- **Route**: `GET /browsers/{browserId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_browser(browser_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `browser_id`
- **Params**: `browser_id` — path `browserId`
- **Returns (parsed)**: `GetBrowserResponse`
- **Returns (raw)**: `ApiResult[GetBrowserResponse, GetBrowserErrorBody]`
- **Error**: `GetBrowserErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetBrowserResponse` | `amazon_bedrock/models/get_browser_response.py` |
| `GetBrowserErrorBody` | `amazon_bedrock/errors/get_browser_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.browsers.list_browsers

- **Route**: `POST /browsers`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_browsers(*, max_results: int | None = None, next_token: str | None = None, type_: TypeListBrowsersOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `type_` — query `type`
- **Returns (parsed)**: `ListBrowsersResponse`
- **Returns (raw)**: `ApiResult[ListBrowsersResponse, ListBrowsersErrorBody]`
- **Error**: `ListBrowsersErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TypeListBrowsersOrStr` | `amazon_bedrock/models/enums/type_list_browsers.py` |
| `ListBrowsersResponse` | `amazon_bedrock/models/list_browsers_response.py` |
| `ListBrowsersErrorBody` | `amazon_bedrock/errors/list_browsers_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

