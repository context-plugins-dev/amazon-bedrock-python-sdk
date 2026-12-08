<!-- Generated file — do not edit; regenerated with the SDK. -->

# AbTests — operations

Accessor: `client.ab_tests` · Source: `amazon_bedrock/apis/ab_tests.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ab_tests.create_ab_test

- **Route**: `POST /ab-tests`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_ab_test(*, body: AbTestsRequest | AbTestsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateAbTestResponse`
- **Returns (raw)**: `ApiResult[CreateAbTestResponse, CreateAbTestErrorBody]`
- **Error**: `CreateAbTestErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AbTestsRequest` | `amazon_bedrock/models/ab_tests_request.py` |
| `AbTestsRequestDict` | `amazon_bedrock/models/ab_tests_request.py` |
| `CreateAbTestResponse` | `amazon_bedrock/models/create_ab_test_response.py` |
| `CreateAbTestErrorBody` | `amazon_bedrock/errors/create_ab_test_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.ab_tests.delete_ab_test

- **Route**: `DELETE /ab-tests/{abTestId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_ab_test(ab_test_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ab_test_id`
- **Params**: `ab_test_id` — path `abTestId`
- **Returns (parsed)**: `DeleteAbTestResponse`
- **Returns (raw)**: `ApiResult[DeleteAbTestResponse, DeleteAbTestErrorBody]`
- **Error**: `DeleteAbTestErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAbTestResponse` | `amazon_bedrock/models/delete_ab_test_response.py` |
| `DeleteAbTestErrorBody` | `amazon_bedrock/errors/delete_ab_test_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.ab_tests.get_ab_test

- **Route**: `GET /ab-tests/{abTestId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ab_test(ab_test_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ab_test_id`
- **Params**: `ab_test_id` — path `abTestId`
- **Returns (parsed)**: `GetAbTestResponse`
- **Returns (raw)**: `ApiResult[GetAbTestResponse, GetAbTestErrorBody]`
- **Error**: `GetAbTestErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAbTestResponse` | `amazon_bedrock/models/get_ab_test_response.py` |
| `GetAbTestErrorBody` | `amazon_bedrock/errors/get_ab_test_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.ab_tests.list_ab_tests

- **Route**: `GET /ab-tests`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_ab_tests(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListAbTestsResponse`
- **Returns (raw)**: `ApiResult[ListAbTestsResponse, ListAbTestsErrorBody]`
- **Error**: `ListAbTestsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAbTestsResponse` | `amazon_bedrock/models/list_ab_tests_response.py` |
| `ListAbTestsErrorBody` | `amazon_bedrock/errors/list_ab_tests_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.ab_tests.update_ab_test

- **Route**: `PUT /ab-tests/{abTestId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_ab_test(ab_test_id: str, *, body: AbTestsRequestUpdateAbTest | AbTestsRequestUpdateAbTestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ab_test_id`
- **Params**: `ab_test_id` — path `abTestId` · `body` — JSON body
- **Returns (parsed)**: `UpdateAbTestResponse`
- **Returns (raw)**: `ApiResult[UpdateAbTestResponse, UpdateAbTestErrorBody]`
- **Error**: `UpdateAbTestErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AbTestsRequestUpdateAbTest` | `amazon_bedrock/models/ab_tests_request_update_ab_test.py` |
| `AbTestsRequestUpdateAbTestDict` | `amazon_bedrock/models/ab_tests_request_update_ab_test.py` |
| `UpdateAbTestResponse` | `amazon_bedrock/models/update_ab_test_response.py` |
| `UpdateAbTestErrorBody` | `amazon_bedrock/errors/update_ab_test_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

