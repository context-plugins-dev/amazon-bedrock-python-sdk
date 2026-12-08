<!-- Generated file — do not edit; regenerated with the SDK. -->

# AsyncInvoke — operations

Accessor: `client.async_invoke` · Source: `amazon_bedrock/apis/async_invoke.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.async_invoke.get_async_invoke

- **Route**: `GET /async-invoke/{invocationArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_async_invoke_api`
- **Signature**: `def get_async_invoke(invocation_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `invocation_arn`
- **Params**: `invocation_arn` — path `invocationArn`
- **Returns (parsed)**: `GetAsyncInvokeResponse`
- **Returns (raw)**: `ApiResult[GetAsyncInvokeResponse, GetAsyncInvokeErrorBody]`
- **Error**: `GetAsyncInvokeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAsyncInvokeResponse` | `amazon_bedrock/models/get_async_invoke_response.py` |
| `GetAsyncInvokeErrorBody` | `amazon_bedrock/errors/get_async_invoke_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.async_invoke.list_async_invokes

- **Route**: `GET /async-invoke`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_async_invoke_api`
- **Signature**: `def list_async_invokes(*, submit_time_after: RFC3339DateTime | None = None, submit_time_before: RFC3339DateTime | None = None, status_equals: StatusEqualsOrStr | None = None, max_results: int | None = None, next_token: str | None = None, sort_by: SortByAmazonBedrockAsyncInvokeApiOrStr | None = None, sort_order: SortOrderOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `submit_time_after` — query `submitTimeAfter` · `submit_time_before` — query `submitTimeBefore` · `status_equals` — query `statusEquals` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `sort_by` — query `sortBy` · `sort_order` — query `sortOrder`
- **Returns (parsed)**: `ListAsyncInvokesResponse`
- **Returns (raw)**: `ApiResult[ListAsyncInvokesResponse, ListAsyncInvokesErrorBody]`
- **Error**: `ListAsyncInvokesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusEqualsOrStr` | `amazon_bedrock/models/enums/status_equals.py` |
| `SortByAmazonBedrockAsyncInvokeApiOrStr` | `amazon_bedrock/models/enums/sort_by_amazon_bedrock_async_invoke_api.py` |
| `SortOrderOrStr` | `amazon_bedrock/models/enums/sort_order.py` |
| `ListAsyncInvokesResponse` | `amazon_bedrock/models/list_async_invokes_response.py` |
| `ListAsyncInvokesErrorBody` | `amazon_bedrock/errors/list_async_invokes_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.async_invoke.start_async_invoke

- **Route**: `POST /async-invoke`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_async_invoke_api`
- **Signature**: `def start_async_invoke(*, body: AsyncInvokeRequest | AsyncInvokeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartAsyncInvokeResponse`
- **Returns (raw)**: `ApiResult[StartAsyncInvokeResponse, StartAsyncInvokeErrorBody]`
- **Error**: `StartAsyncInvokeErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AsyncInvokeRequest` | `amazon_bedrock/models/async_invoke_request.py` |
| `AsyncInvokeRequestDict` | `amazon_bedrock/models/async_invoke_request.py` |
| `StartAsyncInvokeResponse` | `amazon_bedrock/models/start_async_invoke_response.py` |
| `StartAsyncInvokeErrorBody` | `amazon_bedrock/errors/start_async_invoke_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |
| `ServiceUnavailableException` | `amazon_bedrock/models/service_unavailable_exception.py` |

