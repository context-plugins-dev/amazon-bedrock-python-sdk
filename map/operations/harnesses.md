<!-- Generated file — do not edit; regenerated with the SDK. -->

# Harnesses — operations

Accessor: `client.harnesses` · Source: `amazon_bedrock/apis/harnesses.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.harnesses.create_harness

- **Route**: `POST /harnesses`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_harness(*, body: HarnessesRequest | HarnessesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateHarnessResponse`
- **Returns (raw)**: `ApiResult[CreateHarnessResponse, CreateHarnessErrorBody]`
- **Error**: `CreateHarnessErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `HarnessesRequest` | `amazon_bedrock/models/harnesses_request.py` |
| `HarnessesRequestDict` | `amazon_bedrock/models/harnesses_request.py` |
| `CreateHarnessResponse` | `amazon_bedrock/models/create_harness_response.py` |
| `CreateHarnessErrorBody` | `amazon_bedrock/errors/create_harness_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.harnesses.delete_harness

- **Route**: `DELETE /harnesses/{harnessId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_harness(harness_id: str, *, client_token: str | None = None, delete_managed_memory: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `harness_id`
- **Params**: `harness_id` — path `harnessId` · `client_token` — query `clientToken` · `delete_managed_memory` — query `deleteManagedMemory`
- **Returns (parsed)**: `DeleteHarnessResponse`
- **Returns (raw)**: `ApiResult[DeleteHarnessResponse, DeleteHarnessErrorBody]`
- **Error**: `DeleteHarnessErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteHarnessResponse` | `amazon_bedrock/models/delete_harness_response.py` |
| `DeleteHarnessErrorBody` | `amazon_bedrock/errors/delete_harness_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.harnesses.get_harness

- **Route**: `GET /harnesses/{harnessId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_harness(harness_id: str, *, harness_version: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `harness_id`
- **Params**: `harness_id` — path `harnessId` · `harness_version` — query `harnessVersion`
- **Returns (parsed)**: `GetHarnessResponse`
- **Returns (raw)**: `ApiResult[GetHarnessResponse, GetHarnessErrorBody]`
- **Error**: `GetHarnessErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetHarnessResponse` | `amazon_bedrock/models/get_harness_response.py` |
| `GetHarnessErrorBody` | `amazon_bedrock/errors/get_harness_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.harnesses.invoke_harness

- **Route**: `POST /harnesses/invoke`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def invoke_harness(harness_arn: str, x_amzn_bedrock_agent_core_runtime_session_id: str, *, qualifier: str | None = None, x_amzn_bedrock_agent_core_runtime_user_id: str | None = None, traceparent: str | None = None, tracestate: str | None = None, x_amzn_trace_id: str | None = None, baggage: str | None = None, body: HarnessesInvokeRequest | HarnessesInvokeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `harness_arn`, `x_amzn_bedrock_agent_core_runtime_session_id`
- **Params**: `harness_arn` — query `harnessArn` · `qualifier` — query · `x_amzn_bedrock_agent_core_runtime_session_id` — header `X-Amzn-Bedrock-AgentCore-Runtime-Session-Id` · `x_amzn_bedrock_agent_core_runtime_user_id` — header `X-Amzn-Bedrock-AgentCore-Runtime-User-Id` · `traceparent` — header · `tracestate` — header · `x_amzn_trace_id` — header `X-Amzn-Trace-Id` · `baggage` — header · `body` — JSON body
- **Returns (parsed)**: `InvokeHarnessResponse`
- **Returns (raw)**: `ApiResult[InvokeHarnessResponse, InvokeHarnessErrorBody]`
- **Error**: `InvokeHarnessErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RuntimeClientError` [424] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `HarnessesInvokeRequest` | `amazon_bedrock/models/harnesses_invoke_request.py` |
| `HarnessesInvokeRequestDict` | `amazon_bedrock/models/harnesses_invoke_request.py` |
| `InvokeHarnessResponse` | `amazon_bedrock/models/invoke_harness_response.py` |
| `InvokeHarnessErrorBody` | `amazon_bedrock/errors/invoke_harness_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `RuntimeClientError` | `amazon_bedrock/models/runtime_client_error.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.harnesses.list_harnesses

- **Route**: `GET /harnesses`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_harnesses(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListHarnessesResponse`
- **Returns (raw)**: `ApiResult[ListHarnessesResponse, ListHarnessesErrorBody]`
- **Error**: `ListHarnessesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListHarnessesResponse` | `amazon_bedrock/models/list_harnesses_response.py` |
| `ListHarnessesErrorBody` | `amazon_bedrock/errors/list_harnesses_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.harnesses.update_harness

- **Route**: `PATCH /harnesses/{harnessId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_harness(harness_id: str, *, body: HarnessesRequestUpdateHarness | HarnessesRequestUpdateHarnessDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `harness_id`
- **Params**: `harness_id` — path `harnessId` · `body` — JSON body
- **Returns (parsed)**: `UpdateHarnessResponse`
- **Returns (raw)**: `ApiResult[UpdateHarnessResponse, UpdateHarnessErrorBody]`
- **Error**: `UpdateHarnessErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `HarnessesRequestUpdateHarness` | `amazon_bedrock/models/harnesses_request_update_harness.py` |
| `HarnessesRequestUpdateHarnessDict` | `amazon_bedrock/models/harnesses_request_update_harness.py` |
| `UpdateHarnessResponse` | `amazon_bedrock/models/update_harness_response.py` |
| `UpdateHarnessErrorBody` | `amazon_bedrock/errors/update_harness_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

